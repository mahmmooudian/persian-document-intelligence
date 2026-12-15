# Persian Document Intelligence (PDI)

### Evidence-Preserving Information Extraction, Entity Resolution and Relational Analytics for Persian Documents

**Natural Language Processing · Document Intelligence · Data Engineering · Information Extraction · Entity Resolution · Software Engineering**

[![Engineering CI](https://github.com/mahmmooudian/persian-document-intelligence/actions/workflows/ci.yml/badge.svg)](https://github.com/mahmmooudian/persian-document-intelligence/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Streamlit](https://img.shields.io/badge/Interface-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Plotly](https://img.shields.io/badge/Visualization-Plotly-3F4F75?logo=plotly&logoColor=white)](https://plotly.com/python/)
[![Tests](https://img.shields.io/badge/Recorded%20Tests-120%20Passed-brightgreen)](#24-testing-and-quality-assurance)
[![Architecture](https://img.shields.io/badge/Architecture-Modular-2563EB)](#5-system-architecture)
[![Execution](https://img.shields.io/badge/Execution-Local-0891B2)](#25-reproducibility)
[![Status](https://img.shields.io/badge/Status-Engineering%20Prototype-7C3AED)](#26-known-limitations)

---

## 1. Executive Summary

Persian Document Intelligence (PDI) is a local, evidence-preserving document intelligence system designed to transform heterogeneous Persian-language documents into structured, traceable, and queryable information.

The project combines deterministic Natural Language Processing, contextual information extraction, cross-document entity resolution, relational database construction, and interactive analytics within a modular software architecture.

The system addresses challenges commonly encountered in Persian corporate, administrative, legal, and financial documents:

- Heterogeneous document formats.
- Persian and Arabic Unicode variations.
- Right-to-left document representations.
- Visually reversed PDF text.
- Inconsistent numerical representations.
- Semi-structured financial information.
- Complex document tables.
- Ambiguous person and organisation identities.
- Alternative organisational names.
- Cross-document relationships.
- Preservation of original source evidence.

The core pipeline operates locally without requiring a GPU, an external Large Language Model, a commercial AI API, or a remote database server.

An independent Streamlit presentation layer provides interactive exploration of documents, extracted entities, canonical identities, organisational relationships, source evidence, and analytical results.

PDI is designed around the following principles:

- Evidence preservation.
- Deterministic processing.
- Explainable information extraction.
- Conservative identity resolution.
- Relational integrity.
- Reproducible data processing.
- Modular software architecture.
- Transparent engineering validation.

The project represents an evidence-oriented document intelligence engineering prototype rather than a production-certified intelligence platform.

---

## 2. Project at a Glance

### 2.1 Recorded Engineering Results

The following results were recorded during local execution against a heterogeneous reference corpus containing 20 documents.

| Metric | Recorded Result |
|---|---:|
| Input documents | 20 |
| Successfully processed documents | 19 |
| Partially processed documents | 1 |
| Failed documents | 0 |
| Successful processing rate | 95% |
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
| Relational database tables | 10 |
| Foreign key violations | 0 |
| Recorded resolution warnings | 0 |
| Historical automated tests passed | 120 / 120 |
| Recorded pipeline execution time | 2.047 seconds |

These measurements describe a recorded reference execution.

Processing completion, extracted entity counts, database integrity, and software test results must not be interpreted as corpus-wide information extraction accuracy.

### 2.2 Capability Matrix

| Capability | Implementation Status |
|---|---|
| Multi-format document ingestion | Implemented |
| Content-based format detection | Implemented |
| Unified document representation | Implemented |
| Persian Unicode normalization | Implemented |
| Source offset preservation | Implemented |
| Context-aware table extraction | Implemented |
| Named entity extraction | Rule-based |
| Relationship extraction | Rule-based and contextual |
| Cross-document entity resolution | Identifier-first |
| Entity alias management | Implemented |
| Evidence-preserving JSON storage | Implemented |
| Relational database construction | Implemented |
| SQL relationship analytics | Implemented |
| Interactive dashboard | Implemented |
| Automated software tests | Implemented |
| GitHub Actions CI | Configured |
| Optical Character Recognition | Not implemented |
| Native XLSX parsing | Not implemented |
| Multi-user authentication | Not implemented |
| External LLM requirement | None |

### 2.3 Engineering Documentation

| Document | Purpose |
|---|---|
| [README.md](README.md) | System architecture, installation, usage, and engineering overview |
| [UNDERSTANDING.md](UNDERSTANDING.md) | Data understanding and engineering requirements |
| [DECISIONS.md](DECISIONS.md) | Architecture Decision Records |
| [CHECK.md](CHECK.md) | Engineering validation and extraction quality evaluation |
| [requirements.txt](requirements.txt) | Recorded Python dependency versions |
| [ci.yml](.github/workflows/ci.yml) | Automated continuous integration workflow |

---

## 3. Table of Contents

- [Executive Summary](#1-executive-summary)
- [Project at a Glance](#2-project-at-a-glance)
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

Corporate and administrative information is frequently distributed across heterogeneous document collections.

Relevant facts may appear in:

- Corporate announcements.
- Board-member descriptions.
- Registration documents.
- Administrative correspondence.
- Financial disclosures.
- Document paragraphs.
- PDF text blocks.
- Semi-structured tables.
- Spreadsheet-like HTML reports.

Directly querying these documents is difficult because the information is not represented through a consistent structured data model.

Persian-language documents introduce additional challenges associated with Unicode normalization, bidirectional text, numerical notation, visual rendering, and inconsistent document layouts.

### 4.2 Information Extraction Problem

The system must identify relevant structured information while preserving the evidence from which each observation was derived.

Supported information categories include:

- Person names.
- Organisation names.
- Corporate national identifiers.
- Personal national codes.
- Registration numbers.
- Dates.
- Financial amounts.
- Organisational roles.
- Percentages.
- Share counts.

Extraction alone does not establish that different mentions belong to the same real-world entity.

### 4.3 Entity Resolution Problem

Different documents may refer to the same organisation using legal names, abbreviated names, historical names, or alternative spelling conventions.

Similarly, different individuals may share identical names.

A reliable resolution system must distinguish between:

- References to the same identity.
- Different identities with similar names.
- Conflicting identity information.
- Observations that cannot be resolved reliably.

PDI prioritizes explicitly associated identifiers and applies conservative rules when identity evidence is incomplete.

### 4.4 Engineering Objectives

The primary engineering objectives are to:

1. Establish a consistent document-processing architecture.
2. Detect document formats using content evidence.
3. Preserve original extracted text and source locations.
4. Normalize Persian text without destroying provenance.
5. Extract structured entities and relationships.
6. Resolve identities conservatively across documents.
7. Preserve raw observations independently of canonical identities.
8. Construct a validated relational database.
9. Support analytical SQL queries.
10. Provide interactive evidence exploration.
11. Establish reproducible local processing.
12. Validate implementation behavior through automated testing.
13. Report extraction limitations transparently.

Detailed engineering requirements are documented in [UNDERSTANDING.md](UNDERSTANDING.md).

---

## 5. System Architecture

### 5.1 End-to-End Architecture

```mermaid
flowchart TD
    A["Source documents"] --> B["Format detection"]
    B --> C["Parser registry"]
    C --> D["Unified document representation"]
    D --> E["Persian preprocessing"]
    E --> F["Information extraction"]
    F --> G["Relationship extraction"]
    G --> H["Raw JSON storage"]
    H --> I["Entity resolution"]
    I --> J["SQLite database"]
    J --> K["SQL analytics"]
    J --> L["Streamlit dashboard"]
    H --> L
    K --> M["Execution reports"]
```

### 5.2 Architectural Layers

| Layer | Responsibility |
|---|---|
| Ingestion | Document discovery and input validation |
| Detection | Content-based format identification |
| Parsing | Text, table, and source-location extraction |
| Preprocessing | Persian text normalization and reading-order interpretation |
| Extraction | Entity identification and contextual interpretation |
| Relationship | Evidence-backed relationship construction |
| Raw persistence | Versioned JSON storage |
| Resolution | Cross-document canonical identity construction |
| Database | Relational storage and consistency verification |
| Analytics | Structured SQL relationship queries |
| Presentation | Interactive intelligence exploration |
| Validation | Automated tests, diagnostics, and CI |

### 5.3 Separation of Responsibilities

The raw JSON layer establishes a boundary between document extraction and relational data construction.

Document parsers and extraction components do not depend on the generated relational database.

Entity resolution operates on persisted extraction records.

The database can be reconstructed independently from valid raw artifacts and their manifest.

The dashboard operates as a separate presentation layer and does not require modification of the underlying extraction engine.

### 5.4 Architectural Principles

- Separation of concerns.
- Explicit component responsibilities.
- Stable data contracts.
- Extensible parser registration.
- Evidence-preserving transformations.
- Deterministic identity construction.
- Conservative ambiguity handling.
- Independent storage reconstruction.
- Explicit failure reporting.

### 5.5 Architectural Decisions

The major architectural decisions are documented in [DECISIONS.md](DECISIONS.md).

These decisions describe the implementation rationale, alternatives, consequences, trade-offs, verification methods, and known limitations.

---

## 6. Document Processing Pipeline

### 6.1 Document Discovery

The pipeline recursively discovers files inside the configured input directory.

Files are processed in deterministic path order.

Duplicate filenames within a corpus are rejected because raw JSON artifacts are addressed using source filenames.

### 6.2 Format Detection

Document format detection evaluates file signatures and content structures rather than relying exclusively on filename extensions.

This allows the system to identify files whose extensions do not accurately represent their actual content.

### 6.3 Document Parsing

Each supported parser converts its source document into a unified `ParsedDocument` representation.

The representation may contain:

- Original extracted text.
- Text blocks.
- Tables.
- Table cells.
- Document metadata.
- File hashes.
- Source locations.
- Processing status.
- Warnings.
- Errors.

### 6.4 Persian Preprocessing

The preprocessing layer creates a matching-friendly representation of Persian text.

Original source content remains available through explicit source-span mappings.

### 6.5 Information Extraction

Information extraction combines:

- Regular expression patterns.
- Domain-specific linguistic rules.
- Contextual table interpretation.
- Identifier association.
- Named entity recognition rules.
- Extraction refinement.

### 6.6 Relationship Construction

Extracted entities are connected using supported relationship categories and associated document evidence.

### 6.7 Raw Persistence

Parsed document content and extraction results are persisted into versioned JSON artifacts.

A corpus manifest records document identities, processing statuses, and aggregate extraction statistics.

### 6.8 Entity Resolution

The resolution subsystem groups raw person and organisation mentions into canonical identities when the available evidence supports consolidation.

### 6.9 Relational Construction

The SQLite database is reconstructed from persisted raw artifacts.

Database integrity and foreign key consistency are checked before replacing the previous database.

### 6.10 Analytics and Reporting

Predefined SQL queries are executed against the structured database.

The pipeline generates a JSON execution report containing aggregate processing results, database statistics, analytical query results, and elapsed execution time.

---

## 7. Supported Document Formats

### 7.1 Format Support Matrix

| Format | Implementation | Supported Features |
|---|---|---|
| TXT | Native Python | UTF-8 text and source offsets |
| PDF | PyMuPDF | Text blocks, pages, bounding boxes, and tables |
| DOCX | python-docx | Paragraphs, tables, headers, footers, and text boxes |
| HTML | Beautiful Soup | Document text, structured tables, and merged cells |
| HTML with XLS extension | Content-based routing | Spreadsheet-like HTML table interpretation |

### 7.2 Content-Based Detection

| Detected Evidence | Interpreted Format |
|---|---|
| PDF file signature | PDF |
| ZIP structure containing Word document content | DOCX |
| ZIP structure containing workbook content | XLSX |
| OLE compound-file signature | Legacy Office container |
| Recognizable HTML structure | HTML |
| Valid UTF-8 textual content | TXT |
| Empty file content | Empty |
| Unrecognized content | Unsupported or unknown |

Detection of a file format does not automatically imply parsing support.

Native XLSX workbooks and legacy binary XLS files are not currently supported by the parser registry.

The implemented XLS-compatible behavior applies specifically to HTML content stored under an XLS filename.

### 7.3 Parser Selection

```mermaid
flowchart TD
    A["Input file"] --> B["Content-based detector"]
    B --> C{"Parser available?"}
    C -->|Yes| D["Registered parser"]
    C -->|No| E["Failed document record"]
    D --> F["Parsed document"]
    E --> F
```

### 7.4 Parser Registry

The parser registry provides centralized parser selection and execution.

New parser implementations can be registered without redesigning downstream extraction and storage components.

Implementation:

- [Base Parser](src/pdi/parsers/base.py)
- [Format Detector](src/pdi/parsers/detector.py)
- [Parser Registry](src/pdi/parsers/registry.py)

### 7.5 PDF Parsing

The PDF parser supports:

- Page-level processing.
- Text-block extraction.
- Bounding-box preservation.
- Table detection.
- Table-cell extraction.
- Empty-page reporting.
- OCR requirement identification.

Image-only PDFs are not processed through OCR.

Documents without usable textual content are retained with an appropriate incomplete processing status and diagnostic warnings.

Implementation: [pdf_parser.py](src/pdi/parsers/pdf_parser.py)

### 7.6 DOCX Parsing

The DOCX parser supports:

- Main document paragraphs.
- Tables and merged cells.
- Headers.
- Footers.
- Text boxes represented in document XML.
- Structural source references.

The implementation attempts to avoid duplicate observations that can arise from merged cells and repeated document structures.

Implementation: [docx_parser.py](src/pdi/parsers/docx_parser.py)

### 7.7 HTML Parsing

The HTML parser supports:

- Document-level textual content.
- Structured tables.
- Row and column positions.
- Row spans.
- Column spans.
- Merged-cell interpretation.
- Text outside tables.

Implementation: [html_parser.py](src/pdi/parsers/html_parser.py)

### 7.8 TXT Parsing

The TXT parser preserves original UTF-8 content and provides source-text offsets.

Invalid UTF-8 input is reported through explicit processing errors.

Implementation: [txt_parser.py](src/pdi/parsers/txt_parser.py)

---

## 8. Unified Document Representation

### 8.1 Core Data Contracts

| Model | Responsibility |
|---|---|
| SourceLocation | Original source coordinates and structural references |
| TextBlock | Extracted source text and its location |
| TableCell | Individual table observation |
| DocumentTable | Structured collection of table cells |
| ParsedDocument | Unified parsed document representation |
| ExtractedEntity | Raw entity observation |
| ExtractedRelationship | Evidence-backed entity relationship |
| ExtractionResult | Document-level extraction result |

### 8.2 Parsed Document Contract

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

A consistent document contract reduces coupling between format-specific parsers and information extraction components.

### 8.3 Source Location Contract

| Field | Description |
|---|---|
| file_name | Original document filename |
| page | PDF page reference |
| paragraph | Paragraph reference |
| table | Table identifier |
| row | Table row |
| column | Table column |
| start_offset | Starting character position |
| end_offset | Exclusive ending character position |
| bbox | Spatial bounding box |
| section | Document section |

Not every source format provides every location field.

Character offsets may refer to the complete document text or to a specific block or table cell.

Relevant extraction metadata distinguishes source-location contexts where applicable.

### 8.4 Processing Statuses

| Status | Meaning |
|---|---|
| success | Processing completed successfully |
| partial | Processing or supported information recovery was incomplete |
| failed | Processing could not be completed |

Warnings and errors are preserved as part of the document representation.

Implementation:

- [Document Models](src/pdi/models.py)
- [Extraction Models](src/pdi/extraction/models.py)

---

## 9. Persian Language Processing

### 9.1 Language-Specific Challenges

Persian document processing requires careful handling of:

- Persian and Arabic character variants.
- Persian and Arabic digits.
- Unicode presentation forms.
- Zero-width characters.
- Bidirectional formatting controls.
- Non-breaking spaces.
- Combining marks.
- Repeated whitespace.
- Numerical separators.
- Visually reversed PDF text.

Equivalent textual expressions may have different underlying Unicode representations.

### 9.2 Unicode Normalization

The Persian normalization subsystem applies relevant transformations such as:

| Transformation | Purpose |
|---|---|
| Unicode compatibility normalization | Standardize equivalent character representations |
| Arabic-to-Persian mapping | Reduce character variations |
| Digit conversion | Standardize Persian and Arabic digits |
| Separator normalization | Improve numerical matching |
| Formatting character removal | Improve text consistency |
| Whitespace normalization | Reduce representation differences |
| Combining mark removal | Improve pattern compatibility |

### 9.3 Source-Preserving Normalization

Example using synthetic text:

```text
Original:
شركت نمونه ۱۴۰۳/۰۵/۱۳

Normalized:
شرکت نمونه 1403/05/13
```

The normalized representation is used for matching and contextual interpretation.

The original source representation remains available for evidence retrieval.

### 9.4 Offset Mapping

```mermaid
flowchart TD
    A["Original source text"] --> B["Persian normalizer"]
    B --> C["Normalized text"]
    B --> D["Original span mapping"]
    C --> E["Pattern matching"]
    E --> F["Normalized match"]
    F --> D
    D --> G["Recovered source evidence"]
```

The normalized character sequence retains mappings to original source spans.

This supports recovery of the original substring associated with a normalized extraction result.

For an extracted span, the preserved source text can be expressed as:

```text
original_text = source_text[start_offset:end_offset]
```

The applicable source text depends on the location context of the observation.

### 9.5 Persian PDF Reading Order

Some PDF files contain Persian text stored in visual rather than logical reading order.

The PDF interpretation layer uses domain-specific heuristics to:

1. Normalize candidate text.
2. Generate candidate reversed representations.
3. Preserve numeric token order where applicable.
4. Identify recognizable contextual markers.
5. Select a candidate reading order.

The interpreted representation does not overwrite the original source evidence.

This mechanism is heuristic and is not a general-purpose document layout reconstruction algorithm.

Implementation:

- [PersianNormalizer](src/pdi/preprocessing/persian.py)
- [PDFTextInterpreter](src/pdi/preprocessing/pdf_text.py)

---

## 10. Information Extraction

### 10.1 Extraction Strategy

PDI implements deterministic domain-specific information extraction.

The system combines:

- Regular expression recognition.
- Persian text normalization.
- Structural document interpretation.
- Contextual table analysis.
- Entity identification rules.
- Evidence location recovery.
- Extraction refinement.

The implementation does not depend on a separately trained neural Named Entity Recognition model.

### 10.2 Supported Entity Categories

| Entity Type | Meaning | Recorded Mentions |
|---|---|---:|
| organisation | Organisation or corporate name | 72 |
| person | Personal name | 27 |
| date | Date observation | 68 |
| amount | Financial amount | 11 |
| national_id | Corporate national identifier | 31 |
| national_code | Personal national code | 27 |
| registration_number | Registration number | 12 |
| role | Organisational role | 66 |
| percentage | Percentage value | 35 |
| share_count | Number of shares | 10 |
| **Total** | **Raw observations** | **359** |

Recorded counts describe extracted observations rather than independently validated true positives.

### 10.3 Extraction Engine Hierarchy

```mermaid
flowchart TD
    A["ScalarExtractor"] --> B["ContextualExtractor"]
    B --> C["NamedEntityExtractor"]
    C --> D["RefinedExtractor"]
    D --> E["RelationshipExtractor"]
```

Each extraction stage extends the capabilities of the preceding implementation.

### 10.4 Scalar Extraction

Scalar extraction identifies structured expressions including:

- Dates.
- Financial amounts.
- Corporate identifiers.
- Personal identifiers.
- Registration numbers.
- Percentages.
- Share counts.
- Organisational roles.

Patterns operate over normalized source text.

Matched spans are mapped back to their original source representation.

### 10.5 Named Entity Extraction

Named entity extraction uses domain-specific context.

Supported recognition patterns include:

- Corporate announcement headers.
- Identifier-associated personal names.
- Administrative expressions.
- Board-member descriptions.
- Auditor references.
- Organisation names within structured tables.

### 10.6 Extraction Refinement

Refinement rules address selected observed issues:

- Overextended organisation boundaries.
- Incorrect classification of aggregate table labels.
- Alternative identifier terminology.
- Selected financial expression patterns.
- Duplicate raw mention identifiers.

The refinement layer improves supported document patterns but does not guarantee generalization to unseen document collections.

### 10.7 Historical Extraction Evolution

| Development Stage | Approach | Raw Mentions |
|---|---|---:|
| V1 | Scalar extraction | 188 |
| V2 | Context-aware extraction | 279 |
| V3 | Named entity extraction | 354 |
| V5 | Refined extraction and relationships | 359 |

These historical development stages describe extraction evolution, not published software release versions.

An increase in mention count does not independently establish improved precision or recall.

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

### 10.9 Deterministic Mention Identifiers

Raw mention identifiers are generated using SHA-256-based construction.

Relevant identity inputs include the document hash, entity category, source text, and source location.

Deterministic identifiers support repeated processing and evidence traceability.

They do not provide anonymization or encryption.

Implementation:

- [Extraction Patterns](src/pdi/extraction/patterns.py)
- [Scalar Extractor](src/pdi/extraction/scalar_extractor.py)
- [Named Entity Extractor](src/pdi/extraction/named_entity_extractor.py)
- [Refined Extractor](src/pdi/extraction/refined_extractor.py)

---

## 11. Context-Aware Extraction

### 11.1 Tabular Information Interpretation

Numerical and textual values in corporate documents frequently depend on their structural context.

An isolated numerical value may represent:

- A financial amount.
- A corporate identifier.
- A percentage.
- A share count.
- A registration number.
- An unrelated table index.

PDI uses contextual interpretation to reduce ambiguity between these categories.

### 11.2 Structural Context

The contextual extractor considers available information such as:

- Header labels.
- Column positions.
- Row membership.
- Neighbouring cells.
- Document terminology.
- Associated identifiers.
- Candidate reading order.

### 11.3 Conceptual Example

The following example contains fictional values.

| Organisation | Role | Share Count |
|---|---|---:|
| Fictional Company A | Board member | 1,000 |

The numeric value is interpreted using the associated column heading rather than being treated as an unrestricted numeric expression.

### 11.4 Raw and Interpreted Representations

| Representation | Responsibility |
|---|---|
| Original cell text | Source evidence |
| Normalized cell text | Pattern matching |
| Interpreted reading order | Contextual processing |
| Entity category | Structured interpretation |
| Original source location | Evidence traceability |

Implementation: [ContextualExtractor](src/pdi/extraction/contextual_extractor.py)

---

## 12. Relationship Extraction

### 12.1 Relationship Contract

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

### 12.2 Implemented Relationship Types

| Relationship Type | Source | Target | Recorded Count |
|---|---|---|---:|
| holds_position | Person | Organisation | 31 |
| represents | Person | Organisation | 20 |
| audits | Auditing organisation | Organisation | 5 |
| has_national_id | Organisation | Identifier mention | 31 |
| has_national_code | Person | Identifier mention | 27 |
| **Total** | | | **114** |

### 12.3 Relationship Semantics

#### Organisational positions

```text
Person -> holds_position -> Organisation
```

Represents an organisational position supported by extracted document evidence.

#### Representation

```text
Person -> represents -> Organisation
```

Represents an observed representation relationship.

Representation does not necessarily imply employment.

#### Auditing

```text
Auditing Organisation -> audits -> Organisation
```

Represents an extracted auditor association.

#### Identifier associations

```text
Organisation -> has_national_id -> Identifier
Person -> has_national_code -> Identifier
```

These associations provide identity evidence for entity resolution.

### 12.4 Evidence Preservation

Relationship observations retain:

- Source mention references.
- Target mention references.
- Supporting source text.
- Document identity.
- Document location.
- Organisational role.
- Associated date when available.
- Relevant metadata.

Dates are not assigned when the implemented extraction rules cannot establish a supported association.

### 12.5 Deterministic Relationship Identifiers

Relationship identifiers are constructed from structured relationship evidence.

The identity construction incorporates relevant mention references, relationship semantics, source location, role, and contextual evidence.

### 12.6 Raw and Canonical Relationships

The recorded relationship distribution can be summarized as:

```text
Raw relationships             = 114
Corporate identifier links    = 31
Personal identifier links     = 27
Canonical relationships       = 56
```

Identifier associations remain available in raw storage.

They support canonical identity construction but are not duplicated as ordinary organisational relationships in the canonical analytics layer.

Implementation: [RelationshipExtractor](src/pdi/extraction/relationship_extractor.py)

---

## 13. Entity Resolution

### 13.1 Resolution Objectives

The entity resolution subsystem transforms individual raw mentions into canonical person and organisation identities.

Its objectives include:

- Reducing duplicate canonical identities.
- Avoiding inappropriate identity merging.
- Preserving alternative names.
- Maintaining source observations.
- Reconstructing cross-document relationships.
- Preserving ambiguous observations.

### 13.2 Identifier-First Resolution

| Entity Category | Preferred Identity Evidence |
|---|---|
| Organisation | Corporate national identifier |
| Person | Personal national code |

Explicitly associated identifiers receive priority over name-based evidence.

Identifier structure and length are considered, but comprehensive national identifier checksum validation is not currently implemented.

### 13.3 Resolution Decision Flow

```mermaid
flowchart TD
    A["Raw entity mention"] --> B{"Conflicting identifiers?"}
    B -->|Yes| C["Preserve conflict"]
    B -->|No| D{"Explicit identifier?"}
    D -->|Yes| E["Identifier-based identity"]
    D -->|No| F{"Organisation?"}
    F -->|No| G["Unresolved person"]
    F -->|Yes| H{"Unique identifier-backed name?"}
    H -->|Yes| I["Exact-name association"]
    H -->|No| J{"Ambiguous name?"}
    J -->|Yes| K["Preserve ambiguity"]
    J -->|No| L["Name-only identity"]
```

### 13.4 Resolution Methods

| Resolution Method | Interpretation |
|---|---|
| explicit_identifier | Direct identifier-backed resolution |
| unique_exact_name_match | Unique normalized organisation-name association |
| name_only_unverified | Organisation identity based on normalized name |
| identifier_conflict | Conflicting identifier evidence |
| ambiguous_name | Multiple possible identifier-backed candidates |
| unresolved_person | Person without sufficient identity evidence |
| unresolved | Insufficient usable identity information |

The selected resolution method is retained for traceability.

### 13.5 Organisation Name Normalization

Organisation matching considers selected transformations involving:

- Persian Unicode normalization.
- Whitespace standardization.
- Selected punctuation removal.
- Leading corporate-name prefixes.
- Selected trailing legal-form descriptions.

Name-based matching remains a potential source of incorrect identity associations.

### 13.6 Conservative Personal Resolution

Individuals without reliable identifier evidence are not automatically merged solely because their names match.

This reduces inappropriate identity consolidation but may preserve multiple observations of the same real-world person.

### 13.7 Alias Preservation

```mermaid
flowchart TD
    A["Fictional legal name"] --> D["Canonical organisation"]
    B["Fictional abbreviated name"] --> D
    C["Fictional historical name"] --> D
```

Alternative entity names remain available through canonical alias records.

### 13.8 Canonical Identity Construction

Canonical identities are constructed deterministically.

Depending on the resolution path, relevant identity inputs may include:

- Entity category.
- Explicit identifier.
- Normalized organisation name.
- Unique mention reference.
- Conflict or unresolved identity marker.

### 13.9 Canonical Display Names

Canonical display names are selected through deterministic identity-name selection and stable ordering.

Alternative observed names remain accessible as aliases.

### 13.10 Relationship Reconstruction

Raw relationship endpoints are mapped to corresponding canonical identities.

Source information is retained so that historical observations from different documents remain distinguishable.

The implementation does not treat every repeated relationship as a single timeless fact.

### 13.11 Role and Date Normalization

The resolver supports selected organisational role and date normalization rules.

Complete Persian calendar validation and comprehensive temporal relationship modeling are not implemented.

### 13.12 Recorded Resolution Results

| Metric | Recorded Count |
|---|---:|
| Canonical entities | 66 |
| Canonical people | 24 |
| Canonical organisations | 42 |
| Aliases | 73 |
| Canonical relationships | 56 |
| Resolution warnings | 0 |

A warning count of zero does not establish that every resolved identity is semantically correct.

Implementation: [EntityResolver](src/pdi/resolution/entity_resolver.py)

---

## 14. Evidence and Provenance

### 14.1 Evidence-Preserving Architecture

PDI maintains explicit associations between source documents, raw observations, and canonical analytical entities.

```mermaid
flowchart TD
    A["Source document"] --> B["Source text or table evidence"]
    B --> C["Raw entity mention"]
    C --> D["Canonical identity"]
    C --> E["Raw relationship"]
    D --> F["Canonical relationship"]
    E --> G["Evidence mapping"]
    F --> G
```

### 14.2 Evidence Boundaries

| Layer | Nature of Information |
|---|---|
| Source document | Original input |
| Parsed document | Format-specific extracted content |
| Raw mention | Extracted source observation |
| Raw relationship | Evidence-backed association |
| Canonical identity | Entity resolution result |
| Canonical relationship | Structured analytical interpretation |

Canonical resolution does not overwrite persisted raw extraction records.

### 14.3 Document Hashing

SHA-256 hashes support document-content identification and consistency verification.

The raw storage layer checks agreement between parsed document hashes and extraction hashes.

Manifest loading also checks agreement between document identities and persisted payloads.

These checks do not constitute cryptographically authenticated proof of storage integrity.

### 14.4 Provenance Capabilities

| Evidence Feature | Availability |
|---|---|
| Source filename | Available |
| Original extracted text | Available |
| Document SHA-256 hash | Available |
| PDF page | Where available |
| Bounding box | Where available |
| Paragraph position | Where available |
| Table identifier | Where available |
| Row and column position | Where available |
| Source character offsets | Where available |
| Extraction method | Available |
| Resolution method | Where applicable |
| Relationship evidence | Available |

---

## 15. Raw JSON Storage

### 15.1 Storage Architecture

Raw JSON represents the authoritative persisted extraction boundary.

Each processed document is serialized into a separate JSON artifact.

The storage representation uses a versioned schema.

```text
Schema version: 1.0
```

### 15.2 Simplified JSON Example

The following example uses fictional information and illustrates the high-level storage structure.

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

### 15.3 Storage Validation

The raw storage layer validates:

- Filename consistency.
- Document hash consistency.
- Unique entity identifiers.
- Unique relationship identifiers.
- Valid source mention references.
- Valid target mention references.
- Valid date references where applicable.

### 15.4 Atomic File Replacement

Individual JSON artifacts are written through temporary files before replacing their final destinations.

This reduces the risk of partially written individual artifacts.

The complete multi-file corpus export is not a single atomic transaction.

### 15.5 Corpus Manifest

The corpus manifest records fields including:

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

Database reconstruction uses manifest-listed artifacts.

Unrelated stale JSON files are not automatically treated as active corpus records.

### 15.6 Independent Raw Export

The extraction layer can be executed independently of database construction.

```bash
python scripts/export_raw.py corpus/
```

Implementation: [RawJSONStore](src/pdi/storage/json_store.py)

---

## 16. Relational Database Architecture

### 16.1 Database Technology

PDI uses SQLite to construct a local relational intelligence database.

The generated database supports structured storage, relational consistency, canonical identities, evidence associations, and SQL analytics.

### 16.2 Database Schema

| Table | Responsibility | Recorded Rows |
|---|---|---:|
| documents | Document metadata | 20 |
| canonical_entities | Canonical identity records | 66 |
| people | Canonical personal identities | 24 |
| organisations | Canonical organisational identities | 42 |
| aliases | Alternative entity names | 73 |
| raw_mentions | Original extracted entity observations | 359 |
| raw_relationships | Original relationship observations | 114 |
| relationships | Canonical analytical relationships | 56 |
| relationship_evidence | Canonical-to-raw evidence mapping | 56 |
| resolution_warnings | Resolution diagnostics | 0 |

### 16.3 Conceptual Entity Relationship Diagram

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

This diagram describes the principal conceptual relationships.

The implementation in `sqlite_store.py` defines the complete physical database schema.

### 16.4 Raw Mention Storage

Raw mention records preserve relevant information including:

- Mention identifier.
- Entity category.
- Raw source text.
- Interpreted readable text.
- Source document.
- Canonical identity reference.
- Extraction method.
- Resolution method.
- Original source location.
- Additional metadata.

### 16.5 Canonical Relationship Storage

Canonical relationships preserve relevant information including:

- Canonical source identity.
- Canonical target identity.
- Relationship type.
- Organisational role.
- Original date.
- Normalized date.
- Source document.

Supporting raw evidence is linked through the `relationship_evidence` table.

### 16.6 Identifier Representation

Corporate identifiers and personal national codes are persisted as text.

This preserves leading zeros and avoids inappropriate numerical conversion.

### 16.7 Database Indexes

| Index | Indexed Attribute |
|---|---|
| idx_mentions_type | Entity category |
| idx_mentions_source | Source document |
| idx_mentions_canonical | Canonical identity |
| idx_relationship_source | Canonical source |
| idx_relationship_target | Canonical target |
| idx_relationship_type | Relationship type |
| idx_relationship_date | Normalized date |

### 16.8 Referential Integrity

The database schema incorporates:

- Primary keys.
- Foreign keys.
- Unique identifier constraints.
- Composite primary keys.
- Non-null constraints.

Foreign key enforcement is enabled during relational reconstruction.

### 16.9 Atomic Database Reconstruction

```mermaid
flowchart TD
    A["Raw JSON artifacts"] --> B["Load corpus manifest"]
    B --> C["Resolve entities"]
    C --> D["Create temporary database"]
    D --> E["Populate relational tables"]
    E --> F["Integrity validation"]
    F --> G{"Validation successful?"}
    G -->|Yes| H["Replace previous database"]
    G -->|No| I["Preserve previous database"]
```

A fresh temporary SQLite database is constructed during each build.

The previous database is replaced after successful construction and validation.

### 16.10 Recorded Integrity Results

| Validation | Historical Result |
|---|---|
| SQLite integrity check | ok |
| Foreign key violations | 0 |
| Raw mention preservation | Verified by recorded tests |
| Relationship evidence preservation | Verified by recorded tests |
| Identifier uniqueness | Enforced by database constraints |
| Logical reconstruction | Verified by recorded tests |

Implementation: [SQLiteStore](src/pdi/storage/sqlite_store.py)

---

## 17. SQL Analytics

### 17.1 Analytical Objectives

The relational intelligence layer supports analysis of canonical people, organisations, and recorded relationships.

The project includes two predefined analytical SQL queries.

### 17.2 People Connected to Multiple Organisations

This query identifies people connected to more than one distinct organisation through organisational positions or representation relationships.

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

Source: [multi_organisation_people.sql](queries/multi_organisation_people.sql)

### 17.3 People Holding Positions in Multiple Companies

This query applies a more restrictive relationship definition based on `holds_position`.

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
People holding positions in multiple companies: 1
```

Source: [multiple_board_positions.sql](queries/multiple_board_positions.sql)

### 17.4 Analytical Interpretation

| Query | Included Relationship Types |
|---|---|
| Multi-organisation connections | holds_position, represents |
| Multiple company positions | holds_position |

Representation and employment are not equivalent relationship categories.

Historical relationships do not necessarily establish simultaneous or currently active organisational positions.

Results must be interpreted together with source evidence and available dates.

---

## 18. Interactive Intelligence Dashboard

### 18.1 Presentation Architecture

The optional Streamlit dashboard is designed as an independent intelligence exploration layer.

```mermaid
flowchart TD
    A["Streamlit dashboard"] --> B["Read-only SQLite connection"]
    A --> C["Raw JSON evidence"]
    A --> D["Source document previews"]
    A --> E["Execution and test reports"]
    B --> F["Interactive exploration"]
    C --> F
    D --> F
    E --> F
```

### 18.2 Dashboard Modules

| Module | Responsibility |
|---|---|
| Overview | Aggregate processing and extraction statistics |
| Document Explorer | Original document evidence and parsed structures |
| Entity Explorer | Canonical people, organisations, and aliases |
| Relationship Explorer | Relationship networks and supporting evidence |
| SQL Analytics | Predefined relational queries and CSV export |
| Quality and Diagnostics | Processing status, test reports, and limitations |

### 18.3 Overview

The overview presents database-driven information including:

- Document counts.
- Document processing statuses.
- Raw entity counts.
- Canonical identity counts.
- Organisation and person statistics.
- Relationship distributions.

### 18.4 Document Explorer

The document exploration interface supports inspection of available:

- Original extracted text.
- Document metadata.
- PDF previews.
- Parsed tables.
- Raw entity mentions.
- Raw relationships.
- Persisted JSON evidence.

### 18.5 Entity Explorer

The entity exploration interface provides access to canonical identities and associated observations.

The interface supports selected search and filtering capabilities and presents alternative entity names and source evidence.

### 18.6 Relationship Explorer

Relationships are visualized through interactive Plotly network representations.

The interface supports exploration of canonical relationships and associated document evidence.

### 18.7 SQL Analytics

The analytics workspace provides access to predefined relationship queries.

Selected tabular results can be exported as CSV.

### 18.8 Quality and Diagnostics

The quality workspace provides access to available execution reports, processing diagnostics, integrity information, and historical test summaries.

### 18.9 Local Dashboard Configuration

| Configuration | Value |
|---|---|
| Framework | Streamlit |
| Visualization | Plotly |
| Server address | 127.0.0.1 |
| Default port | 8501 |
| Theme | Dark |
| Database connection | Read-only |
| Streamlit usage statistics | Disabled |

### 18.10 Dashboard Validation Status

The dashboard implementation is included in the repository.

The first GitHub Actions execution identified a Python indentation error in `app.py` during source compilation.

The current execution status should therefore be checked through GitHub Actions before treating the dashboard as successfully validated in a new revision.

Implementation:

- [Dashboard Application](app.py)
- [Streamlit Configuration](.streamlit/config.toml)

---

## 19. Reference Corpus and Results

### 19.1 Corpus Composition

The reference collection contains heterogeneous Persian documents.

| Format | Documents |
|---|---:|
| PDF | 10 |
| TXT | 8 |
| DOCX | 1 |
| HTML with XLS extension | 1 |
| **Total** | **20** |

### 19.2 Processing Coverage

| Processing Status | Documents | Percentage |
|---|---:|---:|
| Success | 19 | 95% |
| Partial | 1 | 5% |
| Failed | 0 | 0% |
| Total | 20 | 100% |

The partially processed document requires OCR to recover additional information.

The document remains represented in the processing manifest and database rather than being silently discarded.

### 19.3 Successful Processing Rate

```text
Successful processing rate =
    Successfully processed documents / Total input documents

Successful processing rate = 19 / 20 = 95%
```

This metric represents processing completion.

It is not information extraction accuracy.

### 19.4 Recorded Execution Performance

| Measurement | Recorded Value |
|---|---|
| Corpus size | 20 documents |
| Pipeline execution time | 2.047 seconds |
| Execution model | Local |
| External LLM calls | Not required |
| GPU acceleration | Not required |
| Remote database server | Not required |

The recorded execution time includes document processing, raw persistence, entity resolution, database construction, and predefined SQL queries.

The optional dashboard is evaluated separately.

These measurements do not establish production-scale throughput.

### 19.5 Selected Fact Recovery

The historical qualitative evaluation documented selected recognition examples involving expected person and representative observations.

| Measurement | Recorded Count |
|---|---:|
| Selected expected observations | 27 |
| Selected recovered observations | 23 |

The selected examples were not an exhaustive or randomly sampled evaluation dataset.

Their ratio must not be presented as corpus-wide recall.

### 19.6 Documented Extraction Errors

The engineering validation report identifies three specific historical extraction errors.

| Error ID | Error Category | Historical Status |
|---|---|---|
| EXT-001 | Numerical category misclassification | Unresolved |
| EXT-002 | Identifier category misclassification | Unresolved |
| EXT-003 | Incorrect organisation boundary | Unresolved |

These examples do not represent the total number of extraction errors.

### 19.7 Information Extraction Evaluation

Future independent extraction evaluation should use annotated reference observations.

```text
Precision = TP / (TP + FP)

Recall = TP / (TP + FN)

F1 = 2 * Precision * Recall / (Precision + Recall)
```

Where:

- TP represents correctly extracted observations.
- FP represents incorrect extracted observations.
- FN represents missed reference observations.

The following metrics have not been established for the complete corpus:

- Entity extraction precision.
- Entity extraction recall.
- Entity extraction F1-score.
- Relationship extraction F1-score.
- Canonical identity resolution accuracy.

Detailed document-level and aggregate evaluation is available in [CHECK.md](CHECK.md).

---

## 20. Software Architecture and Engineering

### 20.1 Component Responsibilities

| Component | Architectural Responsibility |
|---|---|
| FileFormatDetector | Content-based format identification |
| ParserRegistry | Parser dispatch |
| PersianNormalizer | Evidence-preserving normalization |
| PDFTextInterpreter | Heuristic PDF reading-order interpretation |
| ScalarExtractor | Structured expression extraction |
| ContextualExtractor | Structural and contextual interpretation |
| NamedEntityExtractor | Person and organisation recognition |
| RefinedExtractor | Extraction refinement |
| RelationshipExtractor | Relationship construction |
| RawJSONStore | Raw evidence persistence |
| EntityResolver | Canonical identity construction |
| SQLiteStore | Relational reconstruction |
| run.py | Pipeline orchestration |
| app.py | Interactive presentation |

### 20.2 Separation of Concerns

Parsing, preprocessing, extraction, resolution, storage, analytics, and presentation are implemented as distinct responsibilities.

This organization supports independent investigation and modification of individual components.

### 20.3 Extensibility

The parser registry supports registration of additional parser implementations.

The layered extraction architecture supports extension of recognition rules without replacement of the entire document-processing system.

### 20.4 Error Handling

The implementation retains explicit processing statuses, warnings, errors, and diagnostics.

Unsupported document formats and incomplete processing outcomes are represented rather than silently omitted.

### 20.5 Deterministic Processing

Deterministic behavior is supported through:

- Stable document discovery.
- Rule-based extraction.
- Structured source mappings.
- Deterministic mention identifiers.
- Deterministic canonical identity construction.
- Stable alias ordering.
- Manifest-driven reconstruction.

### 20.6 Storage Reliability

Storage reliability mechanisms include:

- Individual temporary JSON files.
- Atomic individual-file replacement.
- Manifest validation.
- Temporary SQLite database construction.
- Referential integrity verification.
- Replacement after successful database validation.

### 20.7 Engineering Trade-Offs

| Decision | Benefit | Limitation |
|---|---|---|
| Rule-based extraction | Explainability and local execution | Domain-specific coverage |
| Identifier-first resolution | Stronger identity evidence | Depends on correct identifier association |
| Conservative person matching | Reduces inappropriate merging | May retain duplicate real-world identities |
| Organisation name normalization | Handles selected naming variations | May introduce ambiguous matches |
| Raw evidence storage | Supports provenance and inspection | Additional storage requirements |
| SQLite reconstruction | Simplifies local reproducibility | Limited distributed write architecture |
| Local dashboard | Accessible interactive exploration | No dedicated multi-user authentication |

### 20.8 Engineering Quality Gates

| Quality Gate | Validation Mechanism |
|---|---|
| Python syntax | compileall |
| Dependency consistency | pip check |
| Persian normalization | pytest |
| Parsing behavior | pytest |
| Extraction behavior | pytest |
| Raw storage consistency | pytest |
| Database integrity | SQLite checks |
| Relationship evidence | Integration tests |
| Automated repository validation | GitHub Actions |

The complete architectural rationale is available in [DECISIONS.md](DECISIONS.md).

---

## 21. Repository Structure

```text
persian-document-intelligence/
|
|-- .github/
|   `-- workflows/
|       `-- ci.yml
|
|-- .streamlit/
|   `-- config.toml
|
|-- src/
|   `-- pdi/
|       |-- __init__.py
|       |-- models.py
|       |
|       |-- parsers/
|       |   |-- __init__.py
|       |   |-- base.py
|       |   |-- detector.py
|       |   |-- registry.py
|       |   |-- txt_parser.py
|       |   |-- pdf_parser.py
|       |   |-- docx_parser.py
|       |   `-- html_parser.py
|       |
|       |-- preprocessing/
|       |   |-- __init__.py
|       |   |-- persian.py
|       |   `-- pdf_text.py
|       |
|       |-- extraction/
|       |   |-- __init__.py
|       |   |-- models.py
|       |   |-- patterns.py
|       |   |-- scalar_extractor.py
|       |   |-- contextual_extractor.py
|       |   |-- named_entity_extractor.py
|       |   |-- refined_extractor.py
|       |   `-- relationship_extractor.py
|       |
|       |-- resolution/
|       |   |-- __init__.py
|       |   `-- entity_resolver.py
|       |
|       |-- storage/
|       |   |-- __init__.py
|       |   |-- json_store.py
|       |   `-- sqlite_store.py
|       |
|       `-- pipeline/
|           `-- __init__.py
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
|
|-- app.py
|-- run.py
|-- requirements.txt
|-- .gitignore
|-- UNDERSTANDING.md
|-- DECISIONS.md
|-- CHECK.md
`-- README.md
```

The tree highlights the main implementation and engineering documentation.

Individual source documents, generated artifacts, and historical working documents are not enumerated.

The `pipeline/` package is currently a placeholder.

End-to-end pipeline orchestration is implemented in `run.py`.

---

## 22. Installation

### 22.1 Prerequisites

- Python 3.10.
- Git.
- pip.
- Access to authorized source documents.

The recorded local development environment used Python 3.10.11 on Windows.

The core pipeline does not require a GPU or external AI API credentials.

### 22.2 Clone the Repository

```bash
git clone https://github.com/mahmmooudian/persian-document-intelligence.git
```

```bash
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

### 22.5 Validate Dependencies

```bash
python -m pip check
```

The dependency file contains recorded package versions.

Exact behavior across every operating system and future dependency environment is not guaranteed.

### 22.6 Prepare Input Documents

Place documents that you are authorized to process inside an appropriate local input directory.

Illustrative structure:

```text
corpus/
    example_01.txt
    example_02.pdf
    example_03.docx
    example_04.html
```

Avoid adding unauthorized or confidential source documents to publicly distributed repository copies.

---

## 23. Usage and Programmatic API

### 23.1 Execute the Complete Pipeline

From the repository root:

```bash
python run.py corpus/
```

The command executes:

1. Document discovery.
2. Format detection.
3. Document parsing.
4. Persian preprocessing.
5. Entity extraction.
6. Relationship extraction.
7. Raw JSON persistence.
8. Entity resolution.
9. SQLite database construction.
10. SQL analytics.
11. Execution report generation.

### 23.2 Use a Custom Output Directory

```bash
python run.py corpus/ --output local_outputs/
```

The dashboard uses the default output directory unless its application paths are modified.

### 23.3 Inspect Command-Line Options

```bash
python run.py --help
```

### 23.4 Execute Raw Extraction Independently

```bash
python scripts/export_raw.py corpus/
```

With a custom raw output directory:

```bash
python scripts/export_raw.py corpus/ --output local_outputs/raw/
```

### 23.5 Generate Extraction Diagnostics

```bash
python scripts/audit_extractions.py
```

Additional diagnostic scripts are available under `scripts/`.

These scripts may require the corresponding default corpus or generated output artifacts.

### 23.6 Launch the Dashboard

Generate the structured database:

```bash
python run.py corpus/
```

Validate the dashboard source:

```bash
python -m compileall -q app.py
```

After source validation succeeds, launch the application:

```bash
python -m streamlit run app.py
```

Open the local dashboard:

[http://127.0.0.1:8501](http://127.0.0.1:8501)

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

Use an existing authorized document in place of the illustrative filename.

### 23.9 Persian Text Normalization

```python
from src.pdi.preprocessing.persian import PersianNormalizer


source = "شركت نمونه ۱۴۰۳"

result = PersianNormalizer.normalize(source)

print(result.text)
```

Expected normalized output:

```text
شرکت نمونه 1403
```

The normalization result also contains the original text and source mappings.

### 23.10 Entity and Relationship Extraction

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

The relational database can be reconstructed independently from valid raw artifacts and their manifest.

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

### 23.12 Read-Only Database Access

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

Illustrative generated structure:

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
    |-- final_tests.xml
    `-- audit/
```

The main pipeline generates raw artifacts, the corpus manifest, the database, and the pipeline report.

JUnit test reports and extraction audit outputs require their respective separate executions.

---

## 24. Testing and Quality Assurance

### 24.1 Testing Strategy

PDI includes automated tests across multiple architectural layers.

The test suite covers selected component behavior, integrated processing, evidence preservation, and relational consistency.

### 24.2 Historical Test Results

| Test Category | Recorded Passing Cases |
|---|---:|
| Document parsing | 36 |
| Persian normalization | 28 |
| Information extraction | 20 |
| Raw JSON storage | 12 |
| Database integration | 24 |
| **Total** | **120** |

The recorded JUnit report contains:

| Result | Count |
|---|---:|
| Tests | 120 |
| Failures | 0 |
| Errors | 0 |
| Skipped | 0 |

These are historical recorded results.

They do not independently verify every subsequent code revision.

### 24.3 Document Parsing Tests

Coverage includes selected verification of:

- File format detection.
- Source hashing.
- UTF-8 handling.
- PDF page processing.
- PDF source references.
- DOCX structures.
- HTML table interpretation.
- Unsupported or invalid document handling.

### 24.4 Persian Normalization Tests

Coverage includes:

- Persian character variants.
- Arabic character variants.
- Digit normalization.
- Unicode compatibility forms.
- Separator normalization.
- Whitespace normalization.
- Original source recovery.
- Source-offset consistency.
- Normalization idempotency.

### 24.5 Information Extraction Tests

Coverage includes selected verification of:

- Scalar extraction.
- Date recognition.
- Financial expression recognition.
- Identifier recognition.
- Original source offsets.
- Contextual table extraction.
- Deterministic extraction.
- Entity identifier consistency.

### 24.6 Raw Storage Tests

Coverage includes:

- JSON persistence.
- JSON loading.
- Original source preservation.
- Entity reference consistency.
- Relationship reference consistency.
- Corpus manifests.
- Partial document preservation.
- Repeated export behavior.

### 24.7 Database Integration Tests

Coverage includes:

- Database reconstruction.
- SQLite integrity.
- Foreign key integrity.
- Document counts.
- Identifier uniqueness.
- Raw mention preservation.
- Relationship evidence preservation.
- Alias resolution.
- Cross-document identity resolution.
- SQL query behavior.
- Leading-zero preservation.

### 24.8 Execute the Complete Test Suite

```bash
python -m pytest tests/ -q
```

Some tests require the original authorized reference corpus.

A source-only copy without the reference documents cannot reproduce all corpus-dependent integration tests.

### 24.9 Execute Normalization Tests

```bash
python -m pytest tests/test_normalization.py -v
```

### 24.10 Execute Database Integration Tests

```bash
python -m pytest tests/test_database.py -v
```

### 24.11 Generate a JUnit XML Report

Create the report directory if it does not already exist.

```bash
python -c "from pathlib import Path; Path('outputs/reports').mkdir(parents=True, exist_ok=True)"
```

Generate the report:

```bash
python -m pytest tests/ -q --junitxml=outputs/reports/final_tests.xml
```

### 24.12 Validate Python Source Syntax

```bash
python -m compileall -q src scripts tests app.py run.py
```

### 24.13 Continuous Integration

The repository includes a GitHub Actions workflow named `Engineering CI`.

The workflow is triggered by:

- Push events targeting the `main` branch.
- Pull requests targeting the `main` branch.
- Manual workflow execution.

The workflow uses the following configuration:

| Configuration | Implementation |
|---|---|
| Runner | ubuntu-latest |
| Python | 3.10 |
| Workflow permissions | contents: read |
| Timeout | 20 minutes |
| Dependency caching | pip |
| Concurrency control | Enabled |
| Superseded run cancellation | Enabled |
| UTF-8 environment | Enabled |
| Checkout credential persistence | Disabled |

### 24.14 Automated CI Validation Scope

```mermaid
flowchart TD
    A["Push or pull request"] --> B["Checkout source"]
    B --> C["Python environment"]
    C --> D["Dependency installation"]
    D --> E["Dependency validation"]
    E --> F["Python syntax validation"]
    F --> G["Normalization tests"]
    G --> H["Scalar extraction tests"]
    H --> I["Parser regression tests"]
```

The automated workflow includes:

| CI Stage | Responsibility |
|---|---|
| Source checkout | Retrieve required repository files |
| Python setup | Configure the Python environment |
| Dependency installation | Install declared dependencies |
| Dependency consistency | Detect incompatible dependency installations |
| Syntax validation | Compile Python source files |
| Normalization testing | Validate Persian preprocessing |
| Scalar extraction testing | Validate selected extraction behavior |
| Parser regression testing | Validate selected document-processing behavior |

The workflow intentionally selects tests that do not require loading the original document corpus.

Sparse checkout limits the files populated into the workflow working tree. It is not an independent security boundary.

The full corpus-dependent integration suite remains available for authorized local execution.

### 24.15 Current CI Status

GitHub Actions provides the authoritative execution status for the current workflow revision.

The first observed CI execution successfully completed dependency installation and dependency consistency validation but detected an indentation error in `app.py` during Python source compilation.

Subsequent test stages were skipped during that execution.

A successful CI result must be established through a subsequent successful workflow run after correction.

[![Engineering CI](https://github.com/mahmmooudian/persian-document-intelligence/actions/workflows/ci.yml/badge.svg)](https://github.com/mahmmooudian/persian-document-intelligence/actions/workflows/ci.yml)

- Workflow: [.github/workflows/ci.yml](.github/workflows/ci.yml)
- Execution history: [GitHub Actions](https://github.com/mahmmooudian/persian-document-intelligence/actions)

### 24.16 Evaluation Boundaries

Automated software tests verify selected implementation behavior.

A successful test suite does not establish complete extraction correctness.

Independent annotated evaluation remains necessary to establish information extraction and entity resolution accuracy.

Detailed validation methodology and historical results are documented in [CHECK.md](CHECK.md).

---

## 25. Reproducibility

### 25.1 Reproducibility Design

The core processing pipeline uses deterministic extraction and resolution mechanisms.

The project aims to reproduce equivalent logical results under consistent inputs and compatible execution environments.

### 25.2 Reproducibility Components

| Component | Mechanism |
|---|---|
| Document identity | SHA-256 hashing |
| Processing order | Deterministic document sorting |
| Extraction behavior | Explicit domain rules |
| Source mapping | Original span references |
| Mention identity | Deterministic identifier construction |
| Canonical identity | Deterministic resolution |
| Raw persistence | Versioned JSON |
| Structured reconstruction | Manifest-driven SQLite build |
| Relational validation | Integrity and foreign key checks |
| Dependency information | Pinned requirements |
| Automated validation | pytest and GitHub Actions |

### 25.3 Logical Reconstruction

The structured database can be regenerated from valid persisted raw JSON records without reparsing every source document.

Repeated reconstruction creates a fresh database rather than appending duplicate observations to an existing database.

Logical equivalence does not necessarily imply byte-for-byte identical database files or execution reports.

### 25.4 Reproducibility Boundaries

Exact reproduction of historical reference-corpus measurements requires the corresponding authorized source documents or valid raw artifacts.

Different dependency versions, parser implementations, document collections, and execution environments may produce different results.

### 25.5 Local Execution

The core pipeline does not require:

- GPU acceleration.
- Hosted model inference.
- Commercial AI APIs.
- External LLM services.
- Remote database servers.

Network connectivity may be required during initial dependency installation.

---

## 26. Known Limitations

The project is an engineering prototype with explicitly documented limitations.

### 26.1 Optical Character Recognition

OCR is not implemented.

Image-only documents may require an independent OCR processing stage.

### 26.2 Persian PDF Reading Order

Reading-order recovery is heuristic.

Complex layouts and mixed-direction text may produce incorrect interpretations.

### 26.3 Financial Extraction

Financial statement interpretation and monetary unit normalization remain incomplete.

### 26.4 Shareholding Relationships

Shareholding and ownership relationships are not comprehensively represented.

### 26.5 Identifier Validation

Structural identifier checks are implemented.

Comprehensive national identifier checksum validation is not implemented.

### 26.6 Persian Calendar Validation

Selected date patterns are supported.

Complete Persian calendar and leap-year validation are not implemented.

### 26.7 Entity Boundary Recognition

Rule-based recognition may incorrectly identify organisation names, personal names, or financial expression boundaries.

### 26.8 Entity Resolution Ambiguity

Name-based organisation matching can produce incorrect associations.

Conservative personal resolution may retain duplicate real-world identities.

### 26.9 Historical Relationship Modeling

Historical and current organisational roles are not comprehensively distinguished.

An extracted relationship does not independently establish that the relationship remains active.

### 26.10 Native Spreadsheet Parsing

HTML content with an XLS extension is supported.

Native binary XLS and XLSX parsing are not implemented in the current parser registry.

### 26.11 Independent Accuracy Evaluation

A complete independently annotated reference corpus is not available.

Corpus-wide extraction precision, recall, F1-score, and identity resolution accuracy are not established.

### 26.12 Scalability

Production-scale throughput, distributed ingestion, and large-scale concurrent workloads have not been established.

### 26.13 Multi-User Deployment

Dedicated authentication, authorization, and multi-tenant isolation are not implemented.

### 26.14 Continuous Integration Validation

The workflow currently validates a selected corpus-independent test scope.

Complete cross-platform testing and automatic execution of a privacy-safe full integration suite remain development objectives.

The live CI badge and workflow history should be consulted for the status of the current revision.

---

## 27. Privacy and Security

### 27.1 Local-First Processing

PDI processes documents locally without requiring transmission of source content to external AI inference providers.

Local execution does not independently guarantee complete data security.

### 27.2 Sensitive Information

Corporate and administrative documents may contain:

- Personal identifiers.
- Corporate identifiers.
- Financial information.
- Organisational relationships.
- Confidential correspondence.
- Other sensitive information.

Only documents that the operator is authorized to access and process should be used.

### 27.3 Dashboard Access

The dashboard is configured to bind to localhost.

Its SQLite connection uses read-only mode.

These controls are not substitutes for authentication, authorization, or comprehensive application security.

The dashboard should not be exposed publicly without appropriate access controls and additional security review.

### 27.4 Storage Considerations

Raw JSON, SQLite databases, execution reports, and extracted evidence may contain sensitive source information.

The current implementation does not provide comprehensive automatic redaction or application-level encryption at rest.

Deterministic SHA-256-based identifiers must not be treated as anonymization mechanisms.

### 27.5 Public Distribution

Before distributing repository contents, evaluate whether the source documents, generated artifacts, fixtures, and historical commits are authorized for redistribution.

Particular attention should be paid to:

- Original source documents.
- Raw JSON extraction artifacts.
- Generated relational databases.
- Reports containing personal identifiers.
- Corpus-dependent test fixtures.
- Local secrets.
- Sensitive information retained in Git history.

Public demonstrations should use synthetic, appropriately licensed, or explicitly authorized documents.

### 27.6 Continuous Integration Security

The CI workflow uses:

- Read-only repository permissions.
- Disabled checkout credential persistence.
- Execution timeouts.
- Concurrency control.
- Selected corpus-independent tests.

The workflow does not intentionally execute the original corpus-dependent integration tests or upload generated document evidence as CI artifacts.

These measures do not provide complete repository confidentiality or eliminate software supply-chain risks.

### 27.7 Interpretation Responsibility

Extracted observations and canonical identity associations may contain errors.

Analytical outputs should not be treated as independently authoritative legal, financial, or personal intelligence without appropriate source verification.

---

## 28. Future Development

The following items represent planned or possible engineering extensions rather than implemented capabilities.

| Development Direction | Objective |
|---|---|
| Local OCR integration | Support image-only documents |
| Native XLS and XLSX parsers | Expand spreadsheet support |
| Advanced Persian layout analysis | Improve document reading-order interpretation |
| Identifier checksum validation | Strengthen identifier quality checks |
| Financial unit normalization | Improve monetary interpretation |
| Persian calendar validation | Improve date consistency |
| Shareholding extraction | Extend financial relationship coverage |
| Temporal relationship modeling | Distinguish historical and active relationships |
| Human review workflows | Investigate ambiguous identities |
| Annotated evaluation corpus | Establish precision, recall, and F1-score |
| Synthetic regression fixtures | Enable privacy-safe integration testing |
| Batch processing improvements | Evaluate larger document collections |
| Extended CI coverage | Strengthen automated integration validation |
| Cross-platform testing | Evaluate Windows and Linux compatibility |
| Structured API | Support external application integration |
| Evidence redaction | Improve safe evidence export |
| Access control | Support authorized multi-user deployments |
| Dependency security review | Strengthen software supply-chain controls |
| Release management | Establish versioned engineering milestones |

### 28.1 Recommended Engineering Priorities

| Priority | Development Area |
|---|---|
| P1 | Resolve current source validation failures |
| P1 | OCR and identifier classification improvements |
| P1 | Synthetic regression fixtures |
| P1 | Independent extraction quality evaluation |
| P1 | Sensitive data handling |
| P2 | Financial extraction improvements |
| P2 | Expanded relationship semantics |
| P2 | Temporal relationship interpretation |
| P2 | Native spreadsheet support |
| P3 | Performance evaluation and scalability |
| P3 | Structured API and deployment architecture |

Priorities represent engineering recommendations rather than measured risk probabilities.

---

## 29. Technology Stack

### 29.1 Core Technologies

| Technology | Responsibility |
|---|---|
| Python | Core software implementation |
| PyMuPDF | PDF parsing and structural extraction |
| python-docx | DOCX parsing |
| Beautiful Soup | HTML and table processing |
| Regular expressions | Deterministic information extraction |
| Unicode utilities | Persian text normalization |
| Dataclasses | Shared data contracts |
| SHA-256 | Document hashing and deterministic identifiers |
| JSON | Raw evidence persistence |
| SQLite | Relational data storage |
| SQL | Analytical queries |
| Pandas | Tabular exploration |
| Streamlit | Interactive dashboard |
| Plotly | Interactive visualization |
| Pytest | Automated software testing |
| Git | Version control |
| GitHub Actions | Continuous integration |

### 29.2 Recorded Dependency Versions

| Dependency | Recorded Version |
|---|---|
| PyMuPDF | 1.28.2 |
| python-docx | 1.2.0 |
| openpyxl | 3.1.5 |
| beautifulsoup4 | 4.15.0 |
| pytest | 9.2.0 |
| streamlit | 1.65.0 |
| plotly | 7.2.0 |
| pandas | 2.3.3 |

The authoritative dependency declarations are maintained in [requirements.txt](requirements.txt).

The dependency record includes `openpyxl`, but native XLSX parsing is not currently exposed through the parser registry.

---

## 30. Development Transparency

Persian Document Intelligence has been developed through an iterative engineering workflow involving:

1. Problem formulation.
2. Data understanding.
3. Requirements analysis.
4. Architecture design.
5. Parser implementation.
6. Persian preprocessing.
7. Information extraction development.
8. Contextual extraction refinement.
9. Relationship construction.
10. Entity resolution.
11. Evidence storage.
12. Relational database construction.
13. SQL analytics.
14. Interactive interface development.
15. Automated testing.
16. Engineering validation.
17. Continuous integration.
18. Technical documentation.

AI-assisted development tools, including ChatGPT, have been used to support architecture discussions, implementation drafts, debugging, test development, and technical documentation.

The runtime extraction and resolution pipeline does not depend on ChatGPT or another external generative AI service.

Historical measurements are reported together with their evaluation boundaries.

Unimplemented functionality is identified explicitly.

### 30.1 Engineering Documentation

- [Data Understanding and Engineering Requirements](UNDERSTANDING.md)
- [Architecture Decision Records](DECISIONS.md)
- [Engineering Validation and Quality Report](CHECK.md)
- [Continuous Integration Workflow](.github/workflows/ci.yml)

### 30.2 Repository Activity

- [Commit history](https://github.com/mahmmooudian/persian-document-intelligence/commits/main/)
- [Pull requests](https://github.com/mahmmooudian/persian-document-intelligence/pulls)
- [GitHub Actions](https://github.com/mahmmooudian/persian-document-intelligence/actions)
- [Releases](https://github.com/mahmmooudian/persian-document-intelligence/releases)

---

## 31. Author

### Amir Mohammad Mahmoudian

**AI Engineer | Machine Learning Developer | Data Engineering**

Research and engineering interests:

- Artificial Intelligence.
- Natural Language Processing.
- Document Intelligence.
- Information Extraction.
- Entity Resolution.
- Data Engineering.
- Relational Data Modeling.
- Machine Learning.
- Explainable AI.
- Software Architecture.
- Reliable AI Systems.

### Professional Links

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/mahmmooudian)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/amirmohmmadmahmoudian/)

[![Portfolio](https://img.shields.io/badge/Portfolio-2563EB?style=for-the-badge)](https://mahmmooudian.github.io/)

### Related Engineering Projects

| Project | Research and Engineering Focus |
|---|---|
| [Adaptive Document Intelligence RAG](https://github.com/mahmmooudian/adaptive-document-intelligence-rag) | Retrieval-Augmented Generation and grounded document intelligence |
| [Controlled Order Agent](https://github.com/mahmmooudian/controlled-order-agent) | Governed AI agents and controlled tool execution |
| [Water Network AI Analyzer](https://github.com/mahmmooudian/water-network-ai-analyzer) | Hydraulic modeling, machine learning, and optimization |
| [Med-AGCNet V2](https://github.com/mahmmooudian/Med-AGCNet-V2) | Medical image classification and deep learning research |

---

## 32. License and Data Rights

No explicit source-code license is currently provided in this repository.

Third-party software libraries remain subject to their respective licenses.

Source documents, extracted evidence, generated datasets, and other external materials remain subject to their applicable rights and usage conditions.

Public availability of repository contents does not automatically grant permission to redistribute third-party documents or confidential information.

---

**Persian Document Intelligence (PDI)**

*Evidence Preservation · Deterministic NLP · Entity Resolution · Relational Analytics · Reproducible Data Engineering*
