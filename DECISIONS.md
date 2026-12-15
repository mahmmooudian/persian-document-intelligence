# Architecture Decision Records (ADR)

## Persian Document Intelligence (PDI)

**Software Architecture · Data Engineering · Natural Language Processing · Information Extraction · Entity Resolution**

---

## 1. Document Purpose

This document records the architectural and engineering decisions underlying Persian Document Intelligence.

The objective is to establish a transparent record of:

- Technical requirements
- Architectural choices
- Implementation rationale
- Alternative approaches
- Engineering trade-offs
- Recorded experimental findings
- Verification methods
- Known limitations

Architecture Decision Records provide context for understanding why the system is designed in its current form.

They also establish a foundation for future architectural changes and technical review.

Historical observations are distinguished from independently reproducible implementation properties.

Alternatives documented retrospectively represent relevant engineering options and should not be interpreted as experimentally evaluated alternatives unless supporting evidence is explicitly provided.

---

## 2. Architecture Decision Index

| ADR | Decision | Status |
|---|---|---|
| ADR-001 | Local Python Development Environment | Accepted |
| ADR-002 | Modular System Architecture | Accepted |
| ADR-003 | Content-Based File Format Detection | Accepted |
| ADR-004 | Evidence-Preserving TXT Parsing | Accepted |
| ADR-005 | PDF Parsing with PyMuPDF | Accepted |
| ADR-006 | DOCX and Office Open XML Processing | Accepted |
| ADR-007 | HTML-Based Financial Document Parsing | Accepted |
| ADR-008 | Automatic Parser Selection | Accepted |
| ADR-009 | Automated Component Testing | Accepted |
| ADR-010 | Reserved Historical Decision Identifier | Not Recorded |
| ADR-011 | Persian Normalization with Source Preservation | Accepted |
| ADR-012 | Deterministic Rule-Based Information Extraction | Accepted |
| ADR-013 | Context-Aware PDF and Table Extraction | Accepted |
| ADR-014 | Context-Based Named Entity Recognition | Accepted |
| ADR-015 | Evidence-Backed Relationship Extraction | Accepted |
| ADR-016 | Raw JSON as the Authoritative Extraction Layer | Accepted |
| ADR-017 | Identifier-First Entity Resolution | Accepted |
| ADR-018 | SQLite Relational Storage | Accepted |
| ADR-019 | Single-Command Pipeline and SQL Analytics | Accepted |
| ADR-020 | Integration Testing and Logical Idempotency | Accepted |
| ADR-021 | Independent Interactive Analytics Dashboard | Accepted |
| ADR-022 | Local Execution and Data Privacy Boundaries | Accepted |

The historical decision numbering is preserved.

ADR-010 is intentionally reserved because no corresponding decision was recorded in the original engineering log.

---

## 3. ADR Status Definitions

| Status | Meaning |
|---|---|
| Proposed | Under technical consideration |
| Accepted | Implemented or adopted architectural decision |
| Superseded | Replaced by a subsequent decision |
| Deprecated | Retained historically but no longer recommended |
| Not Recorded | Historical identifier without a recoverable decision |

An accepted architecture decision does not imply that every implementation limitation has been resolved.

---

## ADR-001 — Local Python Development Environment

**Status:** Accepted

**Category:** Development Environment and Runtime Architecture

### Context

The system requires a controlled environment for document parsing, Persian text processing, relational data engineering and automated testing.

The development environment must support local execution without requiring GPU acceleration or external AI inference services.

### Decision

Use Python 3.10.11 as the recorded development environment, with an isolated Python virtual environment.

Maintain the dependency configuration in `requirements.txt`.

### Alternatives Considered Retrospectively

| Alternative | Consideration |
|---|---|
| Global Python installation | Potential dependency conflicts |
| Python virtual environment | Lightweight dependency isolation |
| Containerized runtime | Additional setup and image management |
| Cloud execution | External infrastructure and data transmission |

### Rationale

A local virtual environment provides sufficient dependency isolation for the current prototype while keeping development and execution straightforward.

The system does not require dedicated model-training infrastructure.

### Implementation

```bash
python -m venv .venv
python -m pip install -r requirements.txt
python -m pip check
```

The `.gitignore` configuration excludes virtual environments, selected temporary development files, caches and local secret files.

### Historical Development Issue

The Windows PowerShell execution policy initially prevented virtual environment activation.

The recorded development process resolved this issue using a process-scoped configuration change rather than a persistent system-wide adjustment.

### Verification

The original development log records:

- Successful virtual environment activation.
- Successful dependency installation.
- No broken requirements reported by `pip check`.

### Consequences

Positive:

- Local reproducibility.
- Lightweight dependency isolation.
- No required GPU.
- No required external inference service.

Negative:

- Exact dependency availability may vary across platforms.
- Virtual environments do not provide operating-system-level isolation.

### Implementation References

- [Dependency Configuration](requirements.txt)
- [Git Ignore Configuration](.gitignore)

---

## ADR-002 — Modular System Architecture

**Status:** Accepted

**Category:** Software Architecture

### Context

The corpus contains documents with heterogeneous formats, layouts and language representations.

A monolithic implementation would tightly couple document parsing, language processing, entity extraction, identity resolution and database construction.

### Decision

Separate the system into independent functional components.

```mermaid
flowchart TD
    A["Document parsing"] --> B["Text preprocessing"]
    B --> C["Information extraction"]
    C --> D["Relationship extraction"]
    D --> E["Raw evidence storage"]
    E --> F["Entity resolution"]
    F --> G["Relational storage"]
    G --> H["Analytics"]
```

### Architectural Components

| Component | Responsibility |
|---|---|
| Parsers | Format-specific document interpretation |
| Preprocessing | Persian normalization |
| Extraction | Entity and relationship recognition |
| Resolution | Canonical identity construction |
| Storage | Raw JSON and SQLite persistence |
| Pipeline orchestration | End-to-end execution |
| Presentation | Interactive exploration |
| Tests | Implementation verification |

### Alternatives Considered Retrospectively

- Single-script document processing.
- Direct parsing into database tables.
- Modular architecture with shared data contracts.

### Rationale

Independent modules support:

- Separation of concerns.
- Independent component testing.
- Maintainability.
- Controlled architectural extension.
- Reduced coupling between document formats and analytics.

### Shared Data Contracts

The architecture introduces reusable document and extraction representations using Python dataclasses.

Shared models represent:

- Extracted text.
- Document tables.
- Source locations.
- File metadata.
- Processing warnings.
- Processing errors.
- Entity mentions.
- Extracted relationships.

Document hashing uses SHA-256 to support deterministic document identification and consistency checks.

### Verification

The historical development log records successful model instantiation, dictionary serialization and file hashing.

These components are also covered by automated tests.

### Consequences

The modular architecture introduces additional interfaces and data transformations.

This increases structural complexity but enables independent debugging and controlled component replacement.

### Implementation References

- [Document Models](src/pdi/models.py)
- [Extraction Models](src/pdi/extraction/models.py)
- [Source Package](src/pdi/)
- [Pipeline Entry Point](run.py)

---

## ADR-003 — Content-Based File Format Detection

**Status:** Accepted

**Category:** Data Ingestion

### Context

Source file extensions do not necessarily reflect the actual document format.

A file named with an XLS extension may contain HTML content rather than a valid Excel workbook.

An extension-only routing mechanism can therefore select an incompatible parser.

### Decision

Determine document formats using:

- Binary signatures.
- Archive structures.
- Internal document paths.
- Recognizable textual content.
- File extension information where needed.

Select a parser according to the detected representation.

### Detection Strategy

| Detection Evidence | Result |
|---|---|
| PDF signature | PDF |
| ZIP archive containing Word document XML | DOCX |
| ZIP archive containing workbook XML | XLSX container |
| OLE compound-file signature | Legacy Office container |
| HTML document patterns | HTML |
| Valid UTF-8 text | TXT |
| Empty or unsupported content | Explicit unsupported classification |

### Historical Finding

One reference document with an XLS extension was identified as HTML.

The reference corpus composition was:

| Format | Documents |
|---|---:|
| PDF | 10 |
| TXT | 8 |
| DOCX | 1 |
| HTML with XLS extension | 1 |
| Total | 20 |

### Alternatives Considered Retrospectively

| Alternative | Limitation |
|---|---|
| Extension-only detection | Incorrect routing of mislabeled files |
| Manual parser selection | Higher operational complexity |
| Content-based detection | Additional inspection logic |

### Verification

The recorded development investigation successfully classified all 20 reference documents.

### Limitations

Detecting a file format does not guarantee that the corresponding format is supported by the parser registry.

Native XLS and XLSX parsers are not currently registered.

Legacy compound-file detection does not comprehensively validate internal Excel workbook structures.

### Implementation References

- [Format Detector](src/pdi/parsers/detector.py)
- [Parser Registry](src/pdi/parsers/registry.py)

---

## ADR-004 — Evidence-Preserving TXT Parsing

**Status:** Accepted

**Category:** Document Processing and Provenance

### Context

Persian TXT documents contain important information whose exact source representation must remain available for inspection.

Premature normalization may alter text and invalidate source offsets.

### Decision

Read original text from source bytes using UTF-8 decoding.

Preserve source characters, whitespace, line endings and source character positions.

Apply linguistic normalization after parsing.

### Rationale

Original evidence is required for:

- Validation of extracted information.
- Source traceability.
- Recovery of original text spans.
- Investigation of extraction errors.
- Reproducible interpretation.

### Alternatives Considered Retrospectively

- Normalize during file loading.
- Preserve only extracted entities.
- Preserve original text and apply normalization separately.

### Processing Flow

```mermaid
flowchart TD
    A["Original source bytes"] --> B["UTF-8 decoding"]
    B --> C["Original text representation"]
    C --> D["Source blocks and offsets"]
    D --> E["Downstream normalization"]
```

### Verification

The original development log records:

- Successful parsing of all eight TXT documents.
- Comparison of parsed text with original decoded source content.
- Verification of recorded source substring spans.
- Failed processing status for invalid UTF-8 input.

### Limitations

- UTF-8 is the supported text encoding.
- Source offsets represent Unicode character positions rather than raw byte positions.
- Other character encodings require additional handling.

### Implementation Reference

[TXT Parser](src/pdi/parsers/txt_parser.py)

---

## ADR-005 — PDF Parsing with PyMuPDF

**Status:** Accepted

**Category:** PDF Processing

### Context

PDF documents contain text, spatial layout and potentially structured tabular information.

Plain-text-only extraction cannot retain every useful document reference.

### Decision

Use PyMuPDF to extract:

- Page-level text.
- Text blocks.
- Page references.
- Bounding boxes.
- Detectable table structures.
- Document metadata.

Preserve extracted evidence before Persian language normalization.

### Alternatives Considered Retrospectively

| Alternative | Consideration |
|---|---|
| Plain-text-only PDF extraction | Limited structural provenance |
| PyMuPDF | Text extraction and spatial information |
| OCR-first processing | Additional dependencies and inference cost |

### Historical Processing Results

| Processing Status | Documents |
|---|---:|
| Success | 9 |
| Partial | 1 |
| Failed | 0 |
| Total | 10 |

One PDF returned zero extractable characters and no detected tables.

The document was marked as partially processed and identified as potentially requiring OCR.

### Decision on OCR

OCR is deliberately outside the current implemented scope.

The core architecture prioritizes reliable handling of available machine-readable content.

Missing information is explicitly reported rather than reconstructed through unsupported assumptions.

### Consequences

The implementation retains useful PDF text and spatial evidence while avoiding a mandatory OCR dependency.

However, scanned documents and complex layouts remain incompletely handled.

### Limitations

- Persian reading order may be incorrect.
- Detected table structures may differ from their visual representations.
- Extractable content does not guarantee semantic correctness.
- OCR is not implemented.

### Implementation Reference

[PDF Parser](src/pdi/parsers/pdf_parser.py)

---

## ADR-006 — DOCX and Office Open XML Processing

**Status:** Accepted

**Category:** Structured Document Parsing

### Context

Relevant DOCX information can appear outside ordinary document paragraphs.

Corporate documents may contain tables, headers, footers and embedded text boxes.

Paragraph-only extraction resulted in insufficient document coverage.

### Decision

Use `python-docx` together with direct inspection of relevant Office Open XML structures.

### Supported Structures

- Main document paragraphs.
- Tables.
- Headers.
- Footers.
- Embedded text boxes.
- Selected merged-cell representations.

### Alternatives Considered Retrospectively

- Paragraph-only extraction.
- Direct XML processing without a higher-level document library.
- Combined document-library and XML-based processing.

### Historical Observation

The inspected DOCX document contained important date and reference information inside text boxes.

The parser was extended to recover this content.

### Recorded Structural Results

| Metric | Result |
|---|---:|
| Extracted characters | 2,103 |
| Text blocks | 20 |
| Text boxes | 3 |
| Tables | 1 |
| Extracted table cells | 12 |

### Rationale

Combining document-library abstractions with selective XML inspection provides broader coverage than paragraph-only extraction.

### Consequences

The implementation supports additional Word document structures but introduces complexity in handling duplicate XML content and merged cells.

### Limitations

- Assembled text may not reproduce exact visual reading order.
- Uncommon document structures are not comprehensively supported.
- Nested table handling is incomplete.

### Implementation Reference

[DOCX Parser](src/pdi/parsers/docx_parser.py)

---

## ADR-007 — HTML-Based Financial Document Parsing

**Status:** Accepted

**Category:** Semi-Structured Data Ingestion

### Context

A reference financial document used an XLS filename extension while containing HTML tables.

The document required HTML parsing rather than conventional spreadsheet processing.

### Decision

Use Beautiful Soup to extract HTML content and table structure.

Preserve:

- Table references.
- Row references.
- Column references.
- Cell text.
- Row spans.
- Column spans.

### Alternatives Considered Retrospectively

- Native XLS parsing based on filename extension.
- Flattening the entire HTML document into plain text.
- HTML parsing with structural table representation.

### Rationale

Financial information frequently depends on relationships between table cells and their corresponding headers.

Flattening structured tables into plain text can obscure semantic context.

### Recorded Structural Results

| Metric | Result |
|---|---:|
| Extracted characters | 10,933 |
| Detected tables | 13 |
| Extracted table cells | 859 |
| Cells with merged-cell attributes | 70 |

### Verification

Selected table headers and cell values were inspected during the recorded development process.

### Consequences

The parser supports structured extraction from spreadsheet-like HTML content.

However, structural extraction alone does not guarantee correct financial interpretation.

### Limitations

- Associated organisation identity may remain unknown.
- Financial values require contextual interpretation.
- Complex nested structures may produce incomplete results.
- Native binary XLS processing is not implemented.

### Implementation Reference

[HTML Parser](src/pdi/parsers/html_parser.py)

---

## ADR-008 — Automatic Parser Selection

**Status:** Accepted

**Category:** Component Coordination

### Context

Supporting multiple document formats requires a consistent mechanism for selecting and executing format-specific parsers.

Manual parser selection would increase operational complexity and duplicate routing logic.

### Decision

Introduce a centralized `ParserRegistry`.

The registry detects document formats, selects supported parsers and returns a unified document representation.

### Architectural Flow

```mermaid
flowchart TD
    A["Input document"] --> B["Format detection"]
    B --> C{"Registered parser?"}
    C -->|Yes| D["Execute parser"]
    C -->|No| E["Failed document result"]
    D --> F["Unified parsed document"]
    E --> F
```

### Alternatives Considered Retrospectively

- Manual parser selection.
- Format-specific standalone pipelines.
- Centralized parser registration and dispatch.

### Rationale

A registry provides a common parser interface and supports future format extensions.

An individual document failure should not terminate processing of the entire corpus.

### Recorded Corpus Results

| Status | Documents |
|---|---:|
| Success | 19 |
| Partial | 1 |
| Failed | 0 |

### Error Handling Verification

The original development investigation supplied a nonexistent file to the registry.

The failure was captured and represented as a failed document result.

### Consequences

The registry improves component coordination and error isolation.

It requires explicit registration for newly supported formats.

### Implementation References

- [Base Parser](src/pdi/parsers/base.py)
- [Parser Registry](src/pdi/parsers/registry.py)

---

## ADR-009 — Automated Component Testing

**Status:** Accepted

**Category:** Software Quality Engineering

### Context

Changes to document parsers and shared representations may introduce regressions affecting source evidence, document metadata and downstream extraction.

### Decision

Use Pytest for automated component and regression testing.

### Initial Recorded Test Coverage

| Component | Initial Test Cases |
|---|---:|
| Document model | 1 |
| File hashing | 1 |
| Format detection | 6 |
| TXT parsing | 10 |
| PDF parsing | 4 |
| DOCX parsing | 3 |
| HTML parsing | 3 |
| Parser registry | 4 |
| Total | 32 |

This table represents the early parser-development stage.

The subsequent test suite expanded beyond this initial coverage.

### Testing Principles

- Validate source representation.
- Verify deterministic behavior.
- Test expected failure conditions.
- Preserve source-location correctness.
- Investigate format-specific behavior.
- Detect regression in established extraction functionality.

### Alternatives Considered Retrospectively

- Manual terminal inspection only.
- Automated unit testing only.
- Automated component and integration testing.

### Rationale

Automated testing provides repeatable verification of documented implementation behaviors.

Manual inspection remains useful for investigating document-specific extraction errors.

### Consequences

Automated tests improve engineering confidence but require maintenance when extraction rules, document models or reference fixtures change.

Passing tests do not establish complete information extraction accuracy.

### Implementation References

- [Parser Tests](tests/test_parsers.py)
- [Normalization Tests](tests/test_normalization.py)

---

## ADR-010 — Reserved Historical Decision Identifier

**Status:** Not Recorded

The original engineering log does not contain a corresponding record for decision 10.

This identifier is preserved to avoid changing historical decision references or inventing an undocumented decision.

---

## ADR-011 — Persian Normalization with Source Preservation

**Status:** Accepted

**Category:** Natural Language Processing

### Context

Persian documents use multiple Unicode representations for visually or semantically equivalent characters.

Relevant challenges include:

- Arabic and Persian character variants.
- Persian and Arabic digits.
- Unicode presentation forms.
- Zero-width characters.
- Inconsistent whitespace.
- Bidirectional formatting marks.
- Mixed punctuation.

Direct matching against unnormalized text can produce inconsistent extraction results.

### Decision

Implement a deterministic Persian normalization layer using Unicode normalization and explicit character mappings.

Maintain offset associations from normalized characters back to original source spans.

### Illustrative Example

```text
Original text:
شركت نمونه ۱۴۰۳

Normalized text:
شرکت نمونه 1403
```

### Source Mapping

```mermaid
flowchart TD
    A["Original source"] --> B["Normalization layer"]
    B --> C["Normalized matching text"]
    B --> D["Source offset mapping"]
    C --> E["Pattern extraction"]
    E --> F["Original source span"]
    D --> F
```

### Alternatives Considered Retrospectively

| Alternative | Limitation |
|---|---|
| No normalization | Reduced matching consistency |
| Destructive text normalization | Loss of original evidence |
| Source-preserving normalization | Additional offset mapping complexity |

### Rationale

Normalization improves matching consistency while original evidence remains necessary for traceable information extraction.

### Recorded Verification

- Twenty-eight normalization tests passed.
- Original source spans were recovered.
- Persian digits were normalized.
- Arabic character variants were normalized.
- Original source text remained unchanged.

### Consequences

The normalization layer supports consistent downstream matching.

It does not independently reconstruct visually reversed Persian PDF layouts.

### Implementation References

- [Persian Normalizer](src/pdi/preprocessing/persian.py)
- [Normalization Tests](tests/test_normalization.py)

---

## ADR-012 — Deterministic Rule-Based Information Extraction

**Status:** Accepted

**Category:** Information Extraction

### Context

Corporate and financial documents contain structured expressions embedded within heterogeneous text.

Relevant information includes dates, identifiers, roles, monetary values, percentages and share counts.

### Decision

Implement deterministic regular-expression and contextual extraction instead of requiring an external language model.

### Supported Initial Extraction Categories

- Dates.
- Financial amounts.
- Corporate national identifiers.
- Personal national codes.
- Registration numbers.
- Percentages.
- Share counts.
- Organisational roles.

### Alternatives Considered Retrospectively

| Approach | Advantages | Limitations |
|---|---|---|
| Regular expressions | Deterministic and inspectable | Limited linguistic coverage |
| Trained extraction model | Potentially broader generalization | Requires training data and evaluation |
| External LLM | Flexible output interpretation | External dependency and output validation |
| Context-aware deterministic extraction | Source-oriented local processing | Requires domain-specific rules |

### Rationale

The current corpus and execution environment support an explainable, local extraction architecture without introducing model-training requirements or external inference dependencies.

### Recorded Initial Results

| Metric | Result |
|---|---:|
| Raw entity mentions | 188 |
| Initial extraction categories | 8 |
| Financial amount mentions | 4 |

### Observed Failure Pattern

Financial amounts and identifiers were frequently missed when relevant labels and numeric values appeared in separate table cells.

This finding motivated the contextual extraction mechanism defined in ADR-013.

### Consequences

The extraction process remains directly inspectable and reproducible.

Its coverage is limited by explicit patterns and contextual rules.

### Implementation References

- [Extraction Patterns](src/pdi/extraction/patterns.py)
- [Scalar Extractor](src/pdi/extraction/scalar_extractor.py)

---

## ADR-013 — Context-Aware PDF and Table Extraction

**Status:** Accepted

**Category:** Contextual Information Extraction

### Context

Persian PDF content may contain:

- Reversed character order.
- Reversed word order.
- Split tables.
- Numeric values separated from semantic headers.
- Incomplete local sentence context.

Scalar extraction alone cannot reliably interpret all such structures.

### Decision

Introduce dedicated PDF text interpretation and context-aware table extraction components.

### Processing Mechanism

1. Preserve original extracted text.
2. Generate normalized candidate representations.
3. Evaluate recognizable Persian header terminology.
4. Identify candidate reversed reading order.
5. Associate numeric values with available structural context.
6. Produce evidence-backed entity observations.

### Alternatives Considered Retrospectively

- Apply global text reversal to every PDF.
- Rely exclusively on scalar regular expressions.
- Use context-dependent reading-order interpretation.

### Rationale

The interpretation layer should correct selected observed layout problems without destructively modifying source evidence or assuming all Persian PDF text is reversed.

### Recorded Development Results

| Extraction Stage | Raw Mentions |
|---|---:|
| Initial scalar extraction | 188 |
| Context-aware extraction | 279 |

Recorded document-level observations included:

- Recovery of an executive name and associated identifier.
- Recovery of three financial amount observations.
- Extraction of seven person mentions and seven organisation mentions from a board-related table.

Individual names and identifier values are intentionally not reproduced in this document.

### Consequences

Contextual interpretation expands the range of detectable observations.

It introduces additional heuristic assumptions about document structure.

### Limitations

- Increased extraction counts do not establish increased precision or recall.
- Table interpretation remains heuristic.
- Historical and newly appointed representatives are not always distinguishable.

### Implementation References

- [PDF Text Interpreter](src/pdi/preprocessing/pdf_text.py)
- [Contextual Extractor](src/pdi/extraction/contextual_extractor.py)

---

## ADR-014 — Context-Based Named Entity Recognition

**Status:** Accepted

**Category:** Named Entity Extraction

### Context

Scalar extraction alone does not adequately identify people and organisations.

Names frequently appear in legal and administrative expressions that require interpretation of their surrounding context.

### Decision

Implement domain-specific Persian named entity extraction using:

- Personal title patterns.
- Identifier-associated context.
- Corporate header patterns.
- Representation expressions.
- Organisational terminology.
- Auditor references.
- Structured table context.

### Alternatives Considered Retrospectively

- Generic dictionary-based recognition.
- Neural named entity recognition.
- External language model extraction.
- Domain-specific deterministic recognition.

### Rationale

Domain-oriented rules support inspectable extraction behavior and direct recovery of supporting source expressions without requiring a separately trained NER model.

### Recorded Development Results

| Metric | Result |
|---|---:|
| Raw mentions after named entity extraction | 354 |
| Organisation mentions | 73 |
| Person mentions | 27 |

### Observed Errors

The development process identified:

- An aggregate table label incorrectly classified as an organisation.
- An overextended newspaper entity boundary.
- A missed identifier introduced by alternative Persian terminology.
- A missed nominal share-value expression.

### Refinement Decision

Introduce a refinement layer to handle selected observed errors.

The refinement layer includes:

- Aggregate label filtering.
- Additional corporate identifier patterns.
- Nominal amount patterns.
- Revised newspaper boundaries.
- Duplicate mention handling.

### Consequences

The named entity extraction stage expands domain-specific recognition coverage.

Domain rules may not generalize correctly to unseen wording and document formats.

### Limitations

The revised entity-boundary rules require further independent evaluation.

The component is not a trained general-purpose Persian NER model.

### Implementation References

- [Named Entity Extractor](src/pdi/extraction/named_entity_extractor.py)
- [Refined Extractor](src/pdi/extraction/refined_extractor.py)

---

## ADR-015 — Evidence-Backed Relationship Extraction

**Status:** Accepted

**Category:** Relationship Extraction

### Context

Recognizing individual people, organisations and identifiers does not establish meaningful relationships between them.

Analytical applications require explicit connections supported by source context.

### Decision

Extract relationships through:

- Legal and administrative clauses.
- Nearby identifier associations.
- Organisational role patterns.
- Representation expressions.
- Structured table rows.
- Recognizable auditing terminology.

### Implemented Relationship Types

| Relationship | Recorded Raw Count |
|---|---:|
| holds_position | 31 |
| represents | 20 |
| audits | 5 |
| has_national_id | 31 |
| has_national_code | 27 |
| Total | 114 |

### Relationship Data Contract

```text
Relationship
    relationship_id
    source_entity_id
    target_entity_id
    relationship_type
    evidence_text
    source_location
    role
    date_entity_id
    metadata
```

### Alternatives Considered Retrospectively

- Extract only entities without relationships.
- Associate entities based on proximity alone.
- Construct relationships using explicit contextual evidence.

### Rationale

Raw relationships must remain traceable to their supporting text or structured document location.

Simple co-occurrence does not establish a valid organisational relationship.

### Recorded Verification

A person referenced across two separate corporate documents was associated with the same personal identifier and distinct organisational positions.

### Consequences

The relationship layer enables downstream cross-document analytics.

Its reliability depends on the correctness of entity extraction and contextual association.

### Limitations

- Financial relationships remain incomplete.
- Shareholding relationships remain incomplete.
- Historical relationship modeling is partial.
- Ambiguous dates are not assigned automatically.

### Implementation Reference

[Relationship Extractor](src/pdi/extraction/relationship_extractor.py)

---

## ADR-016 — Raw JSON as the Authoritative Extraction Layer

**Status:** Accepted

**Category:** Data Persistence and Provenance

### Context

Directly storing extracted information as resolved database records could obscure original extraction evidence.

Identity resolution may combine observations that must remain individually inspectable.

### Decision

Persist document-level raw extraction results in independent UTF-8 JSON artifacts.

Maintain a corpus manifest.

Construct the relational database exclusively from the manifest-associated raw extraction artifacts.

### Storage Architecture

```mermaid
flowchart TD
    A["Parsed source document"] --> B["Raw extraction result"]
    B --> C["Document JSON artifact"]
    C --> D["Corpus manifest"]
    D --> E["Entity resolution"]
    E --> F["Relational database"]
```

### Persisted Information

- Original extracted text.
- Text blocks.
- Table cells.
- File metadata.
- Source hashes.
- Raw entity mentions.
- Raw relationships.
- Source locations.
- Extraction warnings.
- Processing errors.

### Alternatives Considered Retrospectively

| Alternative | Trade-off |
|---|---|
| Direct database insertion | Reduced visibility of extraction boundaries |
| In-memory processing only | Limited persisted reproducibility |
| Independent raw JSON storage | Additional storage and serialization |

### Rationale

A persisted raw evidence layer allows extraction and entity resolution to be investigated independently.

### Validation Mechanisms

- Source filename consistency.
- Document hash consistency.
- Unique entity mention identifiers.
- Unique relationship identifiers.
- Valid relationship endpoint references.
- Valid date references where applicable.
- Manifest-based reconstruction.
- Atomic replacement of individual JSON files.

### Recorded Verification

| Metric | Result |
|---|---:|
| Document JSON artifacts | 20 |
| Corpus manifests | 1 |
| Raw entity mentions | 359 |
| Raw relationships | 114 |
| Passing storage tests | 12 |

The original development log reports identical file content when exporting the same document repeatedly.

### Consequences

Raw JSON provides an inspectable boundary between extraction and canonical identity resolution.

It may increase storage requirements and can contain sensitive information.

### Limitations

Preserving source-level evidence does not guarantee semantic correctness, exhaustive extraction or cryptographically authenticated integrity.

Individual file replacement does not establish an atomic transaction across the entire corpus.

### Implementation References

- [Raw JSON Store](src/pdi/storage/json_store.py)
- [Raw Export Pipeline](scripts/export_raw.py)
- [Raw Storage Tests](tests/test_json_store.py)

---

## ADR-017 — Identifier-First Entity Resolution

**Status:** Accepted

**Category:** Identity Resolution

### Context

The same real-world person or organisation may occur in multiple documents using different names or textual representations.

People with identical names may also represent distinct identities.

### Decision

Prioritize explicitly associated national identifiers when resolving canonical entities.

Preserve alternative names as aliases.

Use exact normalized organisation-name matching where permitted by the available identity evidence.

Do not merge unidentified people solely on the basis of matching names.

### Resolution Strategy

```mermaid
flowchart TD
    A["Raw entity mention"] --> B{"Identifier conflict?"}
    B -->|Yes| C["Separate unresolved identity"]
    B -->|No| D{"Explicit identifier present?"}
    D -->|Yes| E["Identifier-based canonical identity"]
    D -->|No| F{"Organisation mention?"}
    F -->|Yes| G["Conservative exact-name resolution"]
    F -->|No| H["Preserve unresolved person"]
```

### Alternatives Considered Retrospectively

| Approach | Risk |
|---|---|
| Name-only resolution | Incorrect merging of similar identities |
| Fuzzy matching | Increased ambiguity and false matches |
| Identifier-only resolution | Unresolved entities with missing identifiers |
| Identifier-first with conservative fallback | Requires explicit conflict handling |

### Canonical Identity Properties

The resolver maintains:

- Deterministic canonical identifiers.
- Entity category.
- Canonical display name.
- Associated identifier where available.
- Alternative names.
- Mention counts.
- Resolution methods.

### Recorded Verification

The original development log reports:

- Three alternative brokerage names resolved into a single identifier-backed organisational identity.
- A person appearing in two corporate notices resolved to a shared personal identity.

Individual source names and identifier values are not reproduced here.

### Consequences

Identifier-first resolution reduces reliance on name similarity alone.

Conservative resolution can preserve multiple observations of the same real-world identity when reliable identifiers are unavailable.

### Limitations

- Identifier validation is structural, not complete checksum validation.
- Incorrectly extracted identifier associations can affect canonical identity resolution.
- Exact normalized organisation-name matching may produce incorrect merges.
- No independently annotated entity resolution benchmark is available.

### Implementation Reference

[Entity Resolver](src/pdi/resolution/entity_resolver.py)

---

## ADR-018 — SQLite Relational Storage

**Status:** Accepted

**Category:** Database Architecture

### Context

Extracted and resolved document information must support cross-document queries while maintaining explicit relationships between identities and original source observations.

### Decision

Use SQLite as the structured intelligence database.

Separate raw evidence, canonical identities, aliases and canonical relationships into relational tables.

### Alternatives Considered Retrospectively

| Storage Approach | Consideration |
|---|---|
| CSV-only storage | Limited relational constraints |
| JSON-only storage | More complex structured querying |
| SQLite | Local, portable relational database |
| PostgreSQL | Requires additional database infrastructure |
| Graph database | Additional operational complexity |

### Rationale

SQLite supports relational modeling, SQL analytics and data integrity checks without requiring a dedicated database server.

The current local workload does not establish a need for distributed database infrastructure.

### Database Schema

| Table | Responsibility |
|---|---|
| documents | Source metadata and statuses |
| canonical_entities | Resolved identities |
| people | Personal identity records |
| organisations | Organisational identity records |
| aliases | Alternative entity names |
| raw_mentions | Original entity observations |
| raw_relationships | Original relationship observations |
| relationships | Canonical relationships |
| relationship_evidence | Relationship provenance mapping |
| resolution_warnings | Identity resolution warnings |

### Identifier Storage

Corporate and personal identifiers are stored as text to preserve leading zeros.

### Database Construction Strategy

```mermaid
flowchart TD
    A["Raw JSON artifacts"] --> B["Entity resolution"]
    B --> C["Temporary SQLite database"]
    C --> D["Populate relational schema"]
    D --> E["Integrity verification"]
    E --> F{"Validation successful?"}
    F -->|Yes| G["Replace previous database"]
    F -->|No| H["Retain previous database"]
```

### Integrity Mechanisms

- Primary keys.
- Foreign keys.
- Unique constraints.
- Non-null constraints.
- Composite keys.
- Indexed analytical attributes.
- SQLite integrity checks.

### Recorded Results

| Metric | Recorded Value |
|---|---:|
| Documents | 20 |
| Canonical entities | 66 |
| Organisations | 42 |
| People | 24 |
| Aliases | 73 |
| Raw mentions | 359 |
| Raw relationships | 114 |
| Canonical relationships | 56 |
| Relationship evidence records | 56 |
| Foreign key violations | 0 |
| Database integrity | ok |

### Consequences

The relational architecture supports portable local analytics and deterministic reconstruction.

It is not designed as a distributed concurrent-write platform.

### Limitations

The absence of database integrity errors does not establish the semantic correctness of every extracted or resolved identity.

### Implementation References

- [SQLite Store](src/pdi/storage/sqlite_store.py)
- [Database Tests](tests/test_database.py)

---

## ADR-019 — Single-Command Pipeline and SQL Analytics

**Status:** Accepted

**Category:** Pipeline Orchestration

### Context

Independent software components require a consistent execution entry point.

Users should be able to generate a complete relational intelligence database without manually coordinating each processing stage.

### Decision

Expose the complete workflow through:

```bash
python run.py corpus/
```

### Pipeline Responsibilities

1. Discover input documents.
2. Detect document formats.
3. Parse supported source documents.
4. Extract relevant information.
5. Extract evidence-backed relationships.
6. Export raw JSON artifacts.
7. Resolve canonical identities.
8. Construct the SQLite database.
9. Execute analytical SQL queries.
10. Generate a pipeline report.

### Alternatives Considered Retrospectively

- Manually execute each processing module.
- Introduce an external orchestration framework.
- Provide a lightweight command-line orchestration entry point.

### Rationale

The current prototype benefits from a simple and independently executable processing workflow without additional orchestration infrastructure.

### Analytical Query Design

Two SQL queries distinguish different interpretations of organisational connectivity.

| Query | Relationship Scope |
|---|---|
| Multi-organisation connections | Positions and representation |
| Multiple company positions | Positions only |

### Recorded Analytical Results

| Analytical Metric | Recorded Result |
|---|---:|
| People connected to multiple organisations | 17 |
| People holding positions in multiple companies | 1 |

### Verification

The historical development log records two consecutive pipeline executions that produced identical database record counts.

Identical counts are evidence of consistent output cardinality, not proof of byte-for-byte identical database contents.

### Consequences

The command-line interface simplifies execution, validation and reproducibility.

The current orchestration implementation does not provide distributed scheduling, parallel worker coordination or production workflow monitoring.

### Implementation References

- [Pipeline Entry Point](run.py)
- [Multi-Organisation Query](queries/multi_organisation_people.sql)
- [Multiple Position Query](queries/multiple_board_positions.sql)

---

## ADR-020 — Integration Testing and Logical Idempotency

**Status:** Accepted

**Category:** Engineering Verification

### Context

Individual component tests do not establish correctness of the complete raw extraction, entity resolution and database construction workflow.

Repeated processing must not accumulate duplicate database records or destroy original source observations.

### Decision

Extend the automated test suite with integration tests covering the complete persistence and identity resolution workflow.

### Verification Scope

- Raw mention preservation.
- Raw relationship preservation.
- Identifier uniqueness.
- Corporate alias resolution.
- Cross-document personal identity resolution.
- Canonical relationship evidence.
- Database schema integrity.
- Foreign key consistency.
- SQL query results.
- Repeated logical database reconstruction.

### Idempotency Strategy

Construct the database from the current manifest-associated raw artifacts instead of appending extraction results to the previous database.

Validate the new database before replacing the previous successful output.

### Recorded Final Test Results

| Test Category | Passing Cases |
|---|---:|
| Document parsing | 36 |
| Persian normalization | 28 |
| Information extraction | 20 |
| Raw JSON storage | 12 |
| Database integration | 24 |
| Total | 120 |

Recorded local execution:

```text
120 passed in 11.19s
```

This is a historical test result.

It does not represent a newly executed test run for every subsequent revision.

### Alternatives Considered Retrospectively

| Approach | Consideration |
|---|---|
| Append-only database updates | Requires explicit deduplication and update semantics |
| Manual database verification | Limited repeatable coverage |
| Validated full reconstruction | Simpler logical reconstruction for the current workload |

### Consequences

Logical database reconstruction simplifies repeatability and reduces accidental record accumulation.

Complete reconstruction may become inefficient for significantly larger document collections.

### Verification Boundaries

The automated tests validate implementation behavior for tested scenarios.

They do not establish:

- Corpus-wide entity extraction precision.
- Corpus-wide extraction recall.
- Relationship extraction accuracy.
- Complete entity resolution correctness.
- Generalization to unseen document collections.

Some historical integration tests depend on specific corpus inputs or generated research artifacts.

### Run the Test Suite

```bash
python -m pytest tests/ -q
```

### Implementation References

- [Parser Tests](tests/test_parsers.py)
- [Normalization Tests](tests/test_normalization.py)
- [Extraction Tests](tests/test_extraction.py)
- [Raw Storage Tests](tests/test_json_store.py)
- [Database Tests](tests/test_database.py)

---

## ADR-021 — Independent Interactive Analytics Dashboard

**Status:** Accepted

**Category:** Presentation and Analytics Architecture

### Context

Command-line reports and direct SQL queries are suitable for engineering validation but are less convenient for interactive exploration of document evidence.

The structured database and raw artifacts should support an independent analytical interface.

### Decision

Implement an optional Streamlit dashboard with Plotly visualizations.

Keep the dashboard outside the core extraction and database reconstruction workflow.

### Dashboard Architecture

```mermaid
flowchart TD
    A["Streamlit dashboard"] --> B["Read-only SQLite connection"]
    A --> C["Raw extraction artifacts"]
    A --> D["Source document previews"]
    A --> E["Quality reports"]
    B --> F["Interactive analytics"]
    C --> F
    D --> F
    E --> F
```

### Dashboard Modules

| Module | Responsibility |
|---|---|
| Overview | Processing and extraction statistics |
| Document Explorer | Source document and evidence inspection |
| Entity Explorer | Canonical identity investigation |
| Relationship Explorer | Organisational relationship visualization |
| SQL Analytics | Predefined analytical queries |
| Quality and Diagnostics | Integrity, testing and limitations |

### Alternatives Considered Retrospectively

- Command-line analytics only.
- Custom frontend and backend services.
- Local Streamlit presentation layer.

### Rationale

Streamlit enables interactive analytical exploration without introducing a separate web application architecture.

Plotly provides interactive charts and relationship visualizations.

### Database Access Decision

Use a read-only SQLite connection for dashboard queries.

The core database is constructed through the processing pipeline rather than through dashboard operations.

### Interface Requirements

- Persian right-to-left content rendering.
- Interactive filtering.
- Evidence-oriented investigation.
- Query result visualization.
- Local execution.
- CSV export.

### Consequences

The dashboard improves usability and analytical exploration.

Additional presentation dependencies are required when using the dashboard.

The extraction pipeline remains independently executable.

### Limitations

The current dashboard does not establish:

- Production-grade authentication.
- Multi-user authorization.
- Tenant isolation.
- Comprehensive monitoring.
- Distributed deployment support.

Stored quality reports may describe historical test executions rather than a newly executed test suite.

### Implementation References

- [Streamlit Dashboard](app.py)
- [Streamlit Configuration](.streamlit/config.toml)

---

## ADR-022 — Local Execution and Data Privacy Boundaries

**Status:** Accepted

**Category:** Runtime Security and Data Governance

### Context

Document intelligence applications may process corporate information, financial records and personal identifiers.

Processing architecture and storage boundaries must distinguish implementation convenience from actual security guarantees.

### Decision

Use a local-first execution architecture.

Avoid requiring external generative AI services for document parsing, information extraction, entity resolution or SQL analytics.

### Implemented Controls

| Control | Implementation |
|---|---|
| Local processing | Python runtime |
| Local relational storage | SQLite |
| Dashboard binding | 127.0.0.1 |
| Dashboard database access | Read-only connection |
| External AI inference | Not required |
| Streamlit usage statistics | Disabled |
| Local secret exclusion | Selected patterns in `.gitignore` |

### Alternatives Considered Retrospectively

- Cloud-native document processing.
- External AI service-based extraction.
- Local-first deterministic processing.

### Rationale

Local execution reduces the need to transmit document contents to external AI inference providers.

Read-only database access limits dashboard-side database modifications.

### Data Sensitivity

Potentially sensitive information may exist in:

- Source documents.
- Extracted entity mentions.
- Raw relationship records.
- Canonical identity records.
- JSON exports.
- Generated SQLite databases.
- Diagnostic reports.
- Test fixtures.

These artifacts require appropriate handling and distribution controls.

### Security Boundaries

The implementation does not currently provide:

- Encryption at rest.
- Comprehensive automatic anonymization.
- Dedicated user authentication.
- Fine-grained authorization.
- Multi-tenant security.
- Enterprise security monitoring.

SHA-256-based identifiers support deterministic identification and consistency checks.

They are not a substitute for encryption or anonymization.

### Distribution Requirements

Public repository distributions and demonstrations should use data that is appropriately authorized, sanitized or synthetic.

Local processing does not establish that all repository contents are safe for public distribution.

### Consequences

The local-first design provides a practical environment for privacy-conscious document analysis.

Additional engineering and security review are required before public or multi-user deployment.

### Implementation References

- [Pipeline Entry Point](run.py)
- [Dashboard Application](app.py)
- [Streamlit Configuration](.streamlit/config.toml)
- [Git Ignore Configuration](.gitignore)

---

## 4. Architectural Decision Relationships

Several architectural decisions depend on previous decisions.

```mermaid
flowchart TD
    A["ADR-002: Modular architecture"] --> B["ADR-003: Format detection"]
    B --> C["ADR-008: Parser registry"]
    C --> D["ADR-011: Normalization"]
    D --> E["ADR-012: Rule-based extraction"]
    E --> F["ADR-013: Contextual extraction"]
    F --> G["ADR-014: Named entity recognition"]
    G --> H["ADR-015: Relationships"]
    H --> I["ADR-016: Raw JSON"]
    I --> J["ADR-017: Identity resolution"]
    J --> K["ADR-018: SQLite"]
    K --> L["ADR-019: SQL analytics"]
    K --> M["ADR-021: Dashboard"]
```

Testing and data governance decisions apply across multiple architectural layers.

---

## 5. Engineering Trade-Off Summary

| Architecture Decision | Primary Benefit | Accepted Trade-Off |
|---|---|---|
| Local Python runtime | Simple execution | Environment-specific dependencies |
| Modular architecture | Maintainability | Additional interfaces |
| Content-based detection | Correct parser routing | Additional detection logic |
| Source-preserving parsing | Evidence traceability | Increased storage |
| Persian normalization | Consistent matching | Offset mapping complexity |
| Rule-based extraction | Determinism | Limited linguistic generalization |
| Context-aware extraction | Expanded coverage | Heuristic interpretation |
| Evidence-backed relationships | Traceable analytics | Domain-specific extraction rules |
| Raw JSON storage | Independent reconstruction | Additional persistence overhead |
| Identifier-first resolution | Stronger identity evidence | Unresolved or incorrectly associated identities |
| SQLite | Local relational analytics | Limited distributed-write scalability |
| Full database reconstruction | Logical idempotency | Rebuild cost for larger workloads |
| Streamlit dashboard | Interactive exploration | Additional presentation dependencies |
| Local-first execution | Reduced external data transmission | Additional deployment controls required |

---

## 6. Historical Extraction Evolution

The information extraction architecture was developed incrementally.

| Development Stage | Primary Mechanism | Raw Mentions |
|---|---|---:|
| V1 | Scalar rule-based extraction | 188 |
| V2 | Context-aware document and table extraction | 279 |
| V3 | Context-based named entity recognition | 354 |
| V5 | Refined entity and relationship extraction | 359 |

The recorded progression demonstrates expanded extraction coverage.

It does not independently establish improvement in extraction precision, recall or F1-score.

---

## 7. Recorded Final Engineering Baseline

| Metric | Recorded Result |
|---|---:|
| Reference documents | 20 |
| Successfully processed | 19 |
| Partially processed | 1 |
| Raw entity mentions | 359 |
| Raw relationships | 114 |
| Canonical entities | 66 |
| Canonical people | 24 |
| Canonical organisations | 42 |
| Aliases | 73 |
| Canonical relationships | 56 |
| Relationship evidence records | 56 |
| Foreign key violations | 0 |
| Recorded passing tests | 120 |
| Recorded pipeline execution time | 2.047 seconds |

The baseline represents a recorded local execution.

These results are not independent extraction accuracy or production scalability measurements.

---

## 8. Future Architectural Decisions

The following topics remain candidates for future ADRs.

| Proposed Decision | Engineering Objective |
|---|---|
| OCR architecture | Support image-only source documents |
| Native spreadsheet parsers | Support binary XLS and native XLSX |
| Advanced layout analysis | Improve Persian PDF interpretation |
| Financial unit normalization | Improve amount consistency |
| Identifier checksum validation | Strengthen identity evidence |
| Temporal relationship modeling | Improve historical interpretation |
| Shareholding graph representation | Extend ownership analytics |
| Human review workflow | Investigate ambiguous identities |
| Annotated evaluation corpus | Measure extraction quality |
| Automated continuous integration | Verify repository changes |
| Privacy-safe synthetic fixtures | Enable public reproducibility |
| Secure multi-user deployment | Support authorized shared access |

These are proposed development directions rather than currently implemented capabilities.

---

## 9. ADR Maintenance Guidelines

Future architecture decisions should be recorded using a consistent structure.

```text
ADR-NNN - Decision Title

Status:
Category:

Context:
    Technical problem and relevant constraints.

Decision:
    Selected architectural approach.

Alternatives:
    Relevant alternatives and their trade-offs.

Rationale:
    Reasons for selecting the proposed solution.

Verification:
    Available test results or supporting evidence.

Consequences:
    Positive and negative architectural effects.

Limitations:
    Unresolved technical constraints.

Implementation References:
    Relevant source modules and configuration files.
```

Historical decisions should not be silently removed when the implementation evolves.

When an architectural decision is replaced, its status should be updated to superseded and the replacement decision should be referenced.

---

## 10. Conclusion

The architecture of Persian Document Intelligence reflects a combination of modular software engineering, deterministic natural language processing, evidence preservation, conservative identity resolution and relational analytics.

The documented decisions prioritize inspectable processing behavior and explicit technical limitations.

These Architecture Decision Records establish a reviewable engineering foundation for evaluating and extending the project.

---

**Persian Document Intelligence (PDI)**

*Architecture Decision Records · Evidence-Preserving Engineering · Technical Transparency*
