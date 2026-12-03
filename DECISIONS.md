# Engineering Decision Log

**Project:** Persian Document Intelligence  
**Date:** December 4, 2026  
**Status:** In Development

---

## 1. Development Environment

### Decision

Use Python 3.10.11 with an isolated virtual environment.

The system is designed for local, CPU-only execution without requiring external APIs, paid services, GPU acceleration, or model training.

### Problem Encountered

The Windows PowerShell execution policy initially prevented the virtual environment activation script from running.

### Resolution

Adjusted the execution policy for the current PowerShell process only and successfully activated the virtual environment.

### Verification

- Successfully activated the virtual environment.
- Installed the required dependencies.
- Executed `python -m pip check` with no broken requirements reported.
- Excluded virtual environments and temporary development files from Git using `.gitignore`.

---

## 2. Modular System Architecture

### Decision

Separate the system into independent components:

- Document parsing
- Text preprocessing
- Entity extraction
- Relationship extraction
- Entity resolution
- Data storage
- Pipeline orchestration

### Rationale

The corpus contains heterogeneous document formats and structures. Separation of responsibilities enables independent development, testing, maintenance, and improvement of each component.

A unified document model was introduced to represent extracted text, tables, source locations, metadata, warnings, and errors.

SHA-256 hashing was implemented to support document identification and integrity verification.

### Verification

The document model was successfully instantiated and converted into a dictionary representation.

SHA-256 hashing was tested against an original corpus document.

Both components were subsequently covered by automated tests.

---

## 3. Content-Based File Format Detection

### Experiment

Implemented file format detection using binary signatures and internal file structures rather than relying exclusively on filename extensions.

### Finding

The file `doc_03.xls` is an HTML document rather than a conventional Excel workbook.

The actual corpus composition is:

| Format | Documents |
|---|---:|
| PDF | 10 |
| TXT | 8 |
| DOCX | 1 |
| HTML with XLS extension | 1 |
| Total | 20 |

### Decision

Select document parsers according to detected content formats.

Use BeautifulSoup to process the HTML-based financial document.

### Verification

The detector successfully classified all 20 corpus documents.

### Limitations

Legacy OLE-based file detection does not fully validate internal Excel workbook structures.

A binary XLS parser has not been implemented because the current corpus does not require one.

---

## 4. TXT Parsing and Data Provenance

### Decision

Read TXT documents directly from their original bytes using UTF-8 decoding.

Preserve original characters, whitespace, line endings, and character offsets without applying normalization during document parsing.

### Rationale

Preserving the original text is essential for validating extracted information against its source.

Premature normalization could alter the original representation and invalidate source offsets.

### Verification

- Successfully processed all eight TXT documents.
- Compared parsed text against the original UTF-8-decoded file contents.
- Verified that recorded text spans match their corresponding source substrings.
- Tested invalid UTF-8 input and confirmed that the parser returned a failed processing status.

### Limitations

Only UTF-8 encoding is currently supported.

Source offsets represent Unicode character positions rather than byte positions.

---

## 5. PDF Document Parsing

### Decision

Use PyMuPDF to extract:

- Page-level text
- Text blocks
- Page numbers
- Bounding boxes
- Detectable table structures
- Document metadata

Retain the extracted text without Persian language normalization during parsing.

### Experiment

Processed all ten PDF documents in the corpus.

### Results

| Processing Status | Documents |
|---|---:|
| Success | 9 |
| Partial | 1 |
| Failed | 0 |

### Problem Encountered

The file `doc_08.pdf` returned zero extractable characters and no detected tables using the current parsing method.

### Resolution

The document was assigned a partial processing status and flagged as potentially requiring OCR.

No OCR operation was performed.

### Rationale

Given the assessment deadline, completing and evaluating the core information extraction pipeline takes priority over introducing additional OCR dependencies for a single document.

### Limitations

- Persian text reading order is not guaranteed to be correct.
- Detected table structures have not been comprehensively validated against their visual representations.
- Non-empty extracted text does not necessarily indicate semantically usable text.
- OCR remains unimplemented.

---

## 6. DOCX Document Parsing

### Decision

Use python-docx together with direct inspection of Office Open XML structures.

### Finding

Important document information was contained within text boxes.

Paragraph-only extraction would not provide sufficient coverage of these document elements.

### Resolution

Extended the DOCX parser to extract text box content directly from the underlying XML.

### Observed Results

Processing `doc_01.docx` produced:

| Metric | Result |
|---|---:|
| Extracted characters | 2,103 |
| Text blocks | 20 |
| Text boxes | 3 |
| Tables | 1 |
| Extracted table cells | 12 |

The document date and reference code were successfully extracted from text boxes.

### Limitations

The assembled text does not necessarily reproduce the original visual reading order.

Nested tables and uncommon Word document structures are not comprehensively supported.

---

## 7. HTML-Based Financial Document Parsing

### Decision

Use BeautifulSoup to process `doc_03.xls` while preserving table, row, and column provenance.

Handle merged-cell attributes through `rowspan` and `colspan`.

### Observed Results

| Metric | Result |
|---|---:|
| Extracted characters | 10,933 |
| Detected tables | 13 |
| Extracted table cells | 859 |
| Cells with merged-cell attributes | 70 |

Selected table headers and cell values were inspected through terminal output.

### Limitations

These results establish structural extraction rather than semantic financial accuracy.

The organisation associated with the document and the financial interpretation of individual values require further evaluation.

No organisation association should be inferred without sufficient supporting evidence.

---

## 8. Automatic Parser Selection

### Decision

Introduce a unified parser registry that automatically selects the appropriate parser according to the detected file format.

### Rationale

A common interface simplifies document processing and eliminates the need for manual parser selection.

An individual document failure should not terminate the entire corpus-processing operation.

### Verification

The complete corpus was processed through the unified parser registry.

| Processing Status | Documents |
|---|---:|
| Success | 19 |
| Partial | 1 |
| Failed | 0 |
| Total | 20 |

### Error Handling Experiment

A deliberately nonexistent file was provided to the parser registry.

The registry captured the resulting exception and returned a failed document result instead of terminating execution.

---

## 9. Automated Testing

### Decision

Use pytest for automated regression testing and corpus-level integration testing.

### Test Coverage

| Component | Tests |
|---|---:|
| Document model | 1 |
| File hashing | 1 |
| Format detection | 6 |
| TXT parsing | 10 |
| PDF parsing | 4 |
| DOCX parsing | 3 |
| HTML parsing | 3 |
| Parser registry | 4 |
|## Development Session — December 4, 2026

### Decision 11 — Persian Text Normalization with Source Preservation

**Problem**

The corpus contains Arabic and Persian character variants, Persian and Arabic digits, Unicode presentation forms, zero-width characters, inconsistent whitespace, and mixed punctuation.

**Decision**

Implement a deterministic Persian normalization layer using Unicode normalization and explicit character mappings.

Maintain an offset mapping between normalized characters and the original extracted text.

**Rationale**

Normalization improves matching consistency, but the assessment requires preservation of original extraction evidence. Directly replacing source text would compromise traceability.

**Verification**

- 28 normalization tests passed.
- Original source spans were successfully recovered.
- Persian digits and Arabic character variants were normalized.
- Original source text remained unchanged.

**Limitation**

Normalization does not independently solve the reading-order problems observed in Persian PDF documents.

---

### Decision 12 — Deterministic Rule-Based Information Extraction

**Problem**

The corpus contains legal notices, financial disclosures, corporate announcements, and structured tables requiring extraction of multiple information categories.

**Decision**

Implement regular-expression and context-based extraction rather than introducing an external language model.

**Rationale**

The dataset is relatively small, the implementation runs locally, and deterministic rules provide explainability, reproducibility, and direct source attribution.

**Initial Result**

The first extraction engine produced 188 raw mentions across eight information categories.

**Observed Failure**

Financial amounts and national identifiers were frequently missed when their labels and values appeared in separate PDF table cells.

The initial implementation extracted only four financial amount mentions.

---

### Decision 13 — Context-Aware PDF and Table Extraction

**Problem**

Persian PDF content exhibited reversed character order, reversed word order, split tables, and numeric values separated from their semantic headers.

**Decision**

Introduce a separate PDF text interpretation layer and context-aware table extraction.

Use recognizable header vocabulary to detect visual RTL reversal. Associate numeric cells with semantic column headers where sufficient structural evidence exists.

**Verification**

The second extraction engine produced 279 raw mentions.

Observed improvements included:

- Recovery of the CEO name and national code in doc_16.pdf.
- Recovery of three financial amounts in doc_17.pdf.
- Extraction of seven people and seven organisations from the board table in doc_09.pdf.

**Limitation**

An increase in extraction count does not establish an increase in precision or recall.

Table layout inference remains heuristic, and historical versus newly appointed representatives are not always distinguishable.

---

### Decision 14 — Context-Based Named Entity Recognition

**Problem**

Scalar extraction identifies dates, amounts, and identifiers but does not adequately identify people and organisations.

**Decision**

Implement Persian legal-language patterns using personal titles, identifier labels, representation expressions, corporate headers, and auditing terminology.

**Result**

The third extraction engine produced 354 raw mentions, including:

- 73 organisation mentions.
- 27 person mentions.

**Observed Errors**

- A reversed aggregate label in doc_15.pdf was incorrectly classified as an organisation.
- A newspaper name in doc_18.txt included additional descriptive words.
- The corporate identifier pattern initially missed identifiers introduced by the expression “شماره ملی” in doc_20.txt.
- The nominal share value in doc_11.txt was initially missed.

**Response**

Introduce a refinement layer for aggregate labels, additional corporate identifier expressions, and nominal financial amounts.

The newspaper boundary rule was also revised, but its correctness requires further verification.

---

### Decision 15 — Evidence-Backed Relationship Extraction

**Problem**

Recognizing people and organisations independently does not establish meaningful connections between them.

**Decision**

Extract relationships using legal clauses, nearby identifiers, representation expressions, role patterns, and structured table rows.

The implemented relationship categories are:

- holds_position
- represents
- audits
- has_national_id
- has_national_code

**Result**

The extraction pipeline produced 114 raw relationships:

- 31 corporate identifier associations.
- 27 personal identifier associations.
- 31 position relationships.
- 20 representation relationships.
- 5 auditing relationships.

**Verification**

A person appearing in doc_19.txt and doc_20.txt was associated with the same national code and different corporate positions.

**Limitation**

Financial, shareholding, and some historical relationships remain incomplete. Ambiguous relationship dates are not automatically assigned.

---

### Decision 16 — Raw JSON as the Authoritative Extraction Layer

**Problem**

Entity resolution and database normalization could otherwise overwrite or obscure original extraction results.

**Decision**

Persist each document's extracted text, table cells, metadata, entity mentions, relationships, source locations, warnings, and errors in independent UTF-8 JSON files.

Maintain a separate manifest containing corpus-level statistics.

Build the SQL database exclusively from these persisted extraction results.

**Verification**

- 20 document JSON files generated.
- One corpus manifest generated.
- 359 raw entity mentions preserved.
- 114 raw relationships preserved.
- 12 storage tests passed.
- Repeated export of the same document produced identical file content.

**Limitation**

The JSON layer preserves extracted evidence but does not guarantee semantic correctness or complete recovery of the source document.

---

### Decision 17 — Identifier-First Entity Resolution

**Problem**

The same legal entity may appear under different names across documents. Personal names may also recur across multiple corporate notices.

**Decision**

Use national identifiers as primary identity keys.

Preserve alternative names as aliases. Associate unidentified organisations through exact normalized name matching when no identifier conflict is observed.

Do not automatically merge unidentified people solely on name similarity.

**Verification**

Three different brokerage names were resolved to one corporate identity using a shared national identifier.

A person appearing in two corporate notices was resolved to one personal identity using a shared national code.

**Limitation**

Identifiers are checked for structural validity but not full checksum validity.

Exact-name organisation matching without explicit identifiers is heuristic and may produce incorrect merges.

---

### Decision 18 — SQLite Relational Storage

**Decision**

Use SQLite as the relational database because it provides portable, local, serverless storage.

Separate canonical identities, raw mentions, raw relationships, resolved relationships, aliases, and relationship evidence.

Preserve identifiers as text to avoid losing leading zeros.

Build a fresh database and replace the previous successful database only after integrity validation.

**Observed Result**

- Documents: 20
- Canonical entities: 66
- Organisations: 42
- People: 24
- Aliases: 73
- Raw mentions: 359
- Raw relationships: 114
- Resolved organisational relationships: 56
- Foreign key violations: 0
- Database integrity: OK

The absence of database integrity errors does not establish semantic correctness of all extracted or resolved identities.

---

### Decision 19 — Single-Command Pipeline and SQL Queries

**Decision**

Expose the complete processing workflow through:

`python run.py corpus/`

The command performs document parsing, information extraction, raw JSON export, entity resolution, SQLite database construction, SQL query execution, and report generation.

Provide separate SQL queries for:

- People connected to more than one organisation.
- People holding positions in more than one company.

**Verification**

The general query returned 17 people connected to multiple organisations.

The position-specific query returned one person holding positions in two different companies.

Two consecutive pipeline executions produced identical database record counts.

---

### Decision 20 — Integration Testing and Idempotency

**Decision**

Add automated database integration tests covering raw evidence preservation, referential integrity, identifier uniqueness, alias resolution, cross-document identity resolution