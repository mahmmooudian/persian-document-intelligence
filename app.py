
from pathlib import Path
from contextlib import closing
from collections import Counter

import html
import json
import math
import sqlite3
import xml.etree.ElementTree as ET

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from src.pdi.resolution.entity_resolver import EntityResolver


# ============================================================
# APPLICATION CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parent
OUTPUTS = ROOT / "outputs"
RAW_DIR = OUTPUTS / "raw"
DATABASE = OUTPUTS / "structured" / "intelligence.sqlite"
REPORTS = OUTPUTS / "reports"
QUERIES = ROOT / "queries"
CORPUS = ROOT / "corpus"

st.set_page_config(
    page_title="PDI | Persian Document Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

COLORS = {
    "background": "#080E1A",
    "panel": "#111D30",
    "border": "#24344D",
    "primary": "#38BDF8",
    "secondary": "#818CF8",
    "success": "#34D399",
    "warning": "#FBBF24",
    "danger": "#FB7185",
    "text": "#E2E8F0",
    "muted": "#94A3B8",
}

st.markdown(
    """
    <style>
    .stApp {
        background: #080E1A;
    }

    .block-container {
        max-width: 1600px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    [data-testid="stSidebar"] {
        background: #0D1728;
        border-right: 1px solid #24344D;
    }

    [data-testid="stMetric"] {
        background: #111D30;
        border: 1px solid #24344D;
        border-radius: 14px;
        padding: 18px;
    }

    [data-testid="stMetricValue"] {
        color: #E2E8F0;
        font-size: 2.1rem;
        font-weight: 700;
    }

    [data-testid="stMetricLabel"] {
        color: #94A3B8;
    }

    .hero {
        background: linear-gradient(
            120deg, #111D30, #102B42
        );
        border: 1px solid #24344D;
        border-radius: 18px;
        padding: 30px;
        margin-bottom: 24px;
    }

    .hero-eyebrow {
        color: #38BDF8;
        font-size: 12px;
        letter-spacing: 3px;
        font-weight: 700;
    }

    .hero-title {
        font-size: 32px;
        font-weight: 750;
        color: #F8FAFC;
        margin: 8px 0;
    }

    .hero-description {
        font-size: 14px;
        color: #94A3B8;
    }

    .section-label {
        color: #38BDF8;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2px;
        margin-top: 16px;
    }

    .rtl-text {
        direction: rtl;
        text-align: right;
        line-height: 2.2;
        white-space: pre-wrap;
        overflow-wrap: anywhere;
        background: #111D30;
        border: 1px solid #24344D;
        border-radius: 12px;
        padding: 22px;
        color: #E2E8F0;
    }

    .evidence-card {
        background: #111D30;
        border-left: 3px solid #38BDF8;
        border-radius: 8px;
        padding: 16px;
        margin-bottom: 12px;
    }

    .status-line {
        color: #34D399;
        font-size: 12px;
        letter-spacing: 1px;
    }

    .footer {
        color: #64748B;
        font-size: 12px;
        text-align: center;
        padding: 25px 0;
        border-top: 1px solid #24344D;
        margin-top: 35px;
    }

    div[data-testid="stDataFrame"] {
        border: 1px solid #24344D;
        border-radius: 10px;
    }

    .stButton > button {
        border-radius: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# DATA ACCESS
# ============================================================

def read_json(path):

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def query(sql, parameters=()):

    # Read-only access protects the underlying database.
    uri = DATABASE.resolve().as_uri() + "?mode=ro"

    with closing(
        sqlite3.connect(uri, uri=True)
    ) as connection:

        return pd.read_sql_query(
            sql,
            connection,
            params=parameters,
        )


def scalar(sql, parameters=()):

    result = query(sql, parameters)

    return result.iloc[0, 0] if not result.empty else 0


def normalize_search(value):

    return EntityResolver.name_key(
        str(value),
        "organisation",
    )


def filter_dataframe(frame, columns, term):

    if not term.strip():
        return frame

    normalized_term = normalize_search(term)

    mask = pd.Series(False, index=frame.index)

    for column in columns:

        if column not in frame.columns:
            continue

        values = frame[column].fillna("").astype(str)

        normalized_values = values.map(normalize_search)

        mask |= normalized_values.str.contains(
            normalized_term,
            regex=False,
        )

    return frame.loc[mask]


def test_summary():

    path = REPORTS / "final_tests.xml"

    if not path.exists():
        return None

    root = ET.parse(path).getroot()

    suites = (
        [root]
        if root.tag == "testsuite"
        else list(root.findall("testsuite"))
    )

    total = sum(
        int(suite.attrib.get("tests", 0))
        for suite in suites
    )

    failures = sum(
        int(suite.attrib.get("failures", 0))
        for suite in suites
    )

    errors = sum(
        int(suite.attrib.get("errors", 0))
        for suite in suites
    )

    skipped = sum(
        int(suite.attrib.get("skipped", 0))
        for suite in suites
    )

    return {
        "total": total,
        "passed": total - failures - errors - skipped,
        "failures": failures,
        "errors": errors,
        "skipped": skipped,
    }


# ============================================================
# DISPLAY HELPERS
# ============================================================

def hero(title, description, eyebrow="PDI / INTELLIGENCE"):

    st.markdown(
        f"""
        <div class="hero">
            <div class="hero-eyebrow">
                {html.escape(eyebrow)}
            </div>
            <div class="hero-title">
                {html.escape(title)}
            </div>
            <div class="hero-description">
                {html.escape(description)}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def rtl_text(value):

    st.markdown(
        f'<div class="rtl-text">'
        f'{html.escape(str(value))}'
        f'</div>',
        unsafe_allow_html=True,
    )


def section(title):

    st.markdown(
        f'<div class="section-label">'
        f'{html.escape(title.upper())}'
        f'</div>',
        unsafe_allow_html=True,
    )


def show_table(frame, height=360):

    st.dataframe(
        frame,
        use_container_width=True,
        hide_index=True,
        height=height,
    )


def csv_download(frame, name, key):

    st.download_button(
        "Download CSV",
        data=frame.to_csv(
            index=False
        ).encode("utf-8-sig"),
        file_name=name,
        mime="text/csv",
        key=key,
    )


def style_figure(figure, height=370):

    figure.update_layout(
        template="plotly_dark",
        paper_bgcolor=COLORS["panel"],
        plot_bgcolor=COLORS["panel"],
        font=dict(
            color=COLORS["text"],
            family="Arial",
        ),
        margin=dict(
            l=25,
            r=25,
            t=45,
            b=25,
        ),
        height=height,
        legend_title_text="",
    )

    return figure


def plot(figure):

    st.plotly_chart(
        figure,
        use_container_width=True,
        config={
            "displaylogo": False,
        },
    )


# ============================================================
# STARTUP VALIDATION
# ============================================================

if not DATABASE.exists():

    hero(
        "Database not found",
        "Run the processing pipeline before opening the dashboard.",
    )

    st.code(
        "python run.py corpus/",
        language="powershell",
    )

    st.stop()


if not (RAW_DIR / "manifest.json").exists():

    st.error("Raw extraction manifest is missing.")

    st.stop()


manifest = read_json(
    RAW_DIR / "manifest.json"
)

resolver = EntityResolver()


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("## ◈ PDI")

    st.caption(
        "PERSIAN DOCUMENT INTELLIGENCE"
    )

    st.markdown(
        """
        <div class="status-line">
        ● LOCAL DATABASE CONNECTED
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    page = st.radio(
        "WORKSPACE",
        [
            "Overview",
            "Document Explorer",
            "Entity Explorer",
            "Relationship Explorer",
            "SQL Analytics",
            "Quality & Diagnostics",
        ],
        label_visibility="collapsed",
    )

    st.divider()

    st.caption("CORPUS")

    st.metric(
        "Documents",
        scalar(
            "SELECT COUNT(*) FROM documents"
        ),
    )

    st.caption(
        "Deterministic extraction · Local processing"
    )

        st.warning(
        "Document data may contain sensitive information. "
        "Use this workspace only with authorized documents."
    )

    if st.button(
        "Refresh workspace",
        use_container_width=True,
    ):
        st.rerun()


# ============================================================
# PAGE 1 — OVERVIEW
# ============================================================

def overview():

    hero(
        "Intelligence Overview",
        "Operational analytics for Persian corporate documents.",
    )

    documents = scalar(
        "SELECT COUNT(*) FROM documents"
    )

    mentions = scalar(
        "SELECT COUNT(*) FROM raw_mentions"
    )

    raw_relationships = scalar(
        "SELECT COUNT(*) FROM raw_relationships"
    )

    organisations = scalar(
        "SELECT COUNT(*) FROM organisations"
    )

    people = scalar(
        "SELECT COUNT(*) FROM people"
    )

    tests = test_summary()

    columns = st.columns(3)

    columns[0].metric(
        "Source Documents",
        documents,
    )

    columns[1].metric(
        "Raw Entity Mentions",
        mentions,
    )

    columns[2].metric(
        "Raw Relationships",
        raw_relationships,
    )

    columns = st.columns(3)

    columns[0].metric(
        "Canonical Organisations",
        organisations,
    )

    columns[1].metric(
        "Canonical People",
        people,
    )

    columns[2].metric(
        "Tests Passed",
        (
            f"{tests['passed']}/{tests['total']}"
            if tests else "Unavailable"
        ),
    )

    st.divider()

    left, right = st.columns([1.6, 1])

    with left:

        section("Information Extraction")

        distribution = query(
            """
            SELECT
                entity_type AS category,
                COUNT(*) AS mentions
            FROM raw_mentions
            GROUP BY entity_type
            ORDER BY mentions
            """
        )

        figure = px.bar(
            distribution,
            x="mentions",
            y="category",
            orientation="h",
            text="mentions",
            color_discrete_sequence=[
                COLORS["primary"]
            ],
        )

        figure.update_traces(
            textposition="outside",
            cliponaxis=False,
        )

        figure.update_layout(
            xaxis_title="Raw mentions",
            yaxis_title=None,
        )

        plot(style_figure(figure, 420))

    with right:

        section("Processing Coverage")

        statuses = query(
            """
            SELECT
                status,
                COUNT(*) AS count
            FROM documents
            GROUP BY status
            """
        )

        figure = px.pie(
            statuses,
            names="status",
            values="count",
            hole=0.72,
            color="status",
            color_discrete_map={
                "success": COLORS["success"],
                "partial": COLORS["warning"],
                "failed": COLORS["danger"],
            },
        )

        figure.update_traces(
            textinfo="label+value",
        )

        figure.add_annotation(
            text=str(documents),
            x=0.5,
            y=0.5,
            font_size=30,
            showarrow=False,
        )

        plot(style_figure(figure, 420))

    section("Document-level Statistics")

    document_stats = query(
        """
        SELECT
            d.file_name,
            d.detected_format,
            d.status,

            (
                SELECT COUNT(*)
                FROM raw_mentions m
                WHERE m.source_file = d.file_name
            ) AS entity_mentions,

            (
                SELECT COUNT(*)
                FROM raw_relationships r
                WHERE r.source_file = d.file_name
            ) AS relationships

        FROM documents d
        ORDER BY d.file_name
        """
    )

    figure = px.bar(
        document_stats,
        x="file_name",
        y=[
            "entity_mentions",
            "relationships",
        ],
        barmode="group",
        color_discrete_sequence=[
            COLORS["primary"],
            COLORS["secondary"],
        ],
    )

    figure.update_layout(
        xaxis_title=None,
        yaxis_title="Count",
    )

    plot(style_figure(figure, 420))

    show_table(document_stats)

    st.info(
        "Processing counts and automated test results "
        "do not measure semantic extraction accuracy."
    )


# ============================================================
# PAGE 2 — DOCUMENT EXPLORER
# ============================================================

def document_explorer():

    hero(
        "Document Explorer",
        "Inspect original extraction evidence and document structure.",
    )

    filenames = [
        entry["file_name"]
        for entry in manifest["documents"]
    ]

    selected = st.selectbox(
        "Select a source document",
        filenames,
    )

    payload = read_json(
        RAW_DIR / f"{selected}.json"
    )

    parsed = payload["parsed_document"]
    result = payload["raw_extraction"]

    columns = st.columns(4)

    columns[0].metric(
        "Format",
        parsed["detected_format"].upper(),
    )

    columns[1].metric(
        "Processing",
        result["status"].upper(),
    )

    columns[2].metric(
        "Entities",
        len(result["entities"]),
    )

    columns[3].metric(
        "Relationships",
        len(result["relationships"]),
    )

    for warning in result.get("warnings", []):
        st.warning(warning)

    for error in result.get("errors", []):
        st.error(error)

    tabs = st.tabs([
        "Source File",
        "Extracted Text",
        "Tables",
        "Entities",
        "Relationships",
        "Raw JSON",
    ])

    with tabs[0]:

        candidates = [
            path
            for path in CORPUS.rglob(selected)
            if path.is_file()
        ]

        if not candidates:

            st.warning("Original source file not found.")

        else:

            source = candidates[0]

            st.download_button(
                "Download original document",
                data=source.read_bytes(),
                file_name=selected,
            )

            if source.suffix.lower() == ".pdf":

                import pymupdf

                with pymupdf.open(source) as pdf:

                    page_number = st.number_input(
                        "PDF page",
                        min_value=1,
                        max_value=len(pdf),
                        value=1,
                        step=1,
                    )

                    pixmap = pdf[
                        page_number - 1
                    ].get_pixmap(
                        matrix=pymupdf.Matrix(1.5, 1.5)
                    )

                    st.image(
                        pixmap.tobytes("png"),
                        caption=(
                            f"{selected} — "
                            f"Page {page_number}"
                        ),
                        use_container_width=True,
                    )

            elif source.suffix.lower() == ".txt":

                rtl_text(
                    source.read_text(
                        encoding="utf-8",
                        errors="replace",
                    )
                )

            else:

                st.caption(
                    "Download the original document "
                    "or inspect its parsed text and tables."
                )

    with tabs[1]:

        if parsed["raw_text"]:

            rtl_text(parsed["raw_text"])

        else:

            st.warning(
                "No extractable text is available."
            )

    with tabs[2]:

        tables = parsed.get("tables", [])

        if not tables:

            st.info("No extracted tables.")

        for table in tables:

            with st.expander(
                f"Table {table['table_id']} "
                f"({len(table['cells'])} cells)"
            ):

                records = []

                for cell in table["cells"]:

                    records.append({
                        "row": cell["location"].get("row"),
                        "column": cell["location"].get("column"),
                        "raw_text": cell["text"],
                        "row_span": cell.get("row_span", 1),
                        "column_span": cell.get(
                            "column_span", 1
                        ),
                    })

                frame = pd.DataFrame(records)

                if not frame.empty:

                    pivot = frame.pivot_table(
                        index="row",
                        columns="column",
                        values="raw_text",
                        aggfunc="first",
                        fill_value="",
                    )

                    st.dataframe(
                        pivot,
                        use_container_width=True,
                    )

                    show_table(frame)

    with tabs[3]:

        records = []

        for entity in result["entities"]:

            location = entity["location"]

            records.append({
                "type": entity["type"],
                "readable_text": resolver.readable(entity),
                "original_text": entity["text"],
                "method": entity["extraction_method"],
                "page": location.get("page"),
                "section": location.get("section"),
                "table": location.get("table"),
                "row": location.get("row"),
                "column": location.get("column"),
                "start": location.get("start_offset"),
                "end": location.get("end_offset"),
            })

        frame = pd.DataFrame(records)

        if frame.empty:

            st.info("No extracted entity mentions.")

        else:

            selected_types = st.multiselect(
                "Filter entity types",
                sorted(frame["type"].unique()),
                default=sorted(frame["type"].unique()),
                key="document_entity_types",
            )

            frame = frame[
                frame["type"].isin(selected_types)
            ]

            show_table(frame, 460)

            csv_download(
                frame,
                f"{selected}_entities.csv",
                "document_entities_csv",
            )

    with tabs[4]:

        entities = {
            entity["entity_id"]: entity
            for entity in result["entities"]
        }

        for relation in result["relationships"]:

            source = resolver.readable(
                entities[relation["source_entity_id"]]
            )

            target = resolver.readable(
                entities[relation["target_entity_id"]]
            )

            label = (
                f"{source} → {target} | "
                f"{relation['relationship_type']}"
            )

            with st.expander(label):

                st.write(
                    "Role:",
                    relation.get("role") or "Unknown",
                )

                date = entities.get(
                    relation.get("date_entity_id")
                )

                st.write(
                    "Date:",
                    resolver.readable(date)
                    if date else "Unknown",
                )

                rtl_text(
                    relation["evidence_text"]
                )

                st.json(
                    relation["location"]
                )

        if not result["relationships"]:

            st.info("No extracted relationships.")

    with tabs[5]:

        st.download_button(
            "Download raw extraction JSON",
            data=json.dumps(
                payload,
                ensure_ascii=False,
                indent=2,
            ).encode("utf-8"),
            file_name=f"{selected}.json",
            mime="application/json",
        )

        st.json(
            payload,
            expanded=False,
        )


# ============================================================
# PAGE 3 — ENTITY EXPLORER
# ============================================================

def entity_explorer():

    hero(
        "Entity Explorer",
        "Search canonical identities, aliases and source mentions.",
    )

    entities = query(
        """
        SELECT
            canonical_id,
            entity_type,
            name,
            identifier,
            mention_count
        FROM canonical_entities
        ORDER BY mention_count DESC, name
        """
    )

    aliases = query(
        """
        SELECT
            canonical_id,
            GROUP_CONCAT(alias, ' | ') AS aliases
        FROM aliases
        GROUP BY canonical_id
        """
    )

    entities = entities.merge(
        aliases,
        on="canonical_id",
        how="left",
    )

    left, right = st.columns([2, 1])

    with left:

        term = st.text_input(
            "Search names, aliases or identifiers",
            placeholder="نام شخص یا سازمان",
        )

    with right:

        entity_type = st.selectbox(
            "Entity type",
            ["All", "organisation", "person"],
        )

    filtered = filter_dataframe(
        entities,
        ["name", "aliases", "identifier"],
        term,
    )

    if entity_type != "All":

        filtered = filtered[
            filtered["entity_type"] == entity_type
        ]

    st.caption(
        f"{len(filtered)} matching canonical identities"
    )

    display = filtered.drop(
        columns=["canonical_id"]
    )

    show_table(display)

    csv_download(
        display,
        "canonical_entities.csv",
        "entity_csv",
    )

    if filtered.empty:
        return

    labels = {
        row.canonical_id: (
            f"{row.name} | {row.entity_type}"
        )
        for row in filtered.itertuples()
    }

    selected_id = st.selectbox(
        "Inspect canonical identity",
        list(labels),
        format_func=lambda value: labels[value],
    )

    selected = filtered[
        filtered["canonical_id"] == selected_id
    ].iloc[0]

    st.subheader(selected["name"])

    columns = st.columns(3)

    columns[0].metric(
        "Entity Type",
        selected["entity_type"],
    )

    columns[1].metric(
        "Raw Mentions",
        selected["mention_count"],
    )

    columns[2].metric(
        "Identifier",
        selected["identifier"]
        if pd.notna(selected["identifier"])
        else "Unknown",
    )

    section("Alternative Names")

    entity_aliases = query(
        """
        SELECT alias
        FROM aliases
        WHERE canonical_id = ?
        ORDER BY alias
        """,
        (selected_id,),
    )

    show_table(
        entity_aliases,
        height=180,
    )

    section("Source Mentions")

    mentions = query(
        """
        SELECT
            source_file,
            raw_text,
            readable_text,
            extraction_method,
            resolution_method,
            location_json
        FROM raw_mentions
        WHERE canonical_id = ?
        ORDER BY source_file
        """,
        (selected_id,),
    )

    show_table(mentions)

    for index, mention in mentions.iterrows():

        with st.expander(
            f"Evidence {index + 1} — "
            f"{mention['source_file']}"
        ):

            rtl_text(mention["raw_text"])

            st.json(
                json.loads(
                    mention["location_json"]
                )
            )


# ============================================================
# PAGE 4 — RELATIONSHIP EXPLORER
# ============================================================

def relationship_graph(center, relations):

    neighbors = {}

    for relation in relations.itertuples():

        if relation.source_id == center["canonical_id"]:

            identifier = relation.target_id
            name = relation.target_name
            entity_type = relation.target_type

        else:

            identifier = relation.source_id
            name = relation.source_name
            entity_type = relation.source_type

        if identifier not in neighbors:

            neighbors[identifier] = {
                "name": name,
                "type": entity_type,
                "roles": set(),
            }

        if relation.role:

            neighbors[identifier]["roles"].add(
                relation.role
            )

    positions = {
        center["canonical_id"]: (0, 0)
    }

    count = len(neighbors)

    for index, identifier in enumerate(neighbors):

        angle = (
            2 * math.pi * index / max(count, 1)
        )

        positions[identifier] = (
            math.cos(angle),
            math.sin(angle),
        )

    edge_x = []
    edge_y = []

    for identifier in neighbors:

        x, y = positions[identifier]

        edge_x.extend([0, x, None])
        edge_y.extend([0, y, None])

    figure = go.Figure()

    figure.add_trace(
        go.Scatter(
            x=edge_x,
            y=edge_y,
            mode="lines",
            line=dict(
                color="#46617F",
                width=1.5,
            ),
            hoverinfo="skip",
            showlegend=False,
        )
    )

    for identifier, neighbor in neighbors.items():

        x, y = positions[identifier]

        figure.add_trace(
            go.Scatter(
                x=[x],
                y=[y],
                mode="markers+text",
                text=[neighbor["name"]],
                textposition="top center",
                marker=dict(
                    size=23,
                    color=(
                        COLORS["primary"]
                        if neighbor["type"]
                        == "organisation"
                        else COLORS["secondary"]
                    ),
                    line=dict(
                        color="#E2E8F0",
                        width=1,
                    ),
                ),
                hovertext=[
                    " | ".join(
                        sorted(neighbor["roles"])
                    )
                ],
                hoverinfo="text",
                showlegend=False,
            )
        )

    figure.add_trace(
        go.Scatter(
            x=[0],
            y=[0],
            mode="markers+text",
            text=[center["name"]],
            textposition="bottom center",
            marker=dict(
                size=38,
                color=COLORS["success"],
                line=dict(
                    color="#FFFFFF",
                    width=2,
                ),
            ),
            hoverinfo="text",
            showlegend=False,
        )
    )

    figure.update_xaxes(
        visible=False,
        range=[-1.7, 1.7],
    )

    figure.update_yaxes(
        visible=False,
        range=[-1.5, 1.5],
    )

    return style_figure(
        figure,
        height=600,
    )


def relationship_explorer():

    hero(
        "Relationship Explorer",
        "Explore cross-company identities and supporting evidence.",
    )

    entities = query(
        """
        SELECT
            canonical_id,
            name,
            entity_type
        FROM canonical_entities
        WHERE canonical_id IN (
            SELECT source_id FROM relationships
            UNION
            SELECT target_id FROM relationships
        )
        ORDER BY name
        """
    )

    if entities.empty:

        st.info("No structured relationships.")
        return

    term = st.text_input(
        "Find an entity",
        placeholder="Search person or organisation",
    )

    filtered = filter_dataframe(
        entities,
        ["name"],
        term,
    )

    if filtered.empty:

        st.info("No matching entities.")
        return

    labels = {
        row.canonical_id:
            f"{row.name} | {row.entity_type}"
        for row in filtered.itertuples()
    }

    selected_id = st.selectbox(
        "Graph center",
        list(labels),
        format_func=lambda value: labels[value],
    )

    selected = filtered[
        filtered["canonical_id"] == selected_id
    ].iloc[0]

    relations = query(
        """
        SELECT
            r.relationship_id,
            r.source_id,
            r.target_id,
            s.name AS source_name,
            s.entity_type AS source_type,
            t.name AS target_name,
            t.entity_type AS target_type,
            r.relationship_type,
            r.role,
            r.date_normalized,
            r.source_file
        FROM relationships r
        JOIN canonical_entities s
          ON r.source_id = s.canonical_id
        JOIN canonical_entities t
          ON r.target_id = t.canonical_id
        WHERE r.source_id = ?
           OR r.target_id = ?
        ORDER BY r.source_file, r.role
        """,
        (selected_id, selected_id),
    )

    available_types = sorted(
        relations["relationship_type"].unique()
    )

    selected_types = st.multiselect(
        "Relationship types",
        available_types,
        default=available_types,
    )

    relations = relations[
        relations["relationship_type"].isin(
            selected_types
        )
    ]

    if relations.empty:

        st.info("No matching relationships.")
        return

    plot(
        relationship_graph(
            selected,
            relations,
        )
    )

    section("Structured Relationships")

    show_table(
        relations[
            [
                "source_name",
                "relationship_type",
                "target_name",
                "role",
                "date_normalized",
                "source_file",
            ]
        ]
    )

    section("Relationship Evidence")

    for relation in relations.itertuples():

        title = (
            f"{relation.source_name} → "
            f"{relation.target_name} | "
            f"{relation.role or relation.relationship_type}"
        )

        with st.expander(title):

            evidence = query(
                """
                SELECT
                    rr.evidence_text,
                    rr.location_json,
                    rr.source_file,
                    rr.metadata_json

                FROM relationship_evidence e

                JOIN raw_relationships rr
                  ON e.raw_relationship_id =
                     rr.raw_relationship_id

                WHERE e.relationship_id = ?
                """,
                (relation.relationship_id,),
            )

            st.caption(
                relation.source_file
            )

            for item in evidence.itertuples():

                rtl_text(item.evidence_text)

                st.json(
                    json.loads(
                        item.location_json
                    )
                )

                with_metadata = json.loads(
                    item.metadata_json
                )

                st.json(
                    with_metadata,
                    expanded=False,
                )


# ============================================================
# PAGE 5 — SQL ANALYTICS
# ============================================================

def sql_analytics():

    hero(
        "SQL Analytics",
        "Explore organisational relationships through structured SQL analytics.",
    )

    options = {
        "People connected to multiple organisations":
            "multi_organisation_people.sql",

        "People holding positions in multiple companies":
            "multiple_board_positions.sql",
    }

    selected = st.radio(
        "Available analytical queries",
        list(options),
    )

    path = QUERIES / options[selected]

    if not path.exists():

        st.error("SQL query file not found.")
        return

    sql = path.read_text(
        encoding="utf-8"
    )

    with st.expander(
        "View SQL statement",
        expanded=True,
    ):

        st.code(
            sql,
            language="sql",
        )

    frame = query(sql)

    st.metric(
        "Matching People",
        len(frame),
    )

    show_table(frame, height=420)

    csv_download(
        frame,
        "sql_query_results.csv",
        "sql_results_csv",
    )

    count_column = (
        "organisation_count"
        if "organisation_count" in frame.columns
        else "company_count"
    )

    if not frame.empty:

        figure = px.bar(
            frame.sort_values(count_column),
            x=count_column,
            y="person_name",
            orientation="h",
            text=count_column,
            color_discrete_sequence=[
                COLORS["primary"]
            ],
        )

        figure.update_layout(
            yaxis_title=None,
            xaxis_title="Distinct organisations",
        )

        plot(
            style_figure(
                figure,
                height=max(
                    350,
                    len(frame) * 28 + 100,
                ),
            )
        )

    st.info(
        "Representation and position relationships "
        "are distinct. Representation does not necessarily "
        "indicate employment."
    )


# ============================================================
# PAGE 6 — QUALITY ASSESSMENT
# ============================================================

def quality_assessment():

    hero(
        "Quality & Diagnostics",
        "Software verification, processing coverage and known limitations.",
    )

    tests = test_summary()

    integrity = query(
        "PRAGMA integrity_check"
    )

    violations = query(
        "PRAGMA foreign_key_check"
    )

    columns = st.columns(3)

    columns[0].metric(
        "Automated Tests",
        (
            f"{tests['passed']}/{tests['total']}"
            if tests else "Unavailable"
        ),
    )

    columns[1].metric(
        "Database Integrity",
        str(integrity.iloc[0, 0]).upper(),
    )

    columns[2].metric(
        "Foreign Key Violations",
        len(violations),
    )

    st.warning(
        "Automated test pass rate is not extraction accuracy. "
        "An exhaustive independent gold-standard evaluation "
        "has not been completed."
    )

    section("Document Processing Status")

    processing = query(
        """
        SELECT
            file_name,
            detected_format,
            status,
            warnings_json,
            errors_json
        FROM documents
        ORDER BY file_name
        """
    )

    show_table(processing)

    section("Known Limitations")

    st.markdown(
        """
        - OCR is not implemented for image-only PDFs.
        - Financial table extraction is incomplete.
        - Historical appointments are not fully distinguished.
        - Some PDF labels and values are misclassified.
        - Financial and shareholding relationships are incomplete.
        - Identifier checksum validation is not implemented.
        - Exact-name entity resolution remains heuristic.
        """
    )

    section("Engineering Documentation")

    documentation = [
        "README.md",
    ]

    for filename in documentation:

        path = ROOT / filename

        if path.exists():

            with st.expander(filename):

                content = path.read_text(
                    encoding="utf-8-sig"
                )

                st.download_button(
                    f"Download {filename}",
                    data=content.encode("utf-8"),
                    file_name=filename,
                    mime="text/markdown",
                    key=f"download_{filename}",
                )

                st.markdown(content)


# ============================================================
# PAGE ROUTING
# ============================================================

PAGES = {
    "Overview": overview,
    "Document Explorer": document_explorer,
    "Entity Explorer": entity_explorer,
    "Relationship Explorer": relationship_explorer,
    "SQL Analytics": sql_analytics,
    "Quality & Diagnostics": quality_assessment,
}

PAGES[page]()


st.markdown(
    """
 <div class="footer">
    PERSIAN DOCUMENT INTELLIGENCE<br>
    Designed and Developed by Amir Mohammad Mahmoudian<br>
    Document Intelligence · Data Engineering · Evidence-Preserving NLP
</div>
    """,
    unsafe_allow_html=True,
)
