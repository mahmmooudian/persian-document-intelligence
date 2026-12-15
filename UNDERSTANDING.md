# Data Understanding & Engineering Requirements

## Persian Document Intelligence (PDI)

**Document Analysis · Data Engineering · Information Extraction · Entity Resolution**

---

## 1. Purpose

This document establishes the data understanding, problem definition, functional requirements, engineering constraints and evaluation boundaries of Persian Document Intelligence.

The project investigates the transformation of heterogeneous Persian documents into structured, evidence-backed information and queryable organisational relationships.

The primary objective is to preserve the connection between extracted information and its original document evidence throughout the processing pipeline.

---

## 2. Dataset Overview

The reference corpus consists of 20 heterogeneous Persian documents.

| File Format | Document Count | Percentage |
|---|---:|---:|
| PDF | 10 | 50% |
| TXT | 8 | 40% |
| DOCX | 1 | 5% |
| HTML with XLS extension | 1 | 5% |
| Total | 20 | 100% |

The corpus contains unstructured and semi-structured corporate, administrative, legal and financial information.

Document categories include:

- Corporate change notices
- Board appointments
- Shareholder information
- Capital increases
- Financial statements
- Meeting invitations
- Securities issuance approvals
- Organisational announcements

The documents exhibit variation in structure, terminology, formatting and information completeness.

---

## 3. Data Characteristics

### 3.1 Structural Heterogeneity

The input documents contain multiple structural representations.

| Structure | Description |
|---|---|
| Plain text | Unstructured textual information |
| Paragraphs | Sequential document content |
| PDF text blocks | Spatially positioned text |
| Tables | Row-oriented and column-oriented information |
| Merged cells | Complex tabular relationships |
| Headers and footers | Additional contextual information |
| Text boxes | Embedded document content |

A common document representation is required to support downstream extraction independently of file format.

### 3.2 Persian Language Characteristics

The corpus presents several language-specific challenges:

- Arabic and Persian character variations
- Persian and Arabic numerical representations
- Unicode presentation forms
- Zero-width characters
- Inconsistent whitespace
- Mixed punctuation
- Right-to-left text
- Visually reversed PDF reading order
- Inconsistent date representations

Normalization must support information extraction without overwriting original source evidence.

### 3.3 Identity Characteristics

Some people and organisations appear across multiple documents and reporting periods.

Identity representation may vary because of:

- Alternative organisation names
- Historical corporate names
- Abbreviations
- Legal-form descriptions
- Missing identifiers
- Character normalization differences
- Inconsistent naming conventions

These variations motivate the use of an explicit entity resolution layer.

### 3.4 Financial Information Characteristics

Financial information may appear in textual descriptions or complex tables.

Potential interpretation challenges include:

- Monetary unit differences
- Ambiguous numeric values
- Share counts
- Percentages
- Inconsistent decimal separators
- Missing contextual headers
- Financial statement complexity

Complete financial statement interpretation is outside the current implemented extraction coverage.

---

## 4. Problem Definition

The principal engineering problem is the transformation of heterogeneous document evidence into reliable structured observations.

The system must distinguish between:

1. Original document content.
2. Normalized text representations.
3. Raw extracted entity mentions.
4. Evidence-backed relationships.
5. Canonical resolved identities.
6. Structured analytical results.

These representations must remain traceable to their supporting source documents.

---

## 5. Engineering Objectives

The project is designed around the following objectives:

1. Support heterogeneous Persian document ingestion.
2. Detect document formats using content-based evidence.
3. Extract textual and tabular information.
4. Preserve original source locations.
5. Normalize Persian-language variations.
6. Identify relevant scalar and named entities.
7. Extract evidence-supported relationships.
8. Resolve identities across multiple documents.
9. Preserve alternative and historical entity names.
10. Retain unresolved identities when evidence is insufficient.
11. Construct a queryable relational database.
12. Support reproducible data reconstruction.
13. Enable interactive investigation of extracted information.
14. Document extraction limitations transparently.

---

## 6. Functional Requirements

| ID | Requirement | Current Status |
|---|---|---|
| FR-001 | Recursive document discovery | Implemented |
| FR-002 | Content-based document format detection | Implemented |
| FR-003 | TXT parsing | Implemented |
| FR-004 | PDF text and table extraction | Implemented |
| FR-005 | DOCX parsing | Implemented |
| FR-006 | HTML table extraction | Implemented |
| FR-007 | Persian text normalization | Implemented |
| FR-008 | Source location preservation | Implemented |
| FR-009 | Scalar entity extraction | Implemented |
| FR-010 | Contextual information extraction | Implemented |
| FR-011 | Rule-based named entity extraction | Implemented |
| FR-012 | Evidence-backed relationship extraction | Implemented |
| FR-013 | Cross-document entity resolution | Implemented |
| FR-014 | Canonical entity alias management | Implemented |
| FR-015 | Raw JSON persistence | Implemented |
| FR-016 | Relational database construction | Implemented |
| FR-017 | Organisational relationship analytics | Implemented |
| FR-018 | Interactive local dashboard | Implemented |
| FR-019 | OCR for scanned documents | Not implemented |
| FR-020 | Comprehensive financial statement interpretation | Partial |
| FR-021 | Complete shareholding relationship extraction | Partial |
| FR-022 | Complete historical relationship modeling | Partial |

---

## 7. Information Extraction Scope

### 7.1 Supported Entity Categories

| Entity Category | Description |
|---|---|
| Organisation | Corporate or institutional name |
| Person | Personal identity mention |
| National ID | Corporate identifier |
| National Code | Personal identifier |
| Registration Number | Organisation registration reference |
| Date | Temporal information |
| Amount | Financial value |
| Role | Organisational position or responsibility |
| Percentage | Relative numerical value |
| Share Count | Quantity of shares |

The extraction subsystem combines regular expressions, contextual rules and document structure.

---

## 8. Relationship Extraction Scope

### 8.1 Implemented Relationship Types

| Relationship Type | Source | Target |
|---|---|---|
| holds_position | Person | Organisation |
| represents | Person | Organisation |
| audits | Organisation | Organisation |
| has_national_id | Organisation | Identifier |
| has_national_code | Person | Identifier |

### 8.2 Extended Research Scope

Additional relationship categories of interest include:

- Shareholding
- Corporate ownership
- Financial participation
- Financing relationships
- Historical appointment transitions

These categories are potential extensions rather than comprehensively implemented capabilities.

### 8.3 Relationship Evidence

Every extracted relationship should retain available information about:

- Source entity mention
- Target entity mention
- Relationship category
- Supporting source text
- Document reference
- Source location
- Associated role
- Associated date where available

Relationships without sufficient supporting evidence should not be fabricated.

---

## 9. Data Provenance Requirements

Source evidence must remain distinguishable from normalized and resolved information.

```mermaid
flowchart TD
    A["Original document"] --> B["Parsed source content"]
    B --> C["Normalized representation"]
    C --> D["Raw entity extraction"]
    D --> E["Raw relationship extraction"]
    E --> F["Evidence-preserving storage"]
    F --> G["Canonical entity resolution"]
    G --> H["Relational analytics"]
```

Provenance requirements include:

- Original source filename
- Source document hash
- Original extracted text
- Source location
- Entity extraction method
- Relationship evidence
- Resolution method

Canonical identity construction must not overwrite persisted raw extraction evidence.

---

## 10. Entity Resolution Requirements

### 10.1 Identifier-Based Resolution

Explicitly associated national identifiers are treated as stronger identity evidence than name similarity.

The preferred identity attributes are:

| Entity Type | Primary Identity Attribute |
|---|---|
| Person | Personal national code |
| Organisation | Corporate national identifier |

### 10.2 Name-Based Resolution

Normalised organisation-name matching may be used where identifier evidence is unavailable and the implemented resolution rules permit it.

Name-based associations must remain distinguishable from identifier-backed associations.

### 10.3 Ambiguity Handling

The resolution subsystem should:

- Preserve conflicting observations.
- Avoid unsupported identity assumptions.
- Preserve original entity mentions.
- Retain unresolved individuals.
- Preserve alternative entity names.
- Record applicable resolution methods.

Unidentified individuals should not be merged solely because their names match.

### 10.4 Historical Relationships

Historical organisational observations should remain available alongside other recorded relationships.

The available evidence does not always establish the current validity or simultaneous existence of organisational positions.

---

## 11. Non-Functional Requirements

| ID | Requirement | Engineering Approach |
|---|---|---|
| NFR-001 | Modularity | Independent software components |
| NFR-002 | Explainability | Explicit extraction and resolution rules |
| NFR-003 | Traceability | Source evidence and location preservation |
| NFR-004 | Reproducibility | Deterministic processing |
| NFR-005 | Data integrity | Relational constraints and validation |
| NFR-006 | Local execution | No required external AI services |
| NFR-007 | Maintainability | Shared data models and component boundaries |
| NFR-008 | Extensibility | Parser registry and layered extraction |
| NFR-009 | Reliability | Temporary storage and validated replacement |
| NFR-010 | Testability | Automated component and integration tests |
| NFR-011 | Transparency | Explicit warnings, errors and limitations |

---

## 12. Data Quality Requirements

The system investigates data quality across several dimensions.

| Dimension | Objective |
|---|---|
| Completeness | Identify available relevant information |
| Consistency | Maintain comparable normalized representations |
| Uniqueness | Reduce inappropriate duplicate canonical identities |
| Validity | Check supported structural formats |
| Traceability | Preserve the original source evidence |
| Referential integrity | Maintain valid relational references |
| Interpretability | Distinguish observations from resolved information |

These dimensions describe engineering and evaluation objectives.

They do not imply that every extracted observation has been independently verified.

---

## 13. Processing Statuses

| Status | Definition |
|---|---|
| success | Document processing completed |
| partial | Usable information was extracted, but processing remains incomplete |
| failed | Document processing could not be completed |

The recorded reference execution produced:

| Status | Documents |
|---|---:|
| Successful | 19 |
| Partial | 1 |
| Failed | 0 |

Documents with missing or unavailable content must not be interpreted as fully extracted.

---

## 14. Engineering Decision Boundaries

### 14.1 Historical Versus Current Information

The system preserves distinct source observations rather than automatically replacing earlier relationships with newer ones.

Reliable temporal reasoning requires additional date and relationship modeling.

### 14.2 Ambiguous Identities

When identity evidence is insufficient, conservative resolution is preferred over unsupported merging.

This may result in multiple unresolved observations referring to the same real-world individual.

### 14.3 Financial Extraction Coverage

The current implementation focuses on supported financial patterns and contextual information.

Exhaustive extraction of every financial table cell is not established.

### 14.4 Unsupported Documents

Documents requiring OCR or unsupported parsing mechanisms remain explicitly identified through their processing status.

The system does not generate substitute content for unavailable source evidence.

---

## 15. Out of Scope

The following capabilities are outside the primary implemented scope:

- Signature verification
- Seal authentication
- Barcode interpretation
- Comprehensive address extraction
- Educational qualification extraction
- External identity enrichment
- External corporate registry verification
- Full OCR processing
- Complete financial statement reconstruction
- Comprehensive ownership graph construction
- Unsupported relationship inference
- Production-scale distributed ingestion

Unsupported relationships must not be introduced through assumptions.

---

## 16. Evaluation Methodology

The project distinguishes between software validation and information extraction quality.

### 16.1 Software Validation

Software validation investigates:

- Parser behavior
- Unicode normalization
- Source offset preservation
- Extraction rule behavior
- Raw JSON validation
- Relational integrity
- Identity reconstruction
- SQL query behavior

### 16.2 Extraction Quality Evaluation

Comprehensive extraction quality requires independently annotated reference data.

Relevant future metrics include:

- Entity extraction precision
- Entity extraction recall
- Entity extraction F1-score
- Relationship extraction precision
- Relationship extraction recall
- Entity resolution accuracy

These metrics are not claimed without appropriate evaluation evidence.

### 16.3 Recorded Engineering Results

| Metric | Recorded Value |
|---|---:|
| Input documents | 20 |
| Raw entity mentions | 359 |
| Raw relationships | 114 |
| Canonical entities | 66 |
| Canonical relationships | 56 |
| Foreign key violations | 0 |
| Recorded passing tests | 120 |

---

## 17. Data Governance

Input documents and generated artifacts may contain sensitive information.

Responsible project usage requires:

- Authorized document access.
- Appropriate handling of personal identifiers.
- Controlled distribution of extracted information.
- Independent verification of consequential analytical findings.
- Use of sanitized or synthetic data for public demonstrations.

Source evidence preservation must not be interpreted as permission to distribute confidential information.

---

## 18. Conclusion

Persian Document Intelligence addresses the engineering challenges of heterogeneous Persian document processing through a modular, evidence-oriented architecture.

The project establishes a structured foundation for information extraction, cross-document identity resolution and organisational relationship analytics.

The design prioritizes deterministic processing, transparent data transformations, relational integrity and conservative interpretation of ambiguous information.

---

**Persian Document Intelligence (PDI)**

*Data Understanding · Engineering Requirements · Evidence-Preserving Information Extraction*
