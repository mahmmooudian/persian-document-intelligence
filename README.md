# Persian Document Intelligence (PDI)

### Evidence-Preserving Information Extraction, Entity Resolution and Relational Analytics for Persian Documents

**Data Engineering · Natural Language Processing · Document Intelligence · Information Extraction · Entity Resolution · SQL Analytics**

[![Python](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Plotly](https://img.shields.io/badge/Visualization-Plotly-3F4F75?logo=plotly&logoColor=white)](https://plotly.com/python/)
[![Tests](https://img.shields.io/badge/Recorded%20Tests-120%20Passed-brightgreen)](#24-testing-and-quality-assurance)
[![Architecture](https://img.shields.io/badge/Architecture-Modular-2563EB)](#5-system-architecture)
[![Execution](https://img.shields.io/badge/Execution-Local-0891B2)](#25-reproducibility)
[![Status](https://img.shields.io/badge/Status-Functional%20Prototype-7C3AED)](#26-known-limitations)

---

## 1. Executive Summary

Persian Document Intelligence (PDI) is a local, evidence-preserving document intelligence system designed to transform heterogeneous Persian documents into structured, traceable and queryable information.

The system processes unstructured and semi-structured documents, identifies relevant entities, extracts relationships, resolves cross-document identities and constructs a relational intelligence database.

PDI addresses several challenges commonly encountered in Persian corporate, administrative, legal and financial documents:

- Heterogeneous document formats
- Persian and Arabic Unicode variations
- Inconsistent numerical representations
- Reversed Persian PDF reading order
- Semi-structured document layouts
- Complex tabular information
- Ambiguous entity identities
- Alternative organisational names
- Cross-document relationships
- Preservation of original source evidence

The architecture combines deterministic natural language processing, contextual document interpretation, rule-based information extraction, identifier-first entity resolution and relational data engineering.

The core pipeline does not require a large language model, external AI API, GPU or cloud inference service.

An optional Streamlit dashboard provides interactive access to document evidence, extracted information, canonical identities, organisational relationships and analytical queries.

The project prioritizes explainability, reproducibility, data integrity and conservative handling of ambiguity over unsupported assumptions about extraction accuracy.

---

## 2. Project at a Glance

### 2.1 Observed Pipeline Results

The following measurements were recorded during local execution against a 20-document reference corpus.

| Metric | Recorded Result |
|---|---:|
| Input documents | 20 |
| Successfully processed documents | 19 |
| Partially processed documents | 1 |
| Failed documents | 0 |
| Raw entity mentions | 359 |
| Raw relationships | 114 |
| Canonical entities | 66 |
| Canonical organisations | 42 |
| Canonical people | 24 |
| Entity aliases | 73 |
| Canonical relationships | 56 |
| Relationship evidence records | 56 |
| People connected to multiple organisations | 17 |
| People holding positions in multiple companies | 1 |
| Database tables | 10 |
| Foreign key violations | 0 |
| Recorded resolution warnings | 0 |
| Recorded automated tests passed | 120 / 120 |
| Recorded pipeline execution time | 2.047 seconds |

These measurements describe a recorded local execution.

They are not guarantees of extraction accuracy, production throughput or performance on unseen document collections.

### 2.2 Core Capabilities

| Capability | Implementation |
|---|---|
| Multi-format document ingestion | Supported |
| Content-based format detection | Supported |
| Persian text normalization | Supported |
| Source offset preservation | Supported |
| Context-aware table extraction | Supported |
| Named entity extraction | Rule-based |
| Relationship extraction | Rule-based and contextual |
| Cross-document entity resolution | Identifier-first |
| Entity alias management | Supported |
| Evidence-preserving JSON storage | Supported |
| Relational database construction | Supported |
| SQL relationship analytics | Supported |
| Interactive dashboard | Supported |
| Automated testing | Supported |
| OCR | Not implemented |
| External LLM dependency | Not required |

---

## 3. Table of Contents

- [Problem Definition](#4-problem-definition)
- [System Architecture](#5-system-architecture)
- [Document Processing Pipeline](#6-document-processing-pipeline)
- [Supported Document Formats](#7-supported-document-formats)
- [Unified Document Representation](#8-unified-document-representation)
- [Persian Language Processing](#9-persian-language-processing)
- [Information Extraction](#10-information-extraction)
- [Context-Aware Extraction](#11-context-aware-extraction)
- [Relationship Extraction](#12-relationship-extraction)
- [Entity Resolution](#13-entity-resolution)
- [Evidence and Provenance](#14-evidence-and-provenance)
- [Raw JSON Storage](#15-raw-json-storage)
- [Relational Database Architecture](#16-relational-database-architecture)
- [SQL Analytics](#17-sql-analytics)
- [Interactive Intelligence Dashboard](#18-interactive-intelligence-dashboard)
- [Reference Corpus and Results](#19-reference-corpus-and-results)
- [Software Architecture and Engineering](#20-software-architecture-and-engineering)
- [Repository Structure](#21-repository-structure)
- [Installation](#22-installation)
- [Usage and Programmatic API](#23-usage-and-programmatic-api)
- [Testing and Quality Assurance](#24-testing-and-quality-assurance)
- [Reproducibility](#25-reproducibility)
- [Known Limitations](#26-known-limitations)
- [Privacy and Security](#27-privacy-and-security)
- [Future Development](#28-future-development)
- [Technology Stack](#29-technology-stack)
- [Development Transparency](#30-development-transparency)
- [Author](#31-author)
- [License and Data Rights](#32-license-and-data-rights)

---

## 4. Problem Definition

### 4.1 Document Intelligence Challenges

Corporate and financial information is frequently distributed across documents that differ in structure, formatting and file representation.

Relevant facts may appear in:

- Plain-text announcements
- Corporate notices
- Board-member records
- Financial statements
- Registration documents
- Semi-structured tables
- PDF text blocks
- Spreadsheet-like HTML reports

Directly querying these documents is difficult because their content is not represented through a consistent relational schema.

Persian-language documents introduce additional complexity through Unicode variations, right-to-left rendering, numerical formatting and visual text-order inconsistencies.

### 4.2 Information Extraction Problem

The system must identify structured information while preserving its original context.

Examples include:

- Organisation names
- Personal names
- Corporate identifiers
- Personal identifiers
- Registration numbers
- Organisational roles
- Financial amounts
- Dates
- Percentages
- Share counts

Extraction alone does not solve the identity resolution problem.

The same organisation or person may appear across several documents under different representations.

### 4.3 Entity Resolution Problem

Consider multiple document mentions that refer to the same organisation using different names.

A reliable intelligence system must determine whether these mentions refer to:

- The same real-world identity
- Distinct identities with similar names
- An unresolved or ambiguous identity

PDI uses explicitly associated identifiers as stronger evidence than name similarity alone.

It preserves unresolved observations when sufficient identity evidence is unavailable.

### 4.4 Engineering Objectives

The project aims to:

1. Process heterogeneous document formats through a unified parser interface.
2. Normalize Persian text without destroying original evidence.
3. Extract entities using deterministic and contextual methods.
4. Identify evidence-backed relationships.
5. Resolve identities conservatively across documents.
6. Preserve extraction provenance.
7. Construct a queryable relational database.
8. Support analytical queries over organisational networks.
9. Provide an interactive document intelligence interface.
10. Support reproducible local execution.
11. Validate implementation behavior through automated testing.
12. Report known extraction limitations transparently.

---

## 5. System Architecture

### 5.1 End-to-End Architecture

```mermaid
flowchart TD
    A["Source document corpus"] --> B["Content-based format detection"]
    B --> C["Parser registry"]
    C --> D["Unified document representation"]
    D --> E["Persian normalization"]
    E --> F["Scalar and contextual extraction"]
    F --> G["Named entity extraction"]
    G --> H["Relationship extraction"]
    H --> I["Evidence-preserving raw JSON"]
    I --> J["Cross-document entity resolution"]
    J --> K["SQLite database"]
    K --> L["SQL analytics"]
    K --> M["Interactive dashboard"]
    I --> M
    K --> N["Pipeline reports"]
```

### 5.2 Architectural Layers

| Layer | Responsibility |
|---|---|
| Ingestion layer | Recursive document discovery |
| Detection layer | Identification of actual file formats |
| Parsing layer | Text, table and source-location extraction |
| Preprocessing layer | Persian normalization and reading-order interpretation |
| Extraction layer | Entity and relationship recognition |
| Raw storage layer | Persistence of source-level observations |
| Resolution layer | Cross-document identity construction |
| Database layer | Relational storage and integrity validation |
| Analytics layer | SQL-based intelligence queries |
| Presentation layer | Interactive evidence exploration |
| Validation layer | Regression, integration and consistency testing |

### 5.3 Separation of Responsibilities

The raw JSON layer represents an architectural boundary between information extraction and structured data construction.

Document parsing and extraction do not depend on the relational database.

Entity resolution operates on persisted raw extraction records.

The presentation layer accesses the generated database and raw evidence independently of the core processing pipeline.

This separation supports independent investigation, debugging and replacement of individual components.

### 5.4 Architectural Principles

- Evidence preservation
- Deterministic processing
- Modular component design
- Separation of raw observations and canonical identities
- Conservative identity resolution
- Explicit data provenance
- Relational integrity
- Reproducible reconstruction
- Transparent failure handling
- Local-first execution

---

## 6. Document Processing Pipeline

The complete pipeline consists of several sequential processing stages.

### 6.1 Document Discovery

The system recursively discovers files inside the configured source directory.

Files are processed in a deterministic path order.

Duplicate filenames within a corpus are rejected because raw artifacts are addressed using source filenames.

### 6.2 Content-Based Detection

The detection layer inspects file signatures and document contents before selecting the parser.

Filename extensions are not treated as sufficient evidence of file format.

### 6.3 Parsing

Each supported parser converts the source file into a common `ParsedDocument` representation.

Depending on the format, this representation may contain:

- Original extracted text
- Text blocks
- Structured tables
- Table cells
- Source locations
- File metadata
- Parsing warnings
- Processing errors

### 6.4 Persian Normalization

Source text is transformed into a matching-friendly representation.

Mappings between normalized characters and original source spans are preserved.

### 6.5 Information Extraction

Scalar patterns, contextual table logic and domain-specific linguistic rules identify relevant entities.

### 6.6 Relationship Extraction

The system associates extracted entities using local document evidence.

### 6.7 Raw Persistence

Document representations and extraction results are written into versioned JSON artifacts.

A corpus manifest records document-level processing and aggregate extraction counts.

### 6.8 Entity Resolution

Raw entity mentions are grouped into canonical identities where the available evidence supports resolution.

### 6.9 Database Construction

An independent SQLite database is constructed from the persisted raw JSON artifacts.

Integrity checks are performed before replacing the previous database.

### 6.10 Analytics and Reporting

The pipeline executes predefined SQL queries and generates an execution report.

The optional dashboard provides additional interactive analysis.

---

## 7. Supported Document Formats

### 7.1 Format Support Matrix

| Source Format | Parser | Supported Features |
|---|---|---|
| TXT | Native Python | UTF-8 text, source blocks and offsets |
| PDF | PyMuPDF | Extractable text, page references, bounding boxes and tables |
| DOCX | python-docx | Paragraphs, tables, headers, footers and text boxes |
| HTML | Beautiful Soup | Document text, structured tables and merged cells |
| HTML with XLS extension | Content-based routing | Spreadsheet-like HTML table extraction |

A detected legacy binary XLS file or native XLSX workbook is not handled by the current parser registry.

The XLS-compatible behavior refers specifically to HTML content stored under an XLS filename.

### 7.2 File Format Detection

The detector evaluates multiple forms of file evidence.

| Format Evidence | Interpretation |
|---|---|
| PDF signature | PDF document |
| ZIP archive with Word document structure | DOCX document |
| ZIP archive with workbook structure | XLSX container |
| OLE compound-file signature | Legacy Office container |
| HTML tags and document structure | HTML document |
| Valid UTF-8 textual content | TXT document |
| Empty content | Empty file |
| Unrecognized content | Unsupported or unknown format |

Detection and implementation support are separate concerns.

Recognizing a format does not imply that its contents can currently be parsed.

### 7.3 Parser Selection

```mermaid
flowchart TD
    A["Source file"] --> B["Format detector"]
    B --> C{"Supported parser available?"}
    C -->|Yes| D["Format-specific parser"]
    C -->|No| E["Failed document status"]
    D --> F["Parsed document"]
    E --> F
```

### 7.4 Parser Registry

The parser registry provides a centralized interface for selecting and executing document parsers.

It also supports registration of additional parser implementations.

Relevant source files:

- [Parser Registry](src/pdi/parsers/registry.py)
- [Format Detector](src/pdi/parsers/detector.py)
- [Base Parser](src/pdi/parsers/base.py)

### 7.5 PDF Processing

The PDF parser extracts available textual and structural information.

Its capabilities include:

- Page-level document processing
- Text-block extraction
- Bounding-box preservation
- Table detection and extraction
- Empty-page reporting
- OCR requirement identification

Image-only PDFs and pages without usable text are reported as incomplete rather than silently treated as successful extraction.

OCR is not currently implemented.

### 7.6 DOCX Processing

The DOCX parser handles:

- Main document paragraphs
- Document tables
- Merged-cell handling
- Headers
- Footers
- Text boxes in the underlying document XML

The parser attempts to avoid repeated observations caused by merged table cells and duplicate XML representations.

### 7.7 HTML Processing

The HTML parser preserves document content and extracts structured table information.

It supports:

- Table rows and columns
- Row spans
- Column spans
- Merged-cell positions
- Text outside tables

The original HTML source remains available as part of the parsed document representation.

---

## 8. Unified Document Representation

Every parser produces a shared structured document model.

### 8.1 Core Data Models

| Model | Responsibility |
|---|---|
| SourceLocation | Position of an observation in the original source |
| TextBlock | Original extracted text and location |
| TableCell | Individual table cell and structural metadata |
| DocumentTable | Collection of related table cells |
| ParsedDocument | Unified parsed document representation |
| ExtractedEntity | Raw entity mention with source evidence |
| ExtractedRelationship | Relationship between raw entity mentions |
| ExtractionResult | Document-level extraction output |

### 8.2 Parsed Document Properties

The unified document representation can contain:

```text
ParsedDocument
    file_name
    file_path
    detected_format
    file_hash
    file_size
    page_count
    raw_text
    text_blocks
    tables
    status
    warnings
    errors
    metadata
```

This representation reduces coupling between file-specific parsing and downstream extraction logic.

### 8.3 Source Location

The `SourceLocation` model supports:

| Field | Meaning |
|---|---|
| file_name | Source document |
| page | PDF page reference |
| paragraph | Paragraph reference |
| table | Table identifier |
| row | Table row |
| column | Table column |
| start_offset | Starting character offset |
| end_offset | Ending character offset |
| bbox | Spatial bounding box |
| section | Document section |

Not every source format provides every location field.

Offsets can be document-relative or local to an individual block or table cell.

The extraction metadata distinguishes these cases where applicable.

Implementation:

- [Document Models](src/pdi/models.py)
- [Extraction Models](src/pdi/extraction/models.py)

---

## 9. Persian Language Processing

### 9.1 Language-Specific Challenges

Persian documents may contain different Unicode representations of visually similar text.

Typical problems include:

- Arabic and Persian character variants
- Persian and Arabic digits
- Unicode presentation forms
- Zero-width characters
- Bidirectional formatting controls
- Non-breaking spaces
- Inconsistent numeric separators
- Repeated whitespace
- Visually reversed PDF text

Without preprocessing, equivalent expressions may be interpreted as different values.

### 9.2 Unicode Normalization

The normalization subsystem applies:

- Unicode compatibility normalization
- Arabic-to-Persian character mapping
- Persian and Arabic digit conversion
- Numeric separator normalization
- Removal of selected formatting characters
- Removal of non-spacing combining marks
- Whitespace normalization

### 9.3 Source-Preserving Normalization

Unlike destructive preprocessing, PDI maintains references between normalized characters and their corresponding original source positions.

For example:

```text
Original:
شركت نمونه ۱۴۰۳/۰۵/۱۳

Normalized:
شرکت نمونه 1403/05/13
```

The normalized representation is used by extraction and matching algorithms.

The original representation remains available for inspection and evidence retrieval.

### 9.4 Offset Mapping

```mermaid
flowchart TD
    A["Original text"] --> B["Persian normalization"]
    B --> C["Normalized text"]
    B --> D["Original span mapping"]
    C --> E["Pattern matching"]
    E --> F["Normalized match offsets"]
    F --> G["Original source offsets"]
    D --> G
    G --> H["Evidence-backed extraction"]
```

This mechanism allows an extraction rule to operate on normalized text while recovering the corresponding original substring.

### 9.5 Persian PDF Reading Order

Some PDF documents contain visually arranged Persian words and characters that do not follow logical reading order.

PDI implements a dedicated heuristic interpretation layer.

The interpreter:

1. Normalizes candidate header text.
2. Generates a candidate reversed representation.
3. Preserves numeric token order where applicable.
4. Compares recognizable domain-specific header markers.
5. Selects the candidate reading order supported by the heuristic.

This process does not modify the original extracted evidence.

It is not a general-purpose document layout reconstruction algorithm.

Implementation:

- [Persian Normalizer](src/pdi/preprocessing/persian.py)
- [PDF Text Interpreter](src/pdi/preprocessing/pdf_text.py)

---

## 10. Information Extraction

### 10.1 Extraction Strategy

The extraction engine combines:

- Regular-expression patterns
- Domain-specific Persian linguistic rules
- Document structure
- Table context
- Identifier associations
- Corporate header recognition
- Contextual role recognition
- Corpus-informed refinement rules

The system uses deterministic information extraction rather than generative text completion.

### 10.2 Supported Entity Categories

| Entity Type | Description | Recorded Mentions |
|---|---|---:|
| organisation | Organisation or corporate name | 72 |
| person | Personal name | 27 |
| date | Date observation | 68 |
| amount | Financial amount | 11 |
| national_id | Corporate national identifier | 31 |
| national_code | Personal national code | 27 |
| registration_number | Corporate registration number | 12 |
| role | Organisational role | 66 |
| percentage | Percentage value | 35 |
| share_count | Number of shares | 10 |
| Total | Raw entity mentions | 359 |

These values represent extracted observations, not independently validated true-positive counts.

### 10.3 Extraction Engine Hierarchy

```mermaid
flowchart TD
    A["ScalarExtractor"] --> B["ContextualExtractor"]
    B --> C["NamedEntityExtractor"]
    C --> D["RefinedExtractor"]
    D --> E["RelationshipExtractor"]
```

Each stage extends the extraction capabilities of the previous stage.

### 10.4 Scalar Extraction

Scalar extraction identifies structured expressions such as:

- Dates
- Financial amounts
- National identifiers
- Personal national codes
- Registration numbers
- Percentages
- Share counts
- Organisational roles

Regular expressions operate over normalized Persian text.

Matches are mapped back to original source spans before persistence.

### 10.5 Named Entity Extraction

Named entity extraction focuses on contextual identification of people and organisations.

The implementation incorporates rules for:

- Corporate announcement headers
- Identifier-associated personal names
- Legal and administrative expressions
- Board-member descriptions
- Auditor references
- Organisational names in structured tables

This component is a domain-specific rule-based extractor.

It does not use a separately trained neural named entity recognition model.

### 10.6 Extraction Refinement

Refinement rules address observed extraction issues such as:

- Overextended organisation names
- Incorrect classification of aggregate table labels
- Corporate identifier wording variations
- Specific financial amount expressions
- Duplicate mention identifiers

The refinement stage improves the handling of selected document patterns.

It does not guarantee generalization to arbitrary unseen documents.

### 10.7 Extraction Engine Evolution

| Development Stage | Extraction Approach | Raw Mentions |
|---|---|---:|
| V1 | Scalar extraction | 188 |
| V2 | Context-aware extraction | 279 |
| V3 | Named entity extraction | 354 |
| V5 | Refined extraction and relationships | 359 |

The increase in extracted mentions reflects expanded extraction coverage.

It should not be interpreted as a measured improvement in precision, recall or F1-score without independent annotations.

### 10.8 Extracted Entity Contract

```text
ExtractedEntity
    entity_id
    entity_type
    text
    location
    extraction_method
    metadata
```

Each extracted entity retains its source text and extraction method.

### 10.9 Deterministic Mention Identifiers

Entity identifiers are generated using a SHA-256 digest over a structured representation containing information such as:

- Source file hash
- Entity category
- Extracted source text
- Source location

Deterministic identifiers support repeated processing and evidence traceability.

They are not anonymization or encryption mechanisms.

Implementation:

- [Extraction Patterns](src/pdi/extraction/patterns.py)
- [Scalar Extractor](src/pdi/extraction/scalar_extractor.py)
- [Named Entity Extractor](src/pdi/extraction/named_entity_extractor.py)
- [Refined Extractor](src/pdi/extraction/refined_extractor.py)

---

## 11. Context-Aware Extraction

### 11.1 Tabular Information

Financial and administrative documents frequently express information through tables rather than complete sentences.

Individual numeric values may be ambiguous without their associated row and column context.

For example, a numeric value can represent:

- A financial amount
- A registration identifier
- A percentage
- A share count
- An unrelated table index

PDI supplements scalar extraction with contextual table interpretation.

### 11.2 Structural Context

The contextual extractor considers available information such as:

- Header labels
- Table columns
- Row membership
- Neighbouring cells
- Document-specific terminology
- Candidate reading order
- Associated identifiers

### 11.3 Contextual Interpretation Example

Conceptual illustration using fictional values:

| Organisation | Role | Share Count |
|---|---|---:|
| Fictional Company A | Board member | 1,000 |

The numeric value is interpreted using its column heading rather than being treated as an unrestricted numeric expression.

### 11.4 Raw Versus Interpreted Information

The system distinguishes between:

| Representation | Purpose |
|---|---|
| Original cell text | Source evidence |
| Normalized cell text | Pattern matching |
| Interpreted reading order | Contextual extraction |
| Entity category | Structured interpretation |
| Original source location | Traceability |

The original source remains available even when the interpreted representation differs.

Implementation:

[Contextual Extractor](src/pdi/extraction/contextual_extractor.py)

---

## 12. Relationship Extraction

### 12.1 Relationship Model

Relationships connect extracted raw entity mentions using supporting document evidence.

A relationship can include:

```text
ExtractedRelationship
    relationship_id
    source_entity_id
    target_entity_id
    relationship_type
    evidence_text
    location
    role
    date_entity_id
    metadata
```

### 12.2 Supported Relationship Types

| Relationship Type | Source | Target | Raw Count |
|---|---|---|---:|
| holds_position | Person | Organisation | 31 |
| represents | Person | Organisation | 20 |
| audits | Auditing organisation | Organisation | 5 |
| has_national_id | Organisation | Identifier mention | 31 |
| has_national_code | Person | Identifier mention | 27 |
| Total | | | 114 |

### 12.3 Relationship Semantics

#### Organisational Position

```text
Person -> holds_position -> Organisation
```

Represents an observed organisational position associated with the source evidence.

#### Representation

```text
Person -> represents -> Organisation
```

Represents an explicitly extracted representation relationship.

Representation should not automatically be interpreted as employment.

#### Auditing

```text
Auditing Organisation -> audits -> Organisation
```

Represents an extracted auditor association.

#### Identifier Association

```text
Organisation -> has_national_id -> Identifier
Person       -> has_national_code -> Identifier
```

These relationships establish the direct identifier associations used during identity resolution.

### 12.4 Relationship Evidence

Relationship extraction attempts to preserve:

- Source and target mention references
- Supporting source text
- Document identity
- Document location
- Organisational role
- Associated date when available

Dates are not assigned when the relevant association cannot be established by the implemented rules.

### 12.5 Relationship Identifiers

Relationship identifiers are derived deterministically from structured relationship evidence.

They incorporate the associated mentions, relationship type, role, location and supporting context.

### 12.6 Raw and Canonical Relationships

The recorded reference run contains:

```text
Raw relationships             = 114

Corporate identifier links    = 31
Personal identifier links     = 27

Canonical analytical relations = 56
```

Identifier associations remain available in raw storage and are used to resolve identities.

They are not duplicated as ordinary organisational relationships in the canonical analytics layer.

Implementation:

[Relationship Extractor](src/pdi/extraction/relationship_extractor.py)

---

## 13. Entity Resolution

### 13.1 Entity Resolution Objectives

The resolution subsystem transforms individual person and organisation mentions into canonical identities.

The system aims to avoid:

- Duplicate canonical identities
- Incorrect name-based merging
- Loss of alternative names
- Unnecessary destruction of source observations
- Loss of cross-document relationship evidence

### 13.2 Identifier-First Strategy

Explicitly associated identifiers receive priority over name-based evidence.

The principal identifiers are:

| Entity Category | Preferred Identifier |
|---|---|
| Organisation | Corporate national identifier |
| Person | Personal national code |

The implementation validates identifier structure and length.

Complete checksum validation is not currently implemented.

### 13.3 Resolution Decision Flow

```mermaid
flowchart TD
    A["Raw entity mention"] --> B{"Conflicting identifiers?"}
    B -->|Yes| C["Preserve separate identity"]
    B -->|No| D{"Explicit identifier?"}
    D -->|Yes| E["Identifier-based resolution"]
    D -->|No| F{"Organisation?"}
    F -->|No| G["Unresolved person identity"]
    F -->|Yes| H{"Unique identifier-backed name?"}
    H -->|Yes| I["Exact-name association"]
    H -->|No| J{"Conflicting name matches?"}
    J -->|Yes| K["Preserve ambiguity"]
    J -->|No| L["Name-only identity"]
```

### 13.4 Resolution Methods

| Method | Meaning |
|---|---|
| explicit_identifier | Direct identifier-backed identity |
| unique_exact_name_match | Unambiguous normalized organisation-name match to an identifier-backed identity |
| name_only_unverified | Organisation resolved using normalized name only |
| identifier_conflict | Conflicting explicit identifier claims |
| ambiguous_name | Multiple identifier-backed organisation candidates |
| unresolved_person | Person without reliable identifier evidence |
| unresolved | Insufficient usable identity evidence |

The resolution method is retained for traceability.

### 13.5 Organisation Name Normalization

Organisation matching incorporates normalization of selected naming variations.

Examples of handled transformations include:

- Persian character normalization
- Whitespace normalization
- Selected punctuation removal
- Removal of the leading corporate name prefix
- Removal of selected trailing legal-form descriptions

This normalization supports matching but may also introduce incorrect associations when distinct organisations normalize to the same name.

### 13.6 Personal Identity Resolution

The resolver does not merge unidentified individuals solely because their names match.

An unidentified person remains a separate observation unless reliable identity evidence supports a merge.

This conservative policy reduces the risk of inappropriate identity consolidation.

### 13.7 Alias Preservation

Alternative entity names are preserved as aliases.

Conceptual example using fictional organisation names:

```mermaid
flowchart TD
    A["Company A - Legal name"] --> D["Canonical organisation"]
    B["Company A - Abbreviated name"] --> D
    C["Company A - Previous name"] --> D
```

When supported by identifier evidence, multiple names can be mapped to a shared canonical identity.

### 13.8 Canonical Identity Generation

Canonical identifiers are generated deterministically using SHA-256-based construction.

Depending on the resolution path, the identity key may incorporate:

- Entity category
- Explicit identifier
- Normalized organisation name
- Unique source mention
- Conflict or unresolved identity marker

### 13.9 Canonical Display Name

Canonical display names are selected deterministically.

The implementation prioritizes identifier-backed observations and applies stable ordering to available name candidates.

Alternative names remain accessible in the alias table.

### 13.10 Relationship Reconstruction

After identity resolution, raw relationship endpoints are mapped to their canonical identities.

The relationship key includes relevant source information so that observations from different documents can remain distinguishable.

This supports preservation of separate historical observations instead of collapsing every repeated relationship into a single timeless fact.

### 13.11 Date and Role Normalization

The resolver normalizes selected organisational role variations and date representations.

Date normalization includes support for selected Persian date formats and conservative handling of ambiguous short years.

Full Persian calendar validation, including complete leap-year handling, is not implemented.

### 13.12 Recorded Resolution Results

| Metric | Count |
|---|---:|
| Canonical entities | 66 |
| People | 24 |
| Organisations | 42 |
| Aliases | 73 |
| Canonical relationships | 56 |
| Recorded resolution warnings | 0 |

A recorded warning count of zero does not establish that every identity association is correct.

Implementation:

[Entity Resolver](src/pdi/resolution/entity_resolver.py)

---

## 14. Evidence and Provenance

### 14.1 Evidence-Preserving Architecture

Evidence preservation is a central design principle of PDI.

The system maintains explicit links between:

- Original document
- Document hash
- Structured source location
- Raw extracted entity
- Raw relationship
- Canonical identity
- Canonical relationship
- Supporting relationship evidence

```mermaid
flowchart TD
    A["Source document"] --> B["Text or table evidence"]
    B --> C["Raw entity mention"]
    C --> D["Raw relationship"]
    C --> E["Canonical identity"]
    D --> F["Canonical relationship"]
    E --> F
    D --> G["Relationship evidence mapping"]
    F --> G
```

### 14.2 Evidence Boundary

Canonical resolution does not overwrite persisted raw extraction records.

The system distinguishes between:

| Layer | Nature of Information |
|---|---|
| Source document | Original input |
| Parsed representation | Format-specific extracted content |
| Raw mention | Rule-based observation |
| Canonical identity | Resolution result |
| Canonical relationship | Structured analytical interpretation |

This distinction enables investigation of how structured information was derived.

### 14.3 Document Hashing

Source file hashes support identification of document content.

The raw storage layer compares document and extraction hashes before saving associated records.

Manifest loading also checks that recorded hashes agree with the corresponding raw document payloads.

These consistency checks are not cryptographically authenticated proof of storage integrity.

### 14.4 Provenance Capabilities

| Feature | Supported |
|---|---|
| Source filename | Yes |
| Original extracted text | Yes |
| Source SHA-256 hash | Yes |
| PDF page reference | Where available |
| PDF bounding box | Where available |
| Paragraph reference | Where available |
| Table and row reference | Where available |
| Column reference | Where available |
| Character offset | Where available |
| Extraction method | Yes |
| Resolution method | Where applicable |
| Supporting relationship evidence | Yes |

---

## 15. Raw JSON Storage

### 15.1 Storage Design

Raw JSON represents the authoritative persisted extraction boundary.

Each processed document is serialized into an individual JSON artifact.

The storage schema is versioned.

```text
Schema version: 1.0
```

### 15.2 Document JSON Structure

Illustrative simplified representation using fictional data:

```json
{
  "schema_version": "1.0",
  "file_name": "example.txt",
  "file_hash": "<sha256>",
  "parsed_document": {
    "file_name": "example.txt",
    "detected_format": "txt",
    "status": "success",
    "raw_text": "Synthetic document example",
    "text_blocks": [],
    "tables": [],
    "warnings": [],
    "errors": []
  },
  "raw_extraction": {
    "file_name": "example.txt",
    "file_hash": "<sha256>",
    "detected_format": "txt",
    "status": "success",
    "entities": [],
    "relationships": [],
    "warnings": [],
    "errors": [],
    "metadata": {}
  }
}
```

The example illustrates the high-level structure and does not represent a complete exported payload.

### 15.3 Storage Validation

Before persistence, the raw storage layer checks:

- Filename consistency
- Document hash consistency
- Unique entity mention identifiers
- Unique raw relationship identifiers
- Valid source mention references
- Valid target mention references
- Valid date references where applicable

### 15.4 Atomic File Replacement

JSON artifacts are written to temporary files before replacing their final destinations.

This approach reduces the risk of leaving partially written individual JSON files.

It does not make the entire multi-file corpus export one atomic transaction.

### 15.5 Corpus Manifest

The manifest records:

```text
schema_version
document_count
status_counts
total_entities
entity_counts
total_relationships
relationship_counts
documents
```

The structured database is constructed using the manifest-listed raw artifacts.

This prevents unrelated stale JSON files from automatically becoming part of the active database build.

### 15.6 Independent Raw Export

Raw extraction can be executed without constructing the relational database.

This enables extraction-level inspection and debugging independently of canonical identity resolution.

Implementation:

- [Raw JSON Store](src/pdi/storage/json_store.py)
- [Raw Export Script](scripts/export_raw.py)

---

## 16. Relational Database Architecture

### 16.1 Database Technology

PDI uses SQLite as its structured intelligence storage layer.

SQLite provides a local relational database without requiring a separate database server.

### 16.2 Database Schema

The generated database contains ten principal tables.

| Table | Responsibility |
|---|---|
| documents | Document identity and processing metadata |
| canonical_entities | Resolved entity identities |
| people | Canonical personal identities |
| organisations | Canonical organisational identities |
| aliases | Alternative canonical entity names |
| raw_mentions | Original extracted entity observations |
| raw_relationships | Original relationship observations |
| relationships | Canonical analytical relationships |
| relationship_evidence | Mapping between canonical and raw relationships |
| resolution_warnings | Recorded resolution warnings |

### 16.3 Entity Relationship Diagram

```mermaid
erDiagram
    DOCUMENTS ||--o{ RAW_MENTIONS : contains
    DOCUMENTS ||--o{ RAW_RELATIONSHIPS : contains
    DOCUMENTS ||--o{ RELATIONSHIPS : supports

    CANONICAL_ENTITIES ||--o| PEOPLE : specializes
    CANONICAL_ENTITIES ||--o| ORGANISATIONS : specializes
    CANONICAL_ENTITIES ||--o{ ALIASES : has
    CANONICAL_ENTITIES o|--o{ RAW_MENTIONS : resolves

    RAW_MENTIONS ||--o{ RAW_RELATIONSHIPS : source
    RAW_MENTIONS ||--o{ RAW_RELATIONSHIPS : target

    CANONICAL_ENTITIES ||--o{ RELATIONSHIPS : source
    CANONICAL_ENTITIES ||--o{ RELATIONSHIPS : target

    RELATIONSHIPS ||--o{ RELATIONSHIP_EVIDENCE : supported_by
    RAW_RELATIONSHIPS ||--o{ RELATIONSHIP_EVIDENCE : provides
```

### 16.4 Raw Mention Storage

The raw mention table retains:

- Mention identifier
- Entity category
- Raw source text
- Interpreted readable text
- Source document
- Canonical identity reference
- Extraction method
- Resolution method
- Source location
- Additional metadata

### 16.5 Canonical Relationship Storage

The relationship table represents structured relationships between canonical entities.

It includes information such as:

- Canonical source identity
- Canonical target identity
- Relationship type
- Role
- Original date
- Normalized date
- Source document

Supporting extraction evidence is linked separately through `relationship_evidence`.

### 16.6 Identifier Representation

National identifiers and personal codes are stored as text rather than numeric database values.

This preserves leading zeros and avoids inappropriate numeric conversion.

### 16.7 Database Indexes

The database schema includes indexes for commonly accessed fields.

| Index | Indexed Attribute |
|---|---|
| idx_mentions_type | Entity category |
| idx_mentions_source | Source document |
| idx_mentions_canonical | Canonical identity |
| idx_relationship_source | Canonical source identity |
| idx_relationship_target | Canonical target identity |
| idx_relationship_type | Relationship category |
| idx_relationship_date | Normalized date |

### 16.8 Referential Integrity

The schema defines:

- Primary keys
- Foreign keys
- Unique identifier constraints
- Composite primary keys
- Non-null constraints

SQLite foreign key enforcement is enabled during database construction.

### 16.9 Atomic Database Reconstruction

```mermaid
flowchart TD
    A["Persisted raw JSON"] --> B["Load manifest and artifacts"]
    B --> C["Resolve entity identities"]
    C --> D["Create temporary SQLite database"]
    D --> E["Populate relational tables"]
    E --> F["Foreign key and integrity checks"]
    F --> G{"Validation successful?"}
    G -->|Yes| H["Replace previous database"]
    G -->|No| I["Preserve previous database"]
```

A fresh database is constructed during each build.

The previous successful database is replaced only after validation succeeds.

### 16.10 Recorded Database Contents

| Table | Recorded Rows |
|---|---:|
| documents | 20 |
| canonical_entities | 66 |
| people | 24 |
| organisations | 42 |
| aliases | 73 |
| raw_mentions | 359 |
| raw_relationships | 114 |
| relationships | 56 |
| relationship_evidence | 56 |
| resolution_warnings | 0 |

### 16.11 Database Integrity Results

| Check | Recorded Result |
|---|---|
| SQLite integrity check | ok |
| Foreign key violations | 0 |
| Raw mention preservation | Verified in recorded tests |
| Relationship evidence preservation | Verified in recorded tests |
| Identifier uniqueness | Enforced by database constraints |
| Logical reconstruction | Verified in recorded tests |

Implementation:

[SQLite Store](src/pdi/storage/sqlite_store.py)

---

## 17. SQL Analytics

### 17.1 Analytical Objectives

The relational intelligence layer supports investigation of cross-document organisational relationships.

The included queries identify:

- People associated with multiple organisations
- People holding positions in multiple companies
- Distinct organisations associated with a canonical identity
- Supporting source documents

### 17.2 People Connected to Multiple Organisations

The following query identifies canonical people connected to more than one distinct organisation through recorded position or representation relationships.

```sql
SELECT
    p.person_id,
    p.name AS person_name,
    COUNT(DISTINCT o.organisation_id)
        AS organisation_count,
    GROUP_CONCAT(DISTINCT o.name)
        AS organisations,
    GROUP_CONCAT(DISTINCT r.source_file)
        AS source_documents

FROM people AS p

JOIN relationships AS r
    ON r.source_id = p.person_id

JOIN organisations AS o
    ON o.organisation_id = r.target_id

WHERE r.relationship_type IN (
    'holds_position',
    'represents'
)

GROUP BY
    p.person_id,
    p.name

HAVING
    COUNT(DISTINCT o.organisation_id) > 1

ORDER BY
    organisation_count DESC,
    person_name;
```

Recorded result:

```text
People connected to multiple organisations: 17
```

Source:

[multi_organisation_people.sql](queries/multi_organisation_people.sql)

### 17.3 People Holding Positions in Multiple Companies

A more restrictive query considers organisational positions only.

```sql
SELECT
    p.name AS person_name,
    COUNT(DISTINCT o.organisation_id)
        AS company_count,
    GROUP_CONCAT(DISTINCT o.name)
        AS companies,
    GROUP_CONCAT(DISTINCT r.source_file)
        AS source_documents

FROM people AS p

JOIN relationships AS r
    ON r.source_id = p.person_id

JOIN organisations AS o
    ON o.organisation_id = r.target_id

WHERE r.relationship_type = 'holds_position'

GROUP BY
    p.person_id,
    p.name

HAVING
    COUNT(DISTINCT o.organisation_id) > 1

ORDER BY
    company_count DESC,
    person_name;
```

Recorded result:

```text
People with positions in multiple companies: 1
```

Source:

[multiple_board_positions.sql](queries/multiple_board_positions.sql)

### 17.4 Analytical Interpretation

The two queries apply different relationship semantics.

| Query | Included Relationships |
|---|---|
| Multi-organisation connections | holds_position, represents |
| Multiple company positions | holds_position |

A representation relationship does not necessarily imply an employment relationship.

Historical observations also do not necessarily establish simultaneous current positions.

Query results should be interpreted together with supporting document evidence and available dates.

---

## 18. Interactive Intelligence Dashboard

PDI provides an optional local Streamlit interface for exploring the structured database and original extraction evidence.

The dashboard is a presentation layer rather than a dependency of the core extraction architecture.

### 18.1 Dashboard Architecture

```mermaid
flowchart TD
    A["Streamlit application"] --> B["Read-only SQLite access"]
    A --> C["Raw JSON evidence"]
    A --> D["Source document previews"]
    A --> E["Execution and test reports"]
    B --> F["Interactive analytics"]
    C --> F
    D --> F
    E --> F
```

### 18.2 Dashboard Modules

| Module | Features |
|---|---|
| Overview | Document processing coverage and extraction statistics |
| Document Explorer | Text, tables, PDF previews, entity mentions and raw JSON |
| Entity Explorer | Canonical identities, aliases and source evidence |
| Relationship Explorer | Interactive relationship networks and supporting context |
| SQL Analytics | Predefined analytical queries and CSV export |
| Quality and Diagnostics | Test summaries, database integrity and known limitations |

### 18.3 Overview

The overview provides database-driven information about:

- Processed documents
- Document processing statuses
- Raw entity counts
- Canonical entities
- Relationship categories
- Organisational and personal identity counts

### 18.4 Document Explorer

The document explorer enables inspection of:

- Original extracted Persian text
- Document metadata
- PDF previews where available
- Structured tables
- Raw entity mentions
- Extracted relationships
- Source locations
- Processing warnings
- Raw JSON artifacts

### 18.5 Entity Explorer

The entity explorer provides access to:

- Canonical personal identities
- Canonical organisational identities
- Alternative names
- Associated identifiers
- Original mentions
- Resolution methods
- Source documents

Search functionality uses the project's normalization logic to improve matching across Persian text variations.

### 18.6 Relationship Explorer

The relationship explorer supports graphical investigation of connected entities.

It provides:

- Interactive relationship graphs
- Relationship category inspection
- Canonical source and target identities
- Source document references
- Supporting extraction evidence

The graphs are visual representations of relational records.

The project does not require a dedicated graph database.

### 18.7 SQL Analytics

The analytics interface presents the included analytical queries and their results.

Features include:

- Multi-organisation relationship analysis
- Multiple-position analysis
- Query result tables
- CSV export
- SQL inspection

### 18.8 Quality and Diagnostics

The diagnostic interface presents available information about:

- Recorded automated test results
- Database integrity
- Foreign key validation
- Document-level processing coverage
- Known limitations

Test reports displayed by the dashboard reflect available stored reports rather than automatically executing the entire test suite.

### 18.9 Interface Design

The application incorporates:

- Dark analytical interface
- Persian right-to-left document rendering
- Plotly visualizations
- Interactive filtering
- Evidence-oriented exploration
- Read-only database access
- Local execution

### 18.10 Local Configuration

The Streamlit application is configured with:

| Property | Value |
|---|---|
| Server address | 127.0.0.1 |
| Port | 8501 |
| Theme | Dark |
| Usage statistics | Disabled |
| Database connection | Read-only |

Implementation:

- [Dashboard Application](app.py)
- [Streamlit Configuration](.streamlit/config.toml)

---

## 19. Reference Corpus and Results

### 19.1 Reference Corpus Composition

| File Format | Number of Documents |
|---|---:|
| PDF | 10 |
| TXT | 8 |
| DOCX | 1 |
| HTML with XLS extension | 1 |
| Total | 20 |

The reference corpus includes heterogeneous Persian documents with textual and tabular structures.

### 19.2 Processing Coverage

| Status | Documents | Percentage |
|---|---:|---:|
| Success | 19 | 95% |
| Partial | 1 | 5% |
| Failed | 0 | 0% |

The partially processed document requires OCR for additional usable content.

A successful processing status indicates pipeline completion. It does not establish that all information in the corresponding document was extracted correctly.

### 19.3 Observed Execution Performance

| Measurement | Recorded Value |
|---|---:|
| Corpus size | 20 documents |
| End-to-end execution time | 2.047 seconds |
| Execution architecture | Local |
| External AI service calls | Not required |
| GPU | Not required |

The execution time includes the recorded processing pipeline, entity resolution, database construction and predefined SQL queries.

The optional dashboard runs separately.

These results are environment-specific and do not constitute a formal scalability benchmark.

### 19.4 Extraction Evaluation Boundaries

A fully annotated independent reference dataset is not available.

Consequently, the project does not claim corpus-wide:

- Extraction precision
- Extraction recall
- Entity recognition F1-score
- Relationship extraction accuracy
- Entity resolution accuracy

Recorded extraction counts, processing statuses and software test results are separate measurements from predictive or extraction accuracy.

### 19.5 Research and Engineering Value

The observed results demonstrate that the implemented architecture can:

- Process heterogeneous Persian documents.
- Persist structured source observations.
- Build cross-document identity representations.
- Construct a relational intelligence database.
- Execute analytical queries over recorded relationships.
- Provide evidence-oriented interactive exploration.

Broader generalization requires additional evaluation.

---

## 20. Software Architecture and Engineering

### 20.1 Separation of Concerns

The implementation separates parsing, preprocessing, extraction, identity resolution, persistence, database construction and analytics.

This design limits unnecessary coupling between individual components.

### 20.2 Extensibility

The parser registry provides a mechanism for integrating additional supported document formats.

The layered extraction architecture enables new contextual rules to be introduced without replacing the complete document-processing framework.

### 20.3 Data Contracts

Python dataclasses define shared document and extraction representations.

These representations establish consistent inter-component contracts.

### 20.4 Error Handling

The system uses explicit processing statuses.

| Status | Interpretation |
|---|---|
| success | Document parser completed successfully |
| partial | Usable content exists, but extraction is incomplete |
| failed | Document processing could not be completed |

Warnings and errors remain available within persisted document artifacts.

Unsupported document formats are represented explicitly rather than silently omitted.

### 20.5 Deterministic Processing

Deterministic behavior is supported through:

- Stable document discovery order
- Rule-based extraction
- Structured source-location mapping
- Deterministic mention identifiers
- Deterministic canonical identity construction
- Stable alias ordering
- Manifest-driven database reconstruction

These properties support logical reproducibility under consistent inputs and compatible execution environments.

### 20.6 Storage Reliability

The storage implementation uses:

- Temporary JSON files
- Atomic individual-file replacement
- Manifest-based reconstruction
- Temporary relational database construction
- Foreign key validation
- SQLite integrity checks
- Replacement of the database after successful validation

### 20.7 Architectural Boundaries

| Concern | Responsible Component |
|---|---|
| Format identification | FileFormatDetector |
| Parser dispatch | ParserRegistry |
| Persian normalization | PersianNormalizer |
| PDF reading order | PDFTextInterpreter |
| Scalar entity extraction | ScalarExtractor |
| Contextual extraction | ContextualExtractor |
| Named entity extraction | NamedEntityExtractor |
| Extraction refinement | RefinedExtractor |
| Relationship construction | RelationshipExtractor |
| Canonical identity construction | EntityResolver |
| Raw evidence persistence | RawJSONStore |
| Relational construction | SQLiteStore |
| Pipeline orchestration | run.py |
| Interactive exploration | app.py |

### 20.8 Engineering Trade-offs

| Decision | Benefit | Limitation |
|---|---|---|
| Rule-based extraction | Explainability and local execution | Domain-specific extraction rules |
| Identifier-first resolution | Stronger identity evidence | Depends on correct identifier association |
| Conservative personal resolution | Reduces inappropriate merging | May preserve duplicate real-world identities |
| Normalized organisation matching | Handles naming variations | May incorrectly merge similar organisations |
| Raw JSON evidence layer | Inspectable extraction provenance | Additional storage requirements |
| SQLite reconstruction | Simple local reproducibility | Not designed for distributed write workloads |
| Local dashboard | Accessible analytical exploration | No dedicated multi-user authentication |

These decisions reflect the goals of a local, evidence-oriented document intelligence prototype.

---

## 21. Repository Structure

```text
persian-document-intelligence/
|
|-- .streamlit/
|   `-- config.toml
|
|-- src/
|   `-- pdi/
|       |-- models.py
|       |
|       |-- parsers/
|       |   |-- base.py
|       |   |-- detector.py
|       |   |-- registry.py
|       |   |-- txt_parser.py
|       |   |-- pdf_parser.py
|       |   |-- docx_parser.py
|       |   `-- html_parser.py
|       |
|       |-- preprocessing/
|       |   |-- persian.py
|       |   `-- pdf_text.py
|       |
|       |-- extraction/
|       |   |-- models.py
|       |   |-- patterns.py
|       |   |-- scalar_extractor.py
|       |   |-- contextual_extractor.py
|       |   |-- named_entity_extractor.py
|       |   |-- refined_extractor.py
|       |   `-- relationship_extractor.py
|       |
|       |-- resolution/
|       |   `-- entity_resolver.py
|       |
|       |-- storage/
|       |   |-- json_store.py
|       |   `-- sqlite_store.py
|       |
|       `-- pipeline/
|
|-- scripts/
|   |-- export_raw.py
|   |-- audit_extractions.py
|   |-- inspect_tables.py
|   |-- inspect_language.py
|   |-- inspect_entities.py
|   `-- inspect_relationships.py
|
|-- queries/
|   |-- multi_organisation_people.sql
|   `-- multiple_board_positions.sql
|
|-- tests/
|   |-- test_parsers.py
|   |-- test_normalization.py
|   |-- test_extraction.py
|   |-- test_json_store.py
|   `-- test_database.py
|
|-- corpus/
|-- outputs/
|-- app.py
|-- run.py
|-- requirements.txt
|-- .gitignore
`-- README.md
```

The tree highlights the primary software implementation and runtime directory layout.

Package initialization files and internal working documentation are omitted for readability.

The `pipeline/` package is currently a placeholder. End-to-end orchestration is implemented in `run.py`.

Input documents and generated artifacts should remain local unless their distribution is explicitly authorized.

---

## 22. Installation

### 22.1 Prerequisites

- Python 3.10
- pip
- Git
- Access to authorized input documents

The recorded development environment used Python 3.10.11 on Windows.

No GPU or external AI API credentials are required for the core pipeline.

### 22.2 Clone the Repository

```bash
git clone https://github.com/mahmmooudian/persian-document-intelligence.git
cd persian-document-intelligence
```

### 22.3 Create a Virtual Environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### 22.4 Install Dependencies

```bash
python -m pip install -r requirements.txt
```

Validate dependency consistency:

```bash
python -m pip check
```

The requirements file contains the recorded dependency versions.

Exact dependency availability and cross-platform compatibility have not been independently verified for every environment.

Use a compatible Python environment and document any dependency changes when comparing execution results.

### 22.5 Prepare Input Documents

Place documents that you are authorized to process inside a local corpus directory.

```text
corpus/
    example_01.txt
    example_02.pdf
    example_03.docx
    example_04.html
```

The filenames above are illustrative.

Avoid including confidential source documents in public repository copies.

---

## 23. Usage and Programmatic API

### 23.1 Run the Complete Pipeline

From the project root:

```bash
python run.py corpus/
```

This command performs:

1. Recursive document discovery.
2. File format detection.
3. Document parsing.
4. Persian preprocessing.
5. Entity extraction.
6. Relationship extraction.
7. Raw JSON export.
8. Entity resolution.
9. SQLite database construction.
10. SQL query execution.
11. Pipeline report generation.

### 23.2 Custom Output Directory

```bash
python run.py corpus/ --output local_outputs/
```

The command-line pipeline supports a custom output directory.

The dashboard uses the default `outputs/` directory unless its paths are changed in the application configuration.

### 23.3 Inspect Command-Line Options

```bash
python run.py --help
```

### 23.4 Run Raw Extraction Independently

```bash
python scripts/export_raw.py corpus/
```

Custom raw output directory:

```bash
python scripts/export_raw.py corpus/ --output local_outputs/raw/
```

### 23.5 Generate Extraction Audits

```bash
python scripts/audit_extractions.py
```

The diagnostic scripts support inspection of existing documents and extraction artifacts.

Their execution may require the corresponding default corpus or generated outputs.

### 23.6 Launch the Dashboard

First, generate the structured database in the default output directory.

```bash
python run.py corpus/
```

Then launch the application:

```bash
python -m streamlit run app.py
```

Open:

[http://localhost:8501](http://localhost:8501)

### 23.7 Programmatic Format Detection

```python
from pathlib import Path

from src.pdi.parsers.detector import FileFormatDetector


path = Path("corpus/example.pdf")

detected_format = FileFormatDetector.detect(path)

print(detected_format)
```

### 23.8 Programmatic Document Parsing

```python
from pathlib import Path

from src.pdi.parsers.registry import ParserRegistry


registry = ParserRegistry()

document = registry.parse(
    Path("corpus/example.pdf")
)

print("Format:", document.detected_format)
print("Status:", document.status)
print("Text blocks:", len(document.text_blocks))
print("Tables:", len(document.tables))
```

### 23.9 Persian Normalization

```python
from src.pdi.preprocessing.persian import PersianNormalizer


source = "شركت نمونه ۱۴۰۳"

result = PersianNormalizer.normalize(source)

print(result.text)
```

Expected output:

```text
شرکت نمونه 1403
```

The result also contains the original text and source offset mapping.

### 23.10 Information and Relationship Extraction

```python
from pathlib import Path

from src.pdi.parsers.registry import ParserRegistry

from src.pdi.extraction.relationship_extractor import (
    RelationshipExtractor,
)


registry = ParserRegistry()

document = registry.parse(
    Path("corpus/example.txt")
)

extractor = RelationshipExtractor()

result = extractor.extract(document)

print("Entities:", len(result.entities))
print("Relationships:", len(result.relationships))
print("Status:", result.status)
```

### 23.11 Reconstruct the SQLite Database

The database can be reconstructed independently from existing raw JSON artifacts.

```python
from pathlib import Path

from src.pdi.storage.sqlite_store import SQLiteStore


store = SQLiteStore(
    Path("outputs/structured/intelligence.sqlite")
)

report = store.build(
    Path("outputs/raw")
)

print(report["integrity"])
print(report["foreign_key_violations"])
print(report["counts"])
```

This operation requires valid raw artifacts and their corresponding manifest.

### 23.12 Query the Local Database

```python
import sqlite3

from contextlib import closing
from pathlib import Path


database = Path(
    "outputs/structured/intelligence.sqlite"
)

uri = database.resolve().as_uri() + "?mode=ro"

with closing(
    sqlite3.connect(uri, uri=True)
) as connection:

    count = connection.execute(
        "SELECT COUNT(*) FROM canonical_entities"
    ).fetchone()[0]

    print("Canonical entities:", count)
```

### 23.13 Runtime Output Structure

```text
outputs/
|
|-- raw/
|   |-- example_01.txt.json
|   |-- example_02.pdf.json
|   `-- manifest.json
|
|-- structured/
|   `-- intelligence.sqlite
|
`-- reports/
    |-- pipeline_report.json
    `-- final_tests.xml
```

The pipeline generates the raw artifacts, manifest, database and pipeline report.

A separate test execution is required to produce a new JUnit XML test report.

---

## 24. Testing and Quality Assurance

### 24.1 Testing Strategy

PDI includes automated tests covering multiple architectural layers.

The test suite investigates both individual component behavior and integrated pipeline functionality.

### 24.2 Recorded Test Results

| Test Module | Recorded Passing Cases |
|---|---:|
| Document parsing | 36 |
| Persian normalization | 28 |
| Information extraction | 20 |
| Raw JSON storage | 12 |
| Database integration | 24 |
| Total | 120 |

Recorded local result:

```text
120 passed in 11.19s
```

This represents a historical recorded execution, not a guarantee that every subsequent revision or environment passes the complete suite.

### 24.3 Parser Testing

Parser tests investigate:

- Format detection
- Supported document parsing
- Text extraction
- Table extraction
- Source location preservation
- Document processing statuses

### 24.4 Persian Normalization Testing

Normalization tests investigate:

- Arabic and Persian character conversion
- Persian digit conversion
- Arabic digit conversion
- Unicode compatibility forms
- Whitespace processing
- Original source preservation
- Normalized-to-original offset mapping

### 24.5 Extraction Testing

Extraction tests investigate selected examples of:

- Scalar extraction
- Contextual table extraction
- Person recognition
- Organisation recognition
- Identifier extraction
- Relationship extraction
- Selected refinement rules

### 24.6 Raw Storage Testing

Storage tests investigate:

- JSON serialization
- Schema structure
- Document hash consistency
- Entity identifier uniqueness
- Relationship reference consistency
- Manifest creation
- Raw evidence preservation

### 24.7 Database Integration Testing

Database tests investigate:

- Schema construction
- Canonical entity generation
- Corporate alias resolution
- Cross-document person resolution
- Relationship preservation
- SQL query behavior
- Foreign key integrity
- Logical database reconstruction

### 24.8 Run the Complete Test Suite

```bash
python -m pytest tests/ -q
```

Some tests depend on specific reference corpus documents and generated artifacts.

A source-only or privacy-sanitized repository copy may require replacement synthetic fixtures before the entire original test suite can run.

### 24.9 Run Normalization Tests

```bash
python -m pytest tests/test_normalization.py -v
```

### 24.10 Run Database Integration Tests

```bash
python -m pytest tests/test_database.py -v
```

### 24.11 Generate a JUnit XML Report

After creating the output report directory:

```bash
python -m pytest tests/ -q --junitxml=outputs/reports/final_tests.xml
```

### 24.12 Verify Python Source Syntax

```bash
python -m compileall src scripts tests app.py run.py
```

### 24.13 Continuous Integration Status

The repository contains an automated test suite intended for local execution.

A GitHub Actions continuous integration workflow is not currently configured in the inspected repository revision.

### 24.14 Evaluation Boundaries

Passing implementation tests demonstrates expected behavior for tested scenarios.

It does not establish:

- Perfect extraction accuracy.
- Complete entity resolution correctness.
- Generalization to unseen document layouts.
- Production-grade security.
- Correct interpretation of every financial or legal statement.

---

## 25. Reproducibility

### 25.1 Reproducible Processing

The core processing pipeline uses deterministic extraction and resolution methods.

For consistent inputs and compatible software environments, the project aims to produce equivalent logical extraction and database outputs.

### 25.2 Reproducibility Components

| Component | Mechanism |
|---|---|
| Source document identity | SHA-256 hashes |
| Document processing order | Deterministic sorting |
| Information extraction | Explicit rules |
| Mention identity | Deterministic digest |
| Canonical identity | Deterministic construction |
| Raw extraction storage | Versioned JSON |
| Database reconstruction | Manifest-driven build |
| Relational integrity | SQLite validation |
| Software environment | Pinned dependency record |
| Behavior verification | Automated tests |

### 25.3 Logical Reconstruction

The structured database can be regenerated from persisted raw JSON records without reparsing every original document.

This supports independent investigation of:

- Entity resolution
- Database construction
- Query semantics
- Relationship evidence mapping

Repeated reconstruction does not append duplicate records to an existing database.

### 25.4 Reproducibility Boundaries

Exact reproduction of the historical reference-corpus results requires the corresponding authorized source files or raw artifacts.

A source-only repository permits inspection and execution of the implementation using suitable local inputs.

It does not independently reproduce historical results when the original corpus is unavailable.

### 25.5 Local Execution

The core processing pipeline does not require:

- External large language models
- Commercial AI APIs
- Hosted inference services
- GPU acceleration
- Remote database servers

Dependencies may require network access during initial installation.

---

## 26. Known Limitations

The current system is a functional document intelligence prototype.

Its limitations are intentionally documented.

### 26.1 OCR

Image-only PDF processing is not supported.

Documents without usable text may require an independent OCR solution.

### 26.2 Persian PDF Reading Order

Reading-order recovery relies on heuristic interpretation.

Complex layouts and mixed-direction text can still produce incorrect interpretations.

### 26.3 Financial Information Extraction

Complex financial statements, monetary units and numeric classifications are incompletely handled.

### 26.4 Shareholding Relationships

Financial ownership and shareholding relationships are not comprehensively represented in the current canonical relationship model.

### 26.5 Identifier Validation

Identifier validation is structural.

Complete national identifier checksum validation is not implemented.

### 26.6 Date Validation

Date normalization supports selected patterns but does not fully implement Persian calendar rules.

### 26.7 Entity Boundary Errors

Domain-specific rules may incorrectly identify the boundaries of person names, organisation names or financial expressions.

### 26.8 Entity Resolution Ambiguity

Exact normalized organisation-name matching may produce incorrect associations.

Conservative person resolution may also leave multiple unresolved observations for one real-world person.

### 26.9 Historical Relationship Interpretation

Current and historical roles are not comprehensively distinguished.

The presence of a recorded relationship does not establish that the relationship remains active.

### 26.10 Native Spreadsheet Support

HTML content using an XLS extension is supported.

General legacy binary XLS and native XLSX parsing are not currently implemented in the parser registry.

### 26.11 Independent Accuracy Evaluation

A complete independently annotated evaluation corpus is not available.

Corpus-wide precision, recall, F1-score and entity resolution accuracy are not claimed.

### 26.12 Scalability

The reference results were obtained from a relatively small document collection.

Distributed ingestion, large-scale concurrent processing and production-scale throughput have not been established.

### 26.13 Multi-User Deployment

The application is designed for local execution.

Dedicated authentication, authorization and multi-tenant isolation are not implemented.

---

## 27. Privacy and Security

### 27.1 Local-First Processing

The pipeline processes documents locally without requiring external AI inference services.

This reduces the need to transmit document content to third-party model providers.

Local processing alone does not guarantee complete data security.

### 27.2 Data Sensitivity

Corporate and administrative documents may contain:

- Personal identifiers
- Corporate identifiers
- Financial information
- Organisational relationships
- Private correspondence
- Other confidential information

Only process documents that you are authorized to access.

### 27.3 Dashboard Access

The dashboard is configured to bind to localhost.

Its database connection uses read-only mode.

These controls do not provide comprehensive authentication or authorization.

The application should not be exposed publicly without appropriate access controls and additional security review.

### 27.4 Data Storage Considerations

Raw JSON artifacts and SQLite databases can contain original extracted text and sensitive identifiers.

The project does not implement encryption at rest or comprehensive automatic redaction.

Deterministic SHA-256 identifiers are not substitutes for encryption or anonymization.

### 27.5 Public Distribution

Before distributing a repository copy, ensure that the following content is removed or appropriately sanitized:

- Original confidential documents
- Raw extraction artifacts
- Generated relational databases
- Reports containing personal identifiers
- Sensitive test fixtures
- Local secrets and credentials
- Confidential material retained in Git history

Public demonstrations should use synthetic, appropriately licensed or explicitly authorized documents.

### 27.6 Interpretation Responsibility

Extracted facts and inferred identity associations may contain errors.

They should not be treated as authoritative legal, financial or personal intelligence without independent verification.

---

## 28. Future Development

The following items describe possible technical extensions rather than implemented capabilities.

| Development Direction | Objective |
|---|---|
| Local OCR integration | Process scanned and image-only documents |
| Native XLS and XLSX parsers | Extend spreadsheet format support |
| Advanced Persian layout analysis | Improve mixed-direction document interpretation |
| Identifier checksum validation | Strengthen identifier quality checks |
| Financial unit normalization | Improve monetary consistency |
| Persian calendar validation | Strengthen date processing |
| Shareholding extraction | Expand financial relationship coverage |
| Temporal relationship modeling | Distinguish historical and current observations |
| Human review workflows | Investigate ambiguous identities |
| Annotated evaluation corpus | Measure extraction precision, recall and F1-score |
| Synthetic public test fixtures | Improve privacy-safe reproducibility |
| Batch processing improvements | Investigate larger document collections |
| Automated CI workflows | Strengthen ongoing engineering validation |
| Structured API | Support integration with external applications |
| Data redaction | Improve safe evidence export |
| Access control | Support authorized multi-user deployments |

---

## 29. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application and data engineering |
| PyMuPDF | PDF parsing and document structure |
| python-docx | DOCX parsing |
| Beautiful Soup | HTML and table parsing |
| Regular expressions | Deterministic information extraction |
| Python Unicode utilities | Persian text normalization |
| Dataclasses | Structured data models |
| SHA-256 | Deterministic identifiers and document hashing |
| JSON | Raw evidence persistence |
| SQLite | Relational intelligence database |
| SQL | Organisational relationship analytics |
| Pandas | Tabular data processing |
| Streamlit | Interactive dashboard |
| Plotly | Interactive visualizations |
| Pytest | Automated software testing |
| Git | Version control |

The dependency record also includes openpyxl.

Native XLSX parsing is not currently exposed through the parser registry.

---

## 30. Development Transparency

Persian Document Intelligence was developed through an iterative engineering workflow involving:

- Problem analysis
- Corpus inspection
- Modular architecture design
- Implementation
- Extraction refinement
- Automated testing
- Database validation
- Evidence inspection
- Technical documentation

AI-assisted development tools, including ChatGPT, were used to support architecture discussions, implementation drafts, debugging, test development and documentation.

The runtime extraction pipeline does not depend on ChatGPT or another external generative AI service.

Recorded results are presented alongside their evaluation limitations to support transparent technical review.

---

## 31. Author

### Amir Mohammad Mahmoudian

**AI Engineer | Machine Learning Developer | Data Engineering**

Research and engineering interests:

- Artificial Intelligence
- Natural Language Processing
- Document Intelligence
- Information Extraction
- Entity Resolution
- Data Engineering
- Relational Data Modeling
- Machine Learning
- Explainable AI Systems
- Software Architecture

### Professional Links

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/mahmmooudian)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/amirmohmmadmahmoudian/)

[![Portfolio](https://img.shields.io/badge/Portfolio-2563EB?style=for-the-badge)](https://mahmmooudian.github.io/)

### Related Projects

- [Adaptive Document Intelligence RAG](https://github.com/mahmmooudian/adaptive-document-intelligence-rag)
- [Controlled Order Agent](https://github.com/mahmmooudian/controlled-order-agent)
- [Water Network AI Analyzer](https://github.com/mahmmooudian/water-network-ai-analyzer)
- [Med-AGCNet V2](https://github.com/mahmmooudian/Med-AGCNet-V2)

---

## 32. License and Data Rights

No explicit source-code license is currently provided in the inspected repository.

Third-party libraries and external documents remain subject to their respective licenses and usage conditions.

Source-code availability does not automatically grant permission to redistribute confidential or third-party document contents.

---

**Persian Document Intelligence**

*Evidence Preservation · Deterministic NLP · Entity Resolution · Relational Analytics · Modular Data Engineering*
