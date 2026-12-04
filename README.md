# Persian Document Intelligence (PDI)

**An evidence-preserving information extraction and entity resolution pipeline for heterogeneous Persian corporate documents.**

![Python](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite)
![Tests](https://img.shields.io/badge/Tests-120%20Passed-brightgreen)
![Architecture](https://img.shields.io/badge/Architecture-Modular-blue)
![Execution](https://img.shields.io/badge/Execution-Local-orange)
![Status](https://img.shields.io/badge/Status-Functional%20Prototype-green)

> Data & AI Engineer — Practical Assessment

---

## Overview

Persian Document Intelligence is a local, deterministic document-processing system designed to extract structured information from Persian corporate announcements, legal notices, financial disclosures, and heterogeneous document formats.

The system transforms unstructured and semi-structured documents into traceable entity mentions, organisational relationships, canonical identities, and a queryable relational database.

The implementation prioritizes:

- Source evidence preservation
- Explainable information extraction
- Persian-language normalization
- Identifier-first entity resolution
- Reproducible execution
- Conservative handling of ambiguity
- Transparent reporting of extraction limitations

No external language model, paid API, GPU, or cloud service is required to execute the core pipeline.

---

## 1. Key Results

The following results were obtained from actual local execution against the supplied assessment corpus.

| Metric | Result |
|---|---:|
| Input documents | 20 |
| Successfully processed documents | 19 |
| Partially processed documents | 1 |
| Raw entity mentions | 359 |
| Raw relationships | 114 |
| Canonical entities | 66 |
| Canonical organisations | 42 |
| Canonical people | 24 |
| Entity aliases | 73 |
| Resolved organisational relationships | 56 |
| People connected to multiple organisations | 17 |
| People holding positions in multiple companies | 1 |
| Foreign key violations | 0 |
| Automated tests passed | 120/120 |

Observed end-to-end execution time was approximately 2–3 seconds in the tested local environment.

These figures describe the current implementation and observed outputs. They do not represent independently validated extraction accuracy.

---

## 2. System Architecture

```mermaid
flowchart TD
    A[Persian Document Corpus] --> B[Automatic Format Detection]

    B --> C1[TXT Parser]
    B --> C2[PDF Parser]
    B --> C3[DOCX Parser]
    B --> C4[HTML Table Parser]

    C1 --> D[Parsed Documents]
    C2 --> D
    C3 --> D
    C4 --> D

    D --> E[Persian Normalization]
    E --> F[Scalar Extraction]
    E --> G[Context-Aware Table Extraction]

    F --> H[Named Entity Extraction]
    G --> H

    H --> I[Relationship Extraction]
    I --> J[(Raw JSON Storage)]

    J --> K[Entity Resolution]
    K --> L[(SQLite Database)]

    L --> M[SQL Queries]
    L --> N[Execution Reports]
```

The raw JSON layer acts as the authoritative extraction boundary between document processing and structured database construction.

Entity resolution and database operations do not modify persisted raw extraction evidence.

---

## 3. Supported Document Formats

| Format | Implementation | Capabilities |
|---|---|---|
| TXT | Native Python | UTF-8 text and source offsets |
| PDF | PyMuPDF | Text blocks, page references, bounding boxes, tables |
| DOCX | python-docx | Paragraphs, tables, headers, footers, text boxes |
| HTML | Beautiful Soup | Structured tables, merged cells, text extraction |
| HTML disguised as XLS | Content-based detection | Financial report table extraction |

The document format is determined using file content rather than relying exclusively on the filename extension.

One financial document in the assessment corpus uses an XLS extension while containing HTML content. It is processed using the HTML parser.

Image-only PDF processing requires OCR and is not implemented in the current version.

---

## 4. Information Extraction

The extraction engine combines deterministic patterns and contextual document structure.

### Supported Entity Categories

| Category | Raw mentions |
|---|---:|
| Organisations | 72 |
| People | 27 |
| Dates | 68 |
| Financial amounts | 11 |
| National identifiers | 31 |
| Personal national codes | 27 |
| Registration numbers | 12 |
| Organisational roles | 66 |
| Percentages | 35 |
| Share counts | 10 |
| Total | 359 |

### Extraction Methods

- Regular-expression scalar extraction
- Persian legal-language patterns
- Identifier-based person recognition
- Corporate header recognition
- Context-aware table extraction
- PDF reading-order interpretation
- Board-member row analysis
- Role and representation clause analysis

### Extraction Engine Evolution

| Version | Approach | Raw mentions |
|---|---|---:|
| V1 | Scalar extraction | 188 |
| V2 | Context-aware extraction | 279 |
| V3 | Named entity recognition | 354 |
| V5 | Refined entities and relationships | 359 |

The increase in raw mention count reflects broader extraction coverage, not necessarily improved precision.

---

## 5. Persian Language Processing

The corpus contains several Persian-specific processing challenges:

- Arabic and Persian character variants
- Persian and Arabic numerals
- Unicode presentation forms
- Zero-width characters
- Inconsistent whitespace
- Mixed numeric separators
- Reversed PDF word and character order

The normalization layer produces a matching-friendly representation while retaining a mapping to the original source text.

Example:

```text
Original:
شركت سرمايه‌گذاري علي رضايي ۱۴۰۳/۰۵/۱۳

Normalized:
شرکت سرمایه گذاری علی رضایی 1403/05/13
```

Normalization is used for interpretation and matching. Original extraction evidence remains unchanged.

PDF reading-order recovery is implemented as a separate heuristic interpretation layer.

---

## 6. Relationship Extraction

| Relationship type | Meaning | Raw count |
|---|---|---:|
| holds_position | Person holds a position in an organisation | 31 |
| represents | Person represents an organisation | 20 |
| audits | Auditing organisation is associated with a company | 5 |
| has_national_id | Corporate identifier association | 31 |
| has_national_code | Personal identifier association | 27 |
| Total | | 114 |

Relationships retain supporting source evidence, document references, locations, roles, and dates where available.

Ambiguous dates are not automatically assigned.

Financial and shareholding relationships remain incomplete in this implementation.

---

## 7. Entity Resolution

The system uses an identifier-first resolution strategy.

### Resolution Rules

1. Merge organisations sharing an explicitly associated national identifier.
2. Merge people sharing an explicitly associated personal national code.
3. Preserve alternative organisation names as aliases.
4. Use exact normalized organisation-name matching when no identifier conflict is observed.
5. Do not merge unidentified people solely because their names match.
6. Preserve unresolved identities when reliable resolution is not possible.

Identifier validation currently checks structural format rather than full checksum validity.

Exact-name matching without explicit identifiers is heuristic.

### Corporate Alias Example

The supplied documents contain three names associated with the same corporate national identifier:

```mermaid
flowchart LR
    A[کارگزاری بورس آثل] --> D[Canonical Organisation]
    B[کارگزاری بورس اثل] --> D
    C[کارگزاری توسعه معاملات کیان] --> D
```

The three aliases were successfully associated with one canonical organisation and verified through SQLite queries.

### Cross-Document Person Resolution

A person appearing in `doc_19.txt` and `doc_20.txt` was resolved to one canonical identity using the same national code.

The database preserves distinct positions in two different companies rather than collapsing their historical observations.

---

## 8. Quick Start

### Requirements

- Python 3.10
- pip
- Git

The project has been tested using Python 3.10.11 on Windows.

### Create a Virtual Environment

```powershell
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Run the Complete Pipeline

From the project root:

```bash
python run.py corpus/
```

This single command performs:

1. Document discovery and format detection.
2. Multi-format parsing.
3. Persian normalization.
4. Entity extraction.
5. Relationship extraction.
6. Raw JSON export.
7. Entity resolution.
8. SQLite database construction.
9. SQL query execution.
10. Execution report generation.

### Custom Output Directory

```bash
python run.py corpus/ --output outputs/
```

### Run Automated Tests

```bash
python -m pytest tests/ -q
```

### Export Raw JSON Independently

```bash
python scripts/export_raw.py corpus/
```

### Generate Extraction Audit Reports

```bash
python scripts/audit_extractions.py
```

---

## 9. Output Structure

```text
outputs/
├── raw/
│   ├── doc_01.docx.json
│   ├── doc_02.txt.json
│   ├── ...
│   ├── doc_20.txt.json
│   └── manifest.json
├── structured/
│   └── intelligence.sqlite
└── reports/
    ├── pipeline_report.json
    └── final_tests.xml
```

### Raw JSON Storage

Each document JSON contains:

- Source filename
- SHA-256 file hash
- Detected document format
- Original extracted text
- Text blocks and table cells
- Extracted entity mentions
- Extracted relationships
- Source locations
- Extraction methods
- Processing warnings and errors

Raw JSON files retain source-level information before canonical identity resolution.

---

## 10. SQLite Database

The relational database is generated exclusively from persisted raw JSON.

### Database Tables

| Table | Purpose |
|---|---|
| documents | Document metadata and processing status |
| canonical_entities | Resolved person and organisation identities |
| people | Canonical personal identities |
| organisations | Canonical corporate identities |
| aliases | Alternative entity names |
| raw_mentions | Original extracted entity mentions |
| raw_relationships | Original extracted relationships |
| relationships | Canonical organisational relationships |
| relationship_evidence | Links to supporting raw relationships |
| resolution_warnings | Entity resolution warnings |

National identifiers are stored as text to preserve leading zeros.

### Data Integrity

The generated database passed:

- SQLite integrity checks
- Foreign key integrity checks
- Identifier uniqueness checks
- Raw mention preservation tests
- Relationship evidence preservation tests
- Database reconstruction tests

Repeated reconstruction produces identical logical database contents from the same raw input.

---

## 11. Required SQL Query

The assessment requires identifying people connected to more than one organisation using a single SQL query.

The implementation is available in:

[queries/multi_organisation_people.sql](queries/multi_organisation_people.sql)

```sql
SELECT
    p.name AS person_name,
    COUNT(DISTINCT o.organisation_id) AS organisation_count,
    GROUP_CONCAT(DISTINCT o.name) AS organisations
FROM people AS p
JOIN relationships AS r
    ON r.source_id = p.person_id
JOIN organisations AS o
    ON o.organisation_id = r.target_id
WHERE r.relationship_type IN (
    'holds_position',
    'represents'
)
GROUP BY p.person_id, p.name
HAVING COUNT(DISTINCT o.organisation_id) > 1
ORDER BY organisation_count DESC;
```

The complete query file also includes person identifiers and source document references.

The general query returned 17 people connected to multiple organisations.

An additional query distinguishes individuals holding positions in multiple companies:

[queries/multiple_board_positions.sql](queries/multiple_board_positions.sql)

The position-specific query returned one person associated with two distinct companies.

Representation should not be interpreted as employment.

---

## 12. Automated Testing

| Test category | Passed |
|---|---:|
| Document parsing | 36 |
| Persian normalization | 28 |
| Information extraction | 20 |
| Raw JSON storage | 12 |
| Database integration | 24 |
| Total | 120 |

Observed local result:

```text
120 passed in 11.19s
```

The test suite covers:

- Format detection
- Source location preservation
- Original text preservation
- Persian character normalization
- Selected extraction examples
- JSON serialization
- Identifier resolution
- Corporate alias resolution
- Cross-document person resolution
- SQL query results
- Foreign key integrity
- Idempotent database reconstruction

A passing software test suite does not establish perfect information extraction accuracy.

---

## 13. Repository Structure

```text
.
├── BRIEF.md
├── UNDERSTANDING.md
├── DECISIONS.md
├── CHECK.md
├── README.md
├── requirements.txt
├── run.py
├── corpus/
├── src/
│   └── pdi/
│       ├── models.py
│       ├── parsers/
│       ├── preprocessing/
│       ├── extraction/
│       ├── resolution/
│       ├── storage/
│       └── pipeline/
├── scripts/
│   ├── export_raw.py
│   ├── inspect_tables.py
│   ├── inspect_language.py
│   ├── inspect_entities.py
│   ├── inspect_relationships.py
│   └── audit_extractions.py
├── queries/
├── tests/
└── outputs/
```

---

## 14. Known Limitations

The current implementation is an evidence-preserving prototype, not a production-grade financial intelligence platform.

Known limitations include:

- One PDF requires OCR.
- Complex financial statement amounts are incompletely extracted.
- Some Persian PDF labels and values appear in incorrect reading order.
- Historical and current board representatives are not fully distinguished.
- Financial and shareholding relationships are incomplete.
- National identifier checksum validation is not implemented.
- Date validation does not fully implement Persian calendar rules.
- Monetary units are not comprehensively standardized.
- Exact-name entity resolution can produce incorrect associations.
- Certain organisation boundaries and numeric classifications remain incorrect.

The system deliberately retains incomplete processing statuses and source evidence rather than fabricating unavailable information.

Detailed document-level observations and concrete extraction errors are provided in [CHECK.md](CHECK.md).

An exhaustive, independently annotated corpus evaluation has not been completed. Corpus-wide precision, recall, and F1-score are therefore not claimed.

---

## 15. Assessment Documentation

| File | Description |
|---|---|
| [BRIEF.md](BRIEF.md) | Original assessment requirements |
| [UNDERSTANDING.md](UNDERSTANDING.md) | Dataset understanding and extraction scope |
| [DECISIONS.md](DECISIONS.md) | Engineering decisions and development observations |
| [CHECK.md](CHECK.md) | Extraction quality review and known errors |
| [queries/](queries/) | Required and supplementary SQL queries |
| [tests/](tests/) | Automated regression and integration tests |

---

## 16. Reproducibility

The runtime pipeline is deterministic and executes locally without external AI services.

The assessment corpus and generated extraction outputs are included for reproducibility within the private submission repository.

The raw JSON files retain original extraction evidence, while the relational database provides canonical identities and structured queries.

Repeated execution does not accumulate duplicate database records.

---

## 17. AI Assistance Disclosure

ChatGPT was used to assist with architecture discussions, implementation drafts, debugging, test development, and technical documentation.

The candidate implemented the project files locally in Visual Studio Code, executed the pipeline and tests, and supplied terminal outputs for iterative review.

AI assistance is part of the development process, not a hidden dependency of the runtime extraction engine.

---

## 18. Confidentiality

This repository contains assessment materials, corporate documents, and extracted personal and corporate identifiers.

It is intended exclusively for authorized assessment reviewers.

The corpus, generated outputs, and associated information must not be redistributed through a public repository.

---
---

## 19. Interactive Intelligence Dashboard

The project includes an optional local Streamlit dashboard for visual exploration of extracted information, canonical identities, organisational relationships, and source evidence.

### Launch the Dashboard

First, generate the structured database:

```bash
python run.py corpus/
```

Then launch the dashboard:

```bash
python -m streamlit run app.py
```

Open the following address in your browser:

`http://localhost:8501`

### Dashboard Modules

| Module | Capabilities |
|---|---|
| Overview | Extraction statistics and document processing coverage |
| Document Explorer | Original PDF previews, Persian text, tables, entities and raw JSON |
| Entity Explorer | Canonical identity search, aliases and source evidence |
| Relationship Explorer | Interactive relationship graphs and supporting evidence |
| SQL Analytics | Required analytical queries and CSV export |
| Quality Assessment | Automated test results, database integrity and known limitations |

### Design Principles

- Dark analytical interface
- Right-to-left Persian document rendering
- Database-driven statistics
- Interactive Plotly visualizations
- Read-only SQLite access
- Local execution without external AI services
- Preservation of source evidence

The dashboard is an optional presentation layer. The core processing pipeline remains independently executable through the command-line interface.

The application is configured to bind to localhost because the assessment corpus contains confidential information.

---
## Author

**Amir Mohammad Mahmoudian**

Data & AI Engineer

Developed for the Data & AI Engineer Practical Assessment — December 2026.