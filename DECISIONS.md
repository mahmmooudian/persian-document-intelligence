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
|