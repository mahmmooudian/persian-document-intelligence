# Engineering Validation & Quality Report

## Persian Document Intelligence (PDI)

**Software Validation · Information Extraction Evaluation · Data Integrity · Error Analysis · Reproducibility**

---

## 1. Executive Summary

This document presents the recorded engineering validation, qualitative extraction evaluation and known limitations of Persian Document Intelligence.

The evaluation investigates the behavior of the complete document intelligence workflow, including:

- Document ingestion and parsing
- Persian language normalization
- Scalar and named entity extraction
- Contextual table interpretation
- Relationship extraction
- Source evidence preservation
- Cross-document entity resolution
- Relational database construction
- SQL analytics
- Automated software verification

The report intentionally distinguishes between successful technical execution and semantic extraction quality.

A successfully processed document does not necessarily contain complete or correct extracted information.

Similarly, passing automated software tests does not establish perfect real-world information extraction accuracy.

---

## 2. Evaluation Metadata

| Property | Recorded Value |
|---|---|
| Project | Persian Document Intelligence |
| Historical evaluation date | December 4, 2026 |
| Evaluated implementation | Git commit `abde7de` |
| Reference corpus | 20 Persian documents |
| Evaluation approach | Qualitative document-level review |
| Processing architecture | Deterministic and local |
| Primary database | SQLite |
| Test framework | Pytest |
| Independent annotated benchmark | Not available |

This report consolidates historical evaluation observations and recorded execution results.

It does not represent a new full execution of every experiment against the latest repository revision.

---

## 3. Evaluation Objectives

The validation framework investigates five principal engineering dimensions.

| Dimension | Objective |
|---|---|
| Functional correctness | Verify expected software behavior |
| Extraction quality | Investigate selected source-supported facts and extraction errors |
| Data provenance | Verify preservation of original extraction evidence |
| Relational integrity | Validate structured database relationships |
| Reproducibility | Investigate consistency across repeated processing |

Additional objectives include:

1. Identify unsupported document structures.
2. Investigate Persian-specific extraction problems.
3. Distinguish raw observations from canonical identities.
4. Evaluate identifier-based identity associations.
5. Validate selected analytical query results.
6. Document unresolved information.
7. Establish a prioritized improvement roadmap.

---

## 4. Evaluation Methodology

### 4.1 Evaluation Workflow

```mermaid
flowchart TD
    A["Reference document corpus"] --> B["Document parsing"]
    B --> C["Inspect text and table evidence"]
    C --> D["Inspect entity extraction"]
    D --> E["Inspect relationships"]
    E --> F["Review canonical identities"]
    F --> G["Validate relational database"]
    G --> H["Evaluate analytical queries"]
    H --> I["Document errors and limitations"]
```

Automated tests complement the qualitative document review.

### 4.2 Extraction Classification

| Classification | Definition |
|---|---|
| Correct extraction | Source-supported value assigned an appropriate information type |
| Incorrect extraction | Value assigned an incorrect type, boundary or semantic interpretation |
| Missed extraction | Relevant source information absent from extracted results |
| Incomplete extraction | Information recovered without its complete contextual attributes |
| Unresolved information | Observation without sufficient identity or relationship evidence |

### 4.3 Processing Statuses

Processing status is evaluated independently of semantic extraction quality.

| Status | Meaning |
|---|---|
| Success | Processing workflow completed |
| Partial | Processing incomplete or relevant content unavailable |
| Failed | Processing could not be completed |

### 4.4 Review Boundaries

The original evaluation used:

- Document-level inspection.
- Generated extraction audit reports.
- Selected source-to-output comparisons.
- Relational database inspection.
- SQL query verification.
- Automated software tests.

AI-assisted review was used to support selected comparisons and identify potential extraction errors.

The reference review is not an independently annotated gold-standard evaluation.

Consequently, complete corpus-wide precision, recall and F1-score are not reported.

### 4.5 Evidence Privacy

This report retains aggregate measurements, error categories and technical observations.

Individual personal names, personal identifiers, confidential financial values and unnecessary source-specific identifying details are not reproduced in the report.

Full evidence should only be inspected through authorized document artifacts.

---

## 5. Reference Corpus

### 5.1 Corpus Composition

| File Format | Documents |
|---|---:|
| PDF | 10 |
| TXT | 8 |
| DOCX | 1 |
| HTML with XLS extension | 1 |
| Total | 20 |

### 5.2 Document Characteristics

The reference corpus includes:

- Corporate change notices.
- Board appointments.
- Auditor appointments.
- Registered capital increases.
- Financial statements.
- Shareholder information.
- Meeting invitations.
- Material information disclosures.
- Securities issuance information.

### 5.3 Principal Data Challenges

- Heterogeneous document structures.
- Persian Unicode inconsistencies.
- Complex table layouts.
- Mixed numerical separators.
- Missing identifiers.
- Historical organisation names.
- Reversed PDF reading order.
- Image-based PDF content.
- Ambiguous entity relationships.
- Incomplete temporal information.

---

## 6. Recorded Engineering Baseline

| Metric | Result |
|---|---:|
| Input documents | 20 |
| Successfully processed | 19 |
| Partially processed | 1 |
| Failed documents | 0 |
| Raw entity mentions | 359 |
| Raw relationships | 114 |
| Canonical entities | 66 |
| Canonical organisations | 42 |
| Canonical people | 24 |
| Entity aliases | 73 |
| Canonical relationships | 56 |
| Relationship evidence records | 56 |
| Foreign key violations | 0 |
| Resolution warnings | 0 |
| Recorded automated tests passed | 120 / 120 |
| Recorded pipeline execution time | 2.047 seconds |

The recorded measurements describe the reference execution environment and corpus.

They do not establish production-scale throughput, generalization performance or complete semantic correctness.

---

## 7. Document Processing Coverage

### 7.1 Processing Results

| Processing Status | Document Count | Percentage |
|---|---:|---:|
| Success | 19 | 95% |
| Partial | 1 | 5% |
| Failed | 0 | 0% |
| Total | 20 | 100% |

### 7.2 Processing Coverage Formula

```text
Successful Processing Rate =
    Successfully Processed Documents / Total Documents

Successful Processing Rate = 19 / 20 = 95%
```

This metric represents processing completion rather than extraction accuracy.

### 7.3 Partial Document Processing

The partially processed PDF contained no usable extractable text under the implemented parsing method.

OCR is not currently implemented.

The document was retained in the processing manifest and database with warnings rather than being silently discarded.

---

## 8. Document-Level Extraction Results

| Document | Raw Mentions | Raw Relationships | Status |
|---|---:|---:|---|
| doc_01.docx | 18 | 0 | Success |
| doc_02.txt | 30 | 13 | Success |
| doc_03.xls | 39 | 0 | Success |
| doc_04.pdf | 4 | 0 | Success |
| doc_05.txt | 18 | 9 | Success |
| doc_06.pdf | 9 | 2 | Success |
| doc_07.txt | 16 | 5 | Success |
| doc_08.pdf | 0 | 0 | Partial |
| doc_09.pdf | 34 | 28 | Success |
| doc_10.txt | 14 | 5 | Success |
| doc_11.txt | 13 | 2 | Success |
| doc_12.pdf | 4 | 0 | Success |
| doc_13.pdf | 7 | 0 | Success |
| doc_14.pdf | 15 | 4 | Success |
| doc_15.pdf | 34 | 0 | Success |
| doc_16.pdf | 9 | 2 | Success |
| doc_17.pdf | 7 | 0 | Success |
| doc_18.txt | 16 | 5 | Success |
| doc_19.txt | 37 | 17 | Success |
| doc_20.txt | 35 | 22 | Success |
| Total | 359 | 114 | 19 successful, 1 partial |

### Interpretation

Document-level extraction counts provide visibility into processing coverage.

They should not be interpreted as verified true-positive counts.

A document with zero extracted relationships may contain relevant relationships that the current implementation does not support.

---

## 9. Individual Document Quality Review

### 9.1 doc_01.docx — Lease Bond Issuance Authorisation

| Property | Result |
|---|---:|
| Raw mentions | 18 |
| Raw relationships | 0 |
| Processing status | Success |

**Expected information**

- Issuer and financing beneficiary.
- Guarantor.
- Auditor.
- Underwriters.
- Market makers.
- Sales and payment agents.
- Bond amount.
- Rental income rate.
- Supporting share information.

**Correctly recovered observations**

- Selected organisational names.
- Bond amount.
- Rental income rate.
- Share count.
- Relevant date information.
- Information contained in Word text boxes and tables.

**Missed or incomplete information**

- Selected guarantor and investment-fund entities.
- Underlying share issuer.
- Complete financing relationships.
- Service-provider relationships.

**Quality assessment**

Structural document parsing and selected scalar extraction succeeded.

The complete financing structure is not represented by the current relationship model.

**Recommended improvement**

Introduce a domain-specific financial instrument and service-provider relationship model.

---

### 9.2 doc_02.txt — Brokerage Management Changes

| Property | Result |
|---|---:|
| Raw mentions | 30 |
| Raw relationships | 13 |
| Processing status | Success |

**Correctly recovered observations**

- Three appointed individuals.
- Three associated personal identifiers.
- Corporate identifiers and registration references.
- Four position relationships.
- Two representation relationships.
- Meeting, authorisation, expiration and publication dates.

**Missed or incomplete information**

- Appointment expiration is not represented through a separate relationship end-date attribute.
- Generic roles included in signature-authorisation clauses may remain as raw role mentions.

**Quality assessment**

The selected appointment and representation facts were recovered.

Generic extracted role mentions must not automatically be interpreted as additional appointments.

**Recommended improvement**

Introduce explicit temporal attributes and contextual distinction between appointments and signature permissions.

---

### 9.3 doc_03.xls — Financial Statements

| Property | Result |
|---|---:|
| Raw mentions | 39 |
| Raw relationships | 0 |
| Processing status | Success |

**Expected information**

- Financial statement periods.
- Balance-sheet values.
- Income statement values.
- Cash-flow figures.
- Financial percentage changes.

**Correctly recovered observations**

- Sixteen date mentions.
- Twenty-three percentage mentions.
- Structured HTML tables.
- Table-cell source locations.

**Missed or incomplete information**

- Monetary financial values.
- Asset and liability amounts.
- Net profit amounts.
- Negative percentage values expressed using parentheses.
- Reliable association with the reporting organisation.

**Quality assessment**

Content-based detection correctly identified the document as HTML.

Structural extraction succeeded, but semantic financial amount extraction was substantially incomplete.

**Recommended improvement**

Introduce financial table header interpretation, monetary unit propagation, accounting-style negative-value recognition and explicit financial statement schemas.

---

### 9.4 doc_04.pdf — Material Information Amendment, Group A

| Property | Result |
|---|---:|
| Raw mentions | 4 |
| Raw relationships | 0 |
| Processing status | Success |

**Correctly recovered observations**

- Principal disclosure issuer.
- Three date mentions.

**Missed or incomplete information**

- Organisations referenced in the financial explanation.
- Registered capital values.
- Dividend-income adjustment context.
- Relationship to the preceding disclosure.

**Quality assessment**

The principal issuer was identified, but the financial explanation remained unstructured.

**Recommended improvement**

Add disclosure-reference extraction and domain-specific financial event relationships.

---

### 9.5 doc_05.txt — Corporate Board Appointments

| Property | Result |
|---|---:|
| Raw mentions | 18 |
| Raw relationships | 9 |
| Processing status | Success |

**Correctly recovered observations**

- Principal company.
- Three named individuals.
- Three associated personal identifiers.
- Four position relationships.
- Corporate identifiers and registration mentions.
- Two dates.

**Missed or incomplete information**

The two-year appointment duration was not represented as a structured temporal attribute.

**Quality assessment**

Selected board appointment and identity association facts were successfully extracted.

**Recommended improvement**

Introduce relationship duration and validity-period representations.

---

### 9.6 doc_06.pdf — CEO Appointment

| Property | Result |
|---|---:|
| Raw mentions | 9 |
| Raw relationships | 2 |
| Processing status | Success |

**Correctly recovered observations**

- Reporting organisation.
- Appointed executive.
- Associated personal identifier.
- Meeting date.
- Executive position relationship.

**Quality assessment**

Context-aware table extraction recovered the principal appointment facts despite Persian PDF reading-order difficulties.

Educational qualifications were outside the primary extraction scope.

**Recommended improvement**

Expand layout-aware evaluation across additional executive appointment structures.

---

### 9.7 doc_07.txt — Auditor Appointments

| Property | Result |
|---|---:|
| Raw mentions | 16 |
| Raw relationships | 5 |
| Processing status | Success |

**Correctly recovered observations**

- Principal brokerage organisation.
- Two auditing organisations.
- Corporate identifiers.
- Two auditing relationships.
- Designated newspaper mention.
- Regulatory and registration organisations.
- Relevant dates.

**Missed or incomplete information**

- Newspaper designation relationship.
- Auditor appointment duration.

**Quality assessment**

The principal auditor appointments and organisation identity were recovered.

**Recommended improvement**

Introduce additional appointment categories and temporal relationship attributes.

---

### 9.8 doc_08.pdf — Capital Increase Disclosure

| Property | Result |
|---|---:|
| Raw mentions | 0 |
| Raw relationships | 0 |
| Processing status | Partial |

**Expected information**

- Corporate identity.
- Financial amounts.
- Dates.
- Capital-increase details.

**Observed result**

No usable text was extracted.

The current parser does not implement OCR.

**Quality assessment**

The document was not successfully processed at the semantic level.

Its existence and incomplete status were preserved in the manifest and relational database.

**Recommended improvement**

Add a local OCR processing branch and independently validate OCR output against the source document.

---

### 9.9 doc_09.pdf — Board and Representative Changes

| Property | Result |
|---|---:|
| Raw mentions | 34 |
| Raw relationships | 28 |
| Processing status | Success |

**Correctly recovered observations**

- Seven current representative names.
- Seven associated personal identifiers.
- Seven represented organisations.
- Seven corresponding corporate identifiers.
- Principal reporting company.
- Seven position relationships.
- Seven representation relationships.
- Two document dates.

**Missed or incomplete information**

- Explicit distinction between previous and newly appointed representatives.
- Reliable assignment of document dates to individual board relationships.

**Quality assessment**

The current representative rows were recovered, but the temporal relationship model remains incomplete.

**Recommended improvement**

Introduce role-transition events and explicit document-date association rules.

---

### 9.10 doc_10.txt — Brokerage Auditor Changes

| Property | Result |
|---|---:|
| Raw mentions | 14 |
| Raw relationships | 5 |
| Processing status | Success |

**Correctly recovered observations**

- Principal brokerage.
- Primary auditing organisation.
- Individual alternate auditor.
- Corporate and personal identifiers.
- Auditor relationships.
- Three dates.

**Missed or incomplete information**

- Newspaper designation as a structured relationship.
- Appointment duration.

**Quality assessment**

Principal identity and auditing facts were recovered.

Identifier-based resolution associated the brokerage with its alternative organisation names.

**Recommended improvement**

Expand auditing relationship attributes and distinguish historical appointment validity.

---

### 9.11 doc_11.txt — Registered Capital Increase

| Property | Result |
|---|---:|
| Raw mentions | 13 |
| Raw relationships | 2 |
| Processing status | Success |

**Correctly recovered observations**

- Corporate identity.
- Original registered capital amount.
- Increased capital amount.
- Share count.
- Nominal share value.

**Missed or incomplete information**

- Selected short-year authorisation date.
- Structured capital-increase event.
- Retained-earnings financing attribute.

**Quality assessment**

Important financial values were recovered as separate observations.

The date extractor does not cover every short-year date pattern.

**Recommended improvement**

Introduce additional date patterns and a structured capital-increase event representation.

---

### 9.12 doc_12.pdf — Material Information Amendment, Group B

| Property | Result |
|---|---:|
| Raw mentions | 4 |
| Raw relationships | 0 |
| Processing status | Success |

**Correctly recovered observations**

- Reporting company.
- Three date mentions.

**Missed or incomplete information**

- Organisations referenced in the dividend-income explanation.
- Related financial context.
- Cross-disclosure relationship.

**Quality assessment**

The disclosure issuer was recognized, but the financial explanation was not converted into structured relationships.

**Recommended improvement**

Expand contextual extraction for linked corporate disclosures.

---

### 9.13 doc_13.pdf — Annual General Meeting Invitation

| Property | Result |
|---|---:|
| Raw mentions | 7 |
| Raw relationships | 0 |
| Processing status | Success |

**Correctly recovered observations**

- Four date mentions.

**Incorrect extraction**

A corporate national identifier was classified as a registration number.

**Missed or incomplete information**

- Principal company name.
- Correctly classified corporate identifier.

**Quality assessment**

Date extraction succeeded, but corporate identity extraction was incomplete.

No appointment relationship was inferred from the meeting agenda.

This conservative behavior is appropriate because an invitation does not establish that a proposed appointment has occurred.

**Recommended improvement**

Introduce layout-aware label-to-value association and identifier-specific validation.

---

### 9.14 doc_14.pdf — Historical Board Representative Changes

| Property | Result |
|---|---:|
| Raw mentions | 15 |
| Raw relationships | 4 |
| Processing status | Success |

**Correctly recovered observations**

- Principal reporting company.
- One newly appointed representative.
- Associated personal identifier.
- Associated represented organisation.
- Corporate identifier.
- Position and representation relationships.
- Two dates.

**Missed or incomplete information**

- Six additional organisational rows.
- Complete corporate identity associations for historical rows.
- Systematic recovery of previous representative names.

**Quality assessment**

The extractor recovered the row matching its current identifier-based contextual assumptions.

Further historical and corporate information remained unresolved.

**Recommended improvement**

Support corporate board-row extraction independently of newly appointed person identifiers.

---

### 9.15 doc_15.pdf — Extraordinary General Meeting Decisions

| Property | Result |
|---|---:|
| Raw mentions | 34 |
| Raw relationships | 0 |
| Processing status | Success |

**Correctly recovered observations**

- Six shareholder organisation names.
- Selected share counts.
- Selected ownership percentages.
- Meeting-related dates.
- Some capital-increase information.

**Incorrect extraction**

A large share-count value was incorrectly classified as a percentage in addition to its valid share-count classification.

**Missed or incomplete information**

- Principal reporting company.
- Four meeting officials and their personal identifiers.
- Explicit shareholder relationships.
- Complete financial event attributes.
- Additional monetary values.

Some financial values also require locale-aware numeric and monetary unit interpretation.

**Quality assessment**

Shareholder table extraction partially succeeded.

Cross-line percentage matching and incomplete financial and personal entity extraction remain important weaknesses.

**Recommended improvement**

Apply context-specific numerical validation, shareholder relationship modeling and improved entity boundary recognition.

---

### 9.16 doc_16.pdf — CEO Appointment

| Property | Result |
|---|---:|
| Raw mentions | 9 |
| Raw relationships | 2 |
| Processing status | Success |

**Correctly recovered observations**

- Principal reporting company.
- Appointed executive.
- Associated personal identifier.
- Meeting date.
- Executive position relationship.

**Quality assessment**

Split-table context and Persian reading-order interpretation recovered the principal appointment facts.

**Recommended improvement**

Validate the same mechanism against additional unseen PDF appointment layouts.

---

### 9.17 doc_17.pdf — Registered Capital Increase

| Property | Result |
|---|---:|
| Raw mentions | 7 |
| Raw relationships | 0 |
| Processing status | Success |

**Correctly recovered observations**

- Reporting company.
- Previous registered capital.
- Increased registered capital.
- Retained-earnings contribution.
- Three relevant dates.

**Missed or incomplete information**

The financial values remain separate raw mentions rather than a complete capital-increase event.

**Quality assessment**

The reversed-amount extraction mechanism recovered financial values missed by the initial extraction engine.

**Recommended improvement**

Associate related financial amounts, dates and company identities through a structured event model.

---

### 9.18 doc_18.txt — Auditor Appointments

| Property | Result |
|---|---:|
| Raw mentions | 16 |
| Raw relationships | 5 |
| Processing status | Success |

**Correctly recovered observations**

- Principal company.
- Primary and alternate auditing organisations.
- Corporate identifiers.
- Two auditing relationships.
- Four dates.

**Incorrect extraction**

The newspaper organisation name includes additional descriptive Persian words.

The extracted entity boundary is longer than the intended organisation name.

**Quality assessment**

The principal auditor relationships are supported by the source.

The newspaper entity boundary remains incorrect.

**Recommended improvement**

Expand organisation-boundary expressions to support joined and separated Persian legal-language forms.

---

### 9.19 doc_19.txt — Board Appointments

| Property | Result |
|---|---:|
| Raw mentions | 37 |
| Raw relationships | 17 |
| Processing status | Success |

**Correctly recovered observations**

- Five individuals.
- Five associated personal identifiers.
- Five represented organisations.
- Six position relationships.
- Five representation relationships.
- Corporate identity information.
- Relevant dates.

**Quality assessment**

The document provides selected evidence supporting cross-document personal identity resolution.

A person identified in this document was subsequently associated with a historical observation from another corporate document.

**Recommended improvement**

Retain distinct temporal attributes and further validate cross-document identity associations.

---

### 9.20 doc_20.txt — Historical Board Appointments

| Property | Result |
|---|---:|
| Raw mentions | 35 |
| Raw relationships | 22 |
| Processing status | Success |

**Correctly recovered observations**

- Five individuals.
- Five associated personal identifiers.
- Six corporate identifier mentions.
- Six position relationships.
- Five representation relationships.
- Three relevant dates.

**Quality assessment**

Additional corporate identifier terminology supported recovery of identifier associations missed by earlier extraction rules.

Together with doc_19.txt, the document provides selected evidence for cross-company personal identity resolution.

**Recommended improvement**

Expand historical appointment modeling and independently validate temporal relationship interpretation.

---

## 10. Aggregate Entity Extraction Analysis

### 10.1 Entity Category Distribution

| Entity Category | Raw Mentions |
|---|---:|
| Organisations | 72 |
| People | 27 |
| Dates | 68 |
| Financial amounts | 11 |
| Corporate national identifiers | 31 |
| Personal national codes | 27 |
| Registration numbers | 12 |
| Organisational roles | 66 |
| Percentages | 35 |
| Share counts | 10 |
| Total | 359 |

### 10.2 Extraction Interpretation

The recorded distribution demonstrates the range of supported information categories.

A high category count does not necessarily imply high precision.

A low category count does not necessarily imply that the corresponding information is uncommon in the corpus.

For example, financial amount extraction produced relatively few mentions despite the presence of complex financial statements.

This indicates an important coverage limitation.

### 10.3 Development Progression

| Extraction Stage | Raw Mentions |
|---|---:|
| Initial scalar extraction | 188 |
| Context-aware extraction | 279 |
| Named entity extraction | 354 |
| Refined extraction | 359 |

The progression reflects expanded extraction behavior.

Without independent annotations, changes in mention counts cannot be interpreted as measured improvements in precision or recall.

---

## 11. Selected Fact Recovery Checks

The original qualitative review documented selected person and representative recognition examples.

| Document | Expected Individuals or Representatives | Recovered |
|---|---:|---:|
| doc_02.txt | 3 | 3 |
| doc_05.txt | 3 | 3 |
| doc_09.pdf | 7 | 7 |
| doc_15.pdf | 4 | 0 |
| doc_19.txt | 5 | 5 |
| doc_20.txt | 5 | 5 |
| Selected total | 27 | 23 |

### Interpretation

The selected comparisons contain 23 recovered observations out of 27 expected observations.

These examples were selected during qualitative investigation.

They are not a randomly sampled or exhaustively annotated corpus-level evaluation.

Therefore, their ratio must not be presented as the system's overall person recognition recall.

The examples demonstrate both successful recognition behavior and an important failure case involving meeting officials.

---

## 12. Verified Extraction Error Register

### 12.1 Error Register Overview

| Error ID | Document | Error Type | Historical Status |
|---|---|---|---|
| EXT-001 | doc_15.pdf | Numerical category misclassification | Unresolved |
| EXT-002 | doc_13.pdf | Identifier category misclassification | Unresolved |
| EXT-003 | doc_18.txt | Incorrect organisation boundary | Unresolved |

These are three specifically documented incorrect-extraction examples.

They do not represent the total number of errors in the corpus.

---

### EXT-001 — Share Count Misclassified as Percentage

**Document**

`doc_15.pdf`

**Historical audit reference**

`E019`

**Actual behavior**

A valid share-count value was additionally extracted as a percentage.

**Expected behavior**

The value should be classified as a share count according to its table context.

**Root cause**

PDF reading-order inconsistencies placed a percentage symbol adjacent to a share-count value.

The percentage pattern did not sufficiently validate the category-specific numerical range or surrounding table context.

**Impact**

- Incorrect additional scalar observation.
- Potentially misleading numerical analytics.
- Reduced reliability of financial information extraction.

**Recommended remediation**

1. Improve structured table-cell interpretation.
2. Validate ownership percentages using category-specific ranges.
3. Preserve the distinction between ownership percentages and financial percentage changes.
4. Prevent cross-cell or cross-line associations without supporting context.
5. Introduce a synthetic regression fixture.

**Historical status**

Unresolved in the evaluated implementation.

---

### EXT-002 — National Identifier Misclassified as Registration Number

**Document**

`doc_13.pdf`

**Historical audit reference**

`E005`

**Actual behavior**

```text
Extracted type: registration_number
```

**Expected behavior**

```text
Expected type: national_id
```

The underlying identifier is intentionally omitted.

**Root cause**

PDF extraction returned labels and values in an inconsistent reading order.

The registration-number pattern incorrectly associated the numeric value with the preceding label.

**Impact**

- Incorrect identifier category.
- Reduced corporate identity resolution reliability.
- Missing correctly typed corporate identity evidence.

**Recommended remediation**

1. Associate values with spatially corresponding labels.
2. Introduce identifier-specific structural validation.
3. Expand context-aware extraction.
4. Investigate conflicting identifier classifications.
5. Add a regression fixture representing reversed PDF labels.

**Historical status**

Unresolved in the evaluated implementation.

---

### EXT-003 — Incorrect Organisation Boundary

**Document**

`doc_18.txt`

**Actual behavior**

The extracted newspaper organisation name contains additional descriptive Persian words.

**Expected behavior**

Only the source-supported newspaper name should be retained as the organisation entity.

**Root cause**

The organisation-boundary pattern does not comprehensively handle joined and separated Persian legal-language expressions.

**Impact**

- Incorrect organisation name.
- Potentially incorrect canonical organisation identity.
- Reduced alias matching quality.

**Recommended remediation**

1. Expand boundary patterns.
2. Support joined and separated Persian terminology.
3. Investigate optional legal-language descriptors.
4. Validate entity boundaries using synthetic examples.
5. Introduce targeted regression tests.

**Historical status**

Unresolved in the evaluated implementation.

---

## 13. Relationship Extraction Evaluation

### 13.1 Raw Relationship Distribution

| Relationship Category | Count |
|---|---:|
| has_national_id | 31 |
| has_national_code | 27 |
| holds_position | 31 |
| represents | 20 |
| audits | 5 |
| Total | 114 |

### 13.2 Relationship Categories

```text
Raw relationships = 114

Identifier associations = 31 + 27 = 58

Organisational analytical relationships =
    31 + 20 + 5 = 56
```

Identifier associations support entity resolution.

The identifier links remain available within raw evidence storage rather than being represented as ordinary organisation-to-organisation or person-to-organisation relationships.

### 13.3 Relationship Semantics

The system distinguishes between:

- Organisational positions.
- Representation relationships.
- Auditing relationships.
- Corporate identifier associations.
- Personal identifier associations.

These categories must not be interpreted as interchangeable.

Representation does not necessarily establish employment.

Historical observations do not necessarily establish an active current position.

### 13.4 Missing Relationship Coverage

The current implementation does not comprehensively represent:

- Financial transactions.
- Financing arrangements.
- Bond service-provider structures.
- Shareholder relationships.
- Ownership transitions.
- Historical role changes.
- Appointment durations.
- Disclosure-reference relationships.

---

## 14. Entity Resolution Evaluation

### 14.1 Corporate Alias Resolution

The historical review verified that three different organisation-name representations were associated with one canonical organisation using a shared corporate identifier.

```mermaid
flowchart TD
    A["Organisation alias A"] --> D["Canonical organisation"]
    B["Organisation alias B"] --> D
    C["Organisation alias C"] --> D
```

The original identity and aliases are not reproduced in this report.

### 14.2 Verification

The alias associations were inspected using SQLite queries.

The selected example demonstrates the intended identifier-first resolution behavior.

It does not establish that every organisation association in the corpus is correct.

### 14.3 Cross-Document Personal Resolution

The original evaluation identified the same personal identity across two separate documents using a shared personal identifier.

Distinct organisational position observations were retained.

```mermaid
flowchart TD
    A["Document A person mention"] --> C["Canonical person"]
    B["Document B person mention"] --> C
    C --> D["Company A position"]
    C --> E["Company B position"]
```

This representation preserves separate source observations rather than assuming a single current organisational role.

### 14.4 Recorded Resolution Results

| Metric | Count |
|---|---:|
| Canonical entities | 66 |
| Organisations | 42 |
| People | 24 |
| Entity aliases | 73 |
| Resolution warnings | 0 |

### 14.5 Resolution Quality Boundaries

A zero-warning result does not prove that all entity associations are correct.

Known risks include:

- Incorrect identifier extraction.
- Ambiguous organisation names.
- Missing identifiers.
- Heuristic organisation-name matching.
- Incomplete historical context.

An independently annotated entity resolution dataset is required for quantitative resolution accuracy measurement.

---

## 15. SQL Analytics Verification

### 15.1 Multi-Organisation Query

The broader analytical query identifies people connected to more than one organisation through position or representation relationships.

```text
Recorded result: 17 canonical people
```

Implementation:

[multi_organisation_people.sql](queries/multi_organisation_people.sql)

### 15.2 Multiple Company Positions Query

The more restrictive query identifies people holding recorded positions in more than one distinct company.

```text
Recorded result: 1 canonical person
```

Implementation:

[multiple_board_positions.sql](queries/multiple_board_positions.sql)

### 15.3 Analytical Distinction

| Query | Relationship Categories |
|---|---|
| Multi-organisation connections | holds_position, represents |
| Multiple company positions | holds_position |

### 15.4 Verification Boundaries

The query results demonstrate the behavior of SQL analytics over the generated canonical relationships.

They do not independently establish that every underlying extracted relationship is semantically correct.

Neither query should be interpreted as proof of simultaneous current employment.

---

## 16. Relational Database Validation

### 16.1 Database Record Counts

| Table | Recorded Rows |
|---|---:|
| documents | 20 |
| canonical_entities | 66 |
| organisations | 42 |
| people | 24 |
| aliases | 73 |
| raw_mentions | 359 |
| raw_relationships | 114 |
| relationships | 56 |
| relationship_evidence | 56 |
| resolution_warnings | 0 |

### 16.2 Integrity Verification

| Validation Check | Recorded Result |
|---|---|
| SQLite integrity check | ok |
| Foreign key violations | 0 |
| Raw mention preservation | Passed in recorded tests |
| Raw relationship preservation | Passed in recorded tests |
| Canonical identifier uniqueness | Verified in recorded tests |
| Relationship evidence preservation | Passed in recorded tests |
| Logical database reconstruction | Passed in recorded tests |

### 16.3 SQLite Integrity Commands

The following commands can be used to inspect relational integrity:

```sql
PRAGMA integrity_check;
```

```sql
PRAGMA foreign_key_check;
```

For a valid reference database, the recorded integrity output was:

```text
integrity_check: ok

foreign_key_check:
No violating rows
```

### 16.4 Automated Reconstruction

The database is reconstructed from manifest-associated raw JSON artifacts.

The current implementation creates a temporary database and validates it before replacing the previous successful database.

### 16.5 Repeated Execution Verification

The historical report records:

- Identical database record counts across two consecutive full pipeline executions.
- Identical logical database contents in the automated rebuild test.

Logical reproducibility does not necessarily imply byte-for-byte identical SQLite database files across different environments.

### 16.6 Semantic Validation Boundary

Database integrity ensures consistency of implemented relational constraints.

It does not establish the factual correctness of every entity or relationship.

---

## 17. Automated Software Testing

### 17.1 Recorded Final Test Results

| Test Category | Passing Cases |
|---|---:|
| Document parsing | 36 |
| Persian normalization | 28 |
| Information extraction | 20 |
| Raw JSON storage | 12 |
| Database integration | 24 |
| Total | 120 |

### 17.2 Recorded Test Execution

```text
120 passed in 11.19s
```

The historical JUnit report recorded no failed, skipped or errored tests.

The result belongs to the recorded test execution and must not be interpreted as a fresh verification of every subsequent code revision.

### 17.3 Automated Test Coverage

| Test File | Validation Scope |
|---|---|
| test_parsers.py | Document parsing and source preservation |
| test_normalization.py | Persian normalization and offset mapping |
| test_extraction.py | Selected entity and relationship extraction behavior |
| test_json_store.py | JSON consistency and evidence persistence |
| test_database.py | Identity resolution, SQL queries and relational integrity |

### 17.4 Component Verification

Document parsing checks investigate:

- Format detection.
- Text extraction.
- Table handling.
- Source metadata.
- Document failure handling.

Normalization checks investigate:

- Persian and Arabic character variants.
- Numeric conversion.
- Unicode normalization.
- Whitespace processing.
- Original source-span recovery.

Extraction checks investigate:

- Scalar information recognition.
- Selected contextual interpretation.
- Person and organisation recognition.
- Relationship construction.
- Selected refinement rules.

### 17.5 Integration Verification

Integration tests investigate:

- Raw evidence preservation.
- Manifest-driven persistence.
- Canonical identity construction.
- Alias resolution.
- Cross-document personal identity resolution.
- Relationship evidence mapping.
- SQL query outputs.
- Relational integrity.
- Logical reconstruction.

### 17.6 Verification Commands

Run the complete test suite:

```bash
python -m pytest tests/ -q
```

Run individual test modules:

```bash
python -m pytest tests/test_parsers.py -v
python -m pytest tests/test_normalization.py -v
python -m pytest tests/test_extraction.py -v
python -m pytest tests/test_json_store.py -v
python -m pytest tests/test_database.py -v
```

Generate a JUnit XML report:

```bash
python -m pytest tests/ -q --junitxml=outputs/reports/final_tests.xml
```

Some historical tests require specific authorized corpus documents or their generated artifacts.

### 17.7 Software Test Pass Rate

```text
Recorded Test Pass Rate =
    Passing Test Cases / Total Executed Test Cases

Recorded Test Pass Rate = 120 / 120 = 100%
```

A 100% recorded software test pass rate must not be presented as 100% information extraction accuracy.

---

## 18. Reproducibility Validation

### 18.1 Deterministic Components

The architecture supports reproducible logical processing through:

- Stable input discovery order.
- Explicit extraction patterns.
- Deterministic text normalization.
- Deterministic mention identifiers.
- Deterministic canonical identity construction.
- Manifest-driven database reconstruction.
- Stable serialization and ordering within supported components.

### 18.2 Reproducibility Matrix

| Verification Target | Status |
|---|---|
| Document parsing behavior | Tested on reference corpus |
| Persian normalization behavior | Recorded passing tests |
| Source offset recovery | Recorded passing tests |
| Raw JSON serialization | Recorded passing tests |
| Raw artifact reconstruction | Available |
| Relational database reconstruction | Recorded passing tests |
| Query result consistency | Recorded verification |
| Cross-platform bitwise reproducibility | Not established |
| Unseen-corpus extraction accuracy | Not established |

### 18.3 Verification Commands

Run the complete processing pipeline:

```bash
python run.py corpus/
```

Run raw extraction independently:

```bash
python scripts/export_raw.py corpus/
```

Generate diagnostic extraction audits:

```bash
python scripts/audit_extractions.py
```

These operations require suitable authorized input data.

Reproducing historical reference results requires access to the corresponding historical corpus or raw extraction artifacts.

---

## 19. Information Extraction Metrics

### 19.1 Precision

An annotated reference dataset is required to distinguish correct extracted observations from incorrect observations.

```text
Precision = TP / (TP + FP)
```

Where:

- TP = Correct extracted observations.
- FP = Incorrect extracted observations.

### 19.2 Recall

```text
Recall = TP / (TP + FN)
```

Where:

- FN = Relevant reference observations missed by the extractor.

### 19.3 F1-Score

```text
F1 = 2 * Precision * Recall
     / (Precision + Recall)
```

### 19.4 Current Evaluation Status

| Metric | Status |
|---|---|
| Processing completion rate | Recorded |
| Raw extraction counts | Recorded |
| Selected fact recovery | Qualitatively reviewed |
| Software test pass rate | Recorded |
| Database integrity | Recorded |
| Corpus-wide entity precision | Not established |
| Corpus-wide entity recall | Not established |
| Corpus-wide entity F1-score | Not established |
| Relationship extraction F1-score | Not established |
| Canonical identity resolution accuracy | Not established |

The formulas define the relevant future evaluation measurements.

They are not claimed as measured results for the current corpus.

---

## 20. Failure Mode Analysis

### 20.1 Principal Failure Modes

| Failure Mode | Cause or Context | Potential Impact |
|---|---|---|
| No extractable PDF text | Image-based document | Missing document information |
| Reversed Persian text | PDF visual reading order | Incorrect semantic interpretation |
| Misaligned table labels | Complex document layout | Incorrect category assignment |
| Ambiguous numeric values | Missing structural context | Incorrect scalar classification |
| Incomplete financial extraction | Limited financial schemas | Missing financial observations |
| Overextended entity boundaries | Incomplete linguistic rules | Incorrect organisation names |
| Missing personal identifiers | Incomplete source evidence | Unresolved person identities |
| Ambiguous organisation names | Name-based fallback | Incorrect canonical merges |
| Incomplete dates | Unsupported or ambiguous patterns | Missing temporal information |

### 20.2 Root Cause Groups

```mermaid
flowchart TD
    A["Extraction quality limitations"] --> B["Source format limitations"]
    A --> C["Language and layout limitations"]
    A --> D["Domain interpretation limitations"]
    A --> E["Identity resolution limitations"]
    B --> F["OCR requirements"]
    C --> G["Reading order and entity boundaries"]
    D --> H["Financial and temporal modeling"]
    E --> I["Identifier and name ambiguity"]
```

### 20.3 Error Propagation

Errors in early processing stages may influence subsequent structured outputs.

```mermaid
flowchart TD
    A["Incorrect source interpretation"] --> B["Incorrect entity observation"]
    B --> C["Incorrect relationship association"]
    C --> D["Incorrect canonical resolution"]
    D --> E["Potentially misleading analytical result"]
```

Evidence preservation enables investigation of such error paths.

It does not automatically prevent them.

---

## 21. Risk Register

The following priorities represent retrospective engineering recommendations based on documented limitations.

They are not measured risk probabilities.

| Risk ID | Risk | Impact | Recommended Priority |
|---|---|---|---|
| RISK-001 | Image-only PDF information loss | High | P1 |
| RISK-002 | Incorrect identifier classification | High | P1 |
| RISK-003 | Incorrect entity resolution | High | P1 |
| RISK-004 | Incomplete financial amount extraction | High | P1 |
| RISK-005 | Incorrect numerical category | High | P1 |
| RISK-006 | Incomplete temporal relationship modeling | Medium | P2 |
| RISK-007 | Incorrect organisation boundaries | Medium | P2 |
| RISK-008 | Missing financing and shareholding relationships | High | P2 |
| RISK-009 | Unsupported date representations | Medium | P2 |
| RISK-010 | Lack of independent extraction annotations | High | P1 |
| RISK-011 | Sensitive data exposure | High | P1 |
| RISK-012 | Unverified behavior on large document collections | Medium | P3 |

### Priority Definitions

| Priority | Meaning |
|---|---|
| P1 | Important for reliability, evaluation or safe data handling |
| P2 | Important for extraction coverage and semantic representation |
| P3 | Broader scalability and operational improvement |

---

## 22. Improvement and Regression Plan

### 22.1 PDF and OCR Improvements

- Introduce local OCR support.
- Validate scanned document processing.
- Retain OCR-derived text separately from original PDF text.
- Improve spatial block and table association.
- Investigate mixed-direction document layouts.

### 22.2 Numerical Extraction Improvements

- Add category-specific numeric validation.
- Recognize negative accounting values.
- Standardize monetary units.
- Distinguish shares from percentages.
- Preserve contextual financial table headers.

### 22.3 Identifier Improvements

- Improve label-to-value association.
- Introduce appropriate identifier checksum validation.
- Identify conflicting category classifications.
- Preserve unsupported or ambiguous identifiers as unresolved observations.

### 22.4 Named Entity Improvements

- Improve organisation-boundary expressions.
- Expand recognition of administrative role terminology.
- Investigate unfamiliar document structures.
- Add synthetic examples for observed boundary errors.

### 22.5 Relationship Improvements

- Introduce structured capital-increase events.
- Add shareholder relationships.
- Expand financing relationships.
- Distinguish historical and current appointments.
- Preserve appointment duration and end dates.
- Investigate cross-disclosure relationships.

### 22.6 Evaluation Improvements

- Produce an independently annotated reference corpus.
- Separate development examples from held-out evaluation examples.
- Measure entity-level precision, recall and F1-score.
- Measure relationship extraction quality.
- Evaluate identity resolution independently.
- Add synthetic regression fixtures.
- Investigate larger and more heterogeneous document collections.

### 22.7 Proposed Regression Cases

| Regression ID | Target Behavior |
|---|---|
| REG-001 | A share count must not be incorrectly classified as an ownership percentage |
| REG-002 | Corporate national identifiers must use the correct entity category |
| REG-003 | Newspaper organisation boundaries must exclude descriptive legal terms |
| REG-004 | Image-only PDFs must retain explicit incomplete status |
| REG-005 | Missing identifiers must not cause unsupported personal identity merging |
| REG-006 | Historical appointments must remain distinguishable |
| REG-007 | Financial tables must preserve monetary unit context |
| REG-008 | Repeated database reconstruction must preserve logical contents |

These regression cases are proposed improvements.

They should not be interpreted as an assertion that every corresponding regression test has already been implemented.

---

## 23. Privacy and Evidence Handling

The evaluated document intelligence workflow preserves source evidence to support traceability.

However, original documents and generated artifacts may contain sensitive information.

Responsible handling requires consideration of:

- Original source documents.
- Personal identifiers.
- Corporate identifiers.
- Financial values.
- Entity relationship graphs.
- Raw JSON artifacts.
- Structured SQLite databases.
- Diagnostic reports.
- Test fixtures.

Source evidence preservation does not imply permission to redistribute that evidence.

Public quality reports should preserve technical findings without unnecessarily reproducing identifying or confidential source values.

Local execution and read-only analytical access are useful architectural controls, but they do not establish anonymization, encryption or comprehensive access control.

---

## 24. Overall Engineering Assessment

### 24.1 Established Capabilities

| Area | Evaluation Outcome |
|---|---|
| Multi-format document parsing | Demonstrated on reference corpus |
| Persian text normalization | Verified through recorded tests |
| Source evidence preservation | Verified through selected tests |
| Rule-based entity extraction | Demonstrated with known errors |
| Relationship extraction | Implemented for supported categories |
| Identifier-first entity resolution | Demonstrated through selected examples |
| Relational database construction | Verified in recorded tests |
| SQL analytics | Demonstrated |
| Logical database reconstruction | Verified in recorded tests |
| Interactive analytics | Implemented |

### 24.2 Principal Limitations

The major remaining technical limitations concern:

- OCR.
- Complex financial tables.
- Persian PDF reading order.
- Entity boundary recognition.
- Identifier classification.
- Historical relationship interpretation.
- Financial event modeling.
- Independent extraction evaluation.

### 24.3 Engineering Conclusion

Persian Document Intelligence provides a functional local framework for heterogeneous Persian document processing, evidence-oriented information extraction, canonical identity resolution and relational analytics.

The architecture demonstrates successful processing of supported document formats and selected source-backed extraction scenarios.

It also preserves explicit evidence of incomplete processing and known extraction errors.

The system should currently be interpreted as an evidence-preserving document intelligence prototype rather than a production-grade financial intelligence system.

Further evaluation and development are required before broad semantic correctness, production scalability or quantitative extraction accuracy can be established.

---

## 25. Related Engineering Documentation

| Document | Purpose |
|---|---|
| [README.md](README.md) | System overview, architecture and usage |
| [UNDERSTANDING.md](UNDERSTANDING.md) | Data understanding and engineering requirements |
| [DECISIONS.md](DECISIONS.md) | Architecture Decision Records |
| [tests/](tests/) | Automated software verification |
| [queries/](queries/) | SQL analytical queries |
| [src/pdi/](src/pdi/) | Core document intelligence implementation |

---

**Persian Document Intelligence (PDI)**

*Engineering Validation · Data Integrity · Evidence Preservation · Transparent Error Analysis*
