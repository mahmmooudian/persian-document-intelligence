# Extraction Quality Assessment

## 1. Evaluation Overview

**Project:** Persian Document Intelligence

**Evaluation date:** December 4, 2026

**Evaluated implementation:** Git commit `abde7de`

**Dataset:** 20 Persian corporate, legal, and financial documents.

**Evaluation approach:** Document-level review of extracted text, table content, entity mentions, relationships, source evidence, and selected canonical identities.

The evaluation uses the generated audit reports and observations from the original corpus inspection. AI assistance was used to compare extraction results and identify potential errors.

This report distinguishes successful technical execution from semantic extraction quality. It does not claim that every extracted mention is correct or that every relevant source fact has been recovered.

## 2. Evaluation Methodology

The following information categories were considered:

- Organisations
- People
- Dates
- Financial amounts
- National identifiers
- Registration numbers
- Organisational roles
- Percentages
- Share counts
- Relationships

The evaluation distinguishes between:

- **Correct extraction:** A source-supported value extracted with an appropriate information type.
- **Incorrect extraction:** A value assigned an incorrect type, boundary, or semantic interpretation.
- **Missed extraction:** Relevant information present in the source but absent from the extracted results.
- **Unresolved information:** Extracted information that cannot confidently be associated with a specific entity or relationship.

Repeated mentions are retained in the raw extraction layer. They are not automatically treated as duplicate errors.

The current review is qualitative and includes selected verified examples. A fully annotated independent gold-standard dataset has not been completed.

Consequently, corpus-wide precision, recall, and F1-score are not reported.

## 3. Document-Level Evaluation

| Document | Raw mentions | Raw relationships | Processing status |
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
| **Total** | **359** | **114** | **19 successful, 1 partial** |

The processing status indicates whether the document parsing and extraction workflow completed. It does not represent semantic completeness.

## 4. Individual Document Review

### doc_01.docx — Lease Bond Issuance Authorisation

**Expected information**

The document identifies the issuer, financing beneficiary, guarantor, auditor, underwriters, market makers, sales agent, payment agent, bond amount, rental income rate, and supporting share information.

**Correctly extracted**

- شرکت واسط مالی شهریور پنجم
- شرکت گروه پتروشیمی تابان فردا
- شرکت تأمین سرمایه کاردان
- شرکت تأمین سرمایه سپهر
- Bond amount of 25,000,000 million rials.
- Rental income rate of 23 percent.
- Share count of 3,840,245,776.
- Date of 29/11/1403.

**Missed or incomplete**

- بانک تجارت as guarantor.
- موسسه حسابرسی و خدمات مالی حافظ گام.
- The Kardan fixed-income investment fund.
- The underlying share issuer.
- Financing and service-provider relationships.

**Assessment**

Financial and organisational mentions were partially recovered, including values stored in Word tables and text boxes. However, the relationship extractor does not currently support the complete financing structure.

### doc_02.txt — Brokerage Management Changes

**Expected information**

Three appointed individuals, three corresponding national codes, the principal company, two represented organisations, corporate identifiers, appointment roles, and relevant dates.

**Correctly extracted**

- Three named individuals.
- Three personal national codes.
- Corporate identifiers and registration numbers.
- Four position relationships.
- Two representation relationships.
- Meeting, authorisation, expiration, and publication dates.

**Missed or incomplete**

The appointment expiration date is extracted as a date mention but is not represented as a separate end-date field in the structured relationship model.

Generic role mentions in signature-authorisation clauses are retained as raw mentions but should not be interpreted as additional appointments.

**Assessment**

Strong recovery of the principal appointment and representation facts.

### doc_03.xls — Financial Statements

**Expected information**

Financial statement periods, balance-sheet values, income statement values, cash-flow figures, and percentage changes.

**Correctly extracted**

- 16 date mentions.
- 23 percentage mentions.
- The underlying HTML tables and their cell locations.

**Missed or incomplete**

No monetary amount entities were extracted, despite the presence of financial values.

Examples include:

- Total assets: 45,216,804 million rials.
- Total liabilities: 18,944,044 million rials.
- Net profit: 14,844,914 million rials.

Negative percentage values represented with parentheses also require additional handling.

The reporting organisation could not be confidently identified from the available evidence and was therefore not linked to another corporate identity.

**Assessment**

The parser successfully handles HTML content stored with an XLS extension. Semantic financial extraction remains substantially incomplete.

### doc_04.pdf — Material Information Amendment, Group A

**Expected information**

The disclosure issuer, relevant dates, registered capital information, and organisations involved in the dividend-income adjustment.

**Correctly extracted**

- شرکت گروه پتروشیمی تابان فردا.
- Three date mentions.

**Missed or incomplete**

- The organisations associated with the dividend-income explanation.
- Registered capital values.
- The relationship between the disclosure and the preceding announcement.

**Assessment**

The principal issuer was identified, but the financial explanation was not converted into structured facts or relationships.

### doc_05.txt — Corporate Board Appointments

**Expected information**

The company, three individuals, personal national codes, company identifiers, management roles, meeting date, and publication date.

**Correctly extracted**

- نیرو گستران پارمیدا.
- Three named individuals.
- Three personal national codes.
- Four position relationships.
- Corporate identifier and registration number mentions.
- Two dates.

**Missed or incomplete**

The two-year appointment duration is not represented as a structured temporal attribute.

**Assessment**

The main appointments and identity associations were successfully extracted.

### doc_06.pdf — CEO Appointment

**Expected information**

The reporting company, CEO name, national code, appointment date, and management relationship.

**Correctly extracted**

- شرکت پخش دارویی اکسیر.
- محمدمهدی رمضانی پور.
- Personal national code.
- Meeting date of 1403/10/22.
- CEO relationship.

**Assessment**

The context-aware table extractor recovered the central appointment information despite Persian PDF reading-order difficulties.

Educational qualifications were outside the main extraction scope.

### doc_07.txt — Auditor Appointments

**Expected information**

The brokerage company, primary and alternate auditors, their corporate identifiers, the designated newspaper, regulator, registrar, and relevant dates.

**Correctly extracted**

- کارگزاری بورس آثل.
- Two auditing organisations.
- Corporate identifiers.
- Two auditing relationships.
- دنیای اقتصاد.
- Regulatory and registration organisations.
- Relevant dates.

**Missed or incomplete**

The designated-newspaper relationship and auditor appointment duration are not represented as structured relationships.

**Assessment**

The principal auditor appointments and brokerage identity were successfully recovered.

### doc_08.pdf — Capital Increase Disclosure

**Expected information**

Corporate identity, financial values, dates, and capital-increase information.

**Extraction result**

- Zero entity mentions.
- Zero relationships.
- Processing status: partial.

**Reason**

The PDF parser found no extractable text. OCR is not implemented in the current pipeline.

The document remains present in the manifest and database with explicit warnings.

**Assessment**

This document was not successfully processed at the semantic level. Its expected values must be checked directly against the original visual document.

### doc_09.pdf — Board and Representative Changes

**Expected information**

The reporting company, seven current representatives, their personal identifiers, represented organisations, corporate identifiers, roles, meeting dates, and historical representative information.

**Correctly extracted**

- Seven current representative names.
- Seven personal national codes.
- Seven represented organisations.
- Seven corresponding corporate identifiers.
- The principal company.
- Seven position relationships.
- Seven representation relationships.
- Two document dates.

**Missed or incomplete**

The temporal distinction between previous and newly appointed representatives is not explicitly represented in the relationship schema.

The two available document dates were not assigned automatically to the extracted board relationships.

**Assessment**

The current representative rows were recovered successfully, but the historical and temporal model is incomplete.

### doc_10.txt — Brokerage Auditor Changes

**Expected information**

The brokerage company, primary auditing organisation, individual alternate auditor, corresponding identifiers, designated newspaper, and dates.

**Correctly extracted**

- کارگزاری بورس اثل.
- موسسه حسابرسی هشیار ممیز.
- مظفر شفیعی.
- Corporate and personal identifiers.
- Primary and alternate auditor relationships.
- Three dates.

**Missed or incomplete**

Newspaper designation and appointment duration are not structured as relationships.

**Assessment**

The principal identity and auditing facts were recovered. The brokerage identity was subsequently merged with its alternative names using its national identifier.

### doc_11.txt — Registered Capital Increase

**Expected information**

Corporate identity, registration number, meeting and authorisation dates, original capital, increased capital, share count, and nominal share value.

**Correctly extracted**

- سرمایه گذاری آتیه اندیشان مس.
- Original capital of 3,000 billion rials.
- Increased capital of 4,000 billion rials.
- Four billion shares.
- Nominal share value of 1,000 rials.

**Missed or incomplete**

- Authorisation date of 5/12/99.
- Structured capital-increase event linking the amounts to the company.
- The retained-earnings financing attribute.

**Assessment**

Important financial values were recovered, but the date pattern does not cover every short-year date format.

### doc_12.pdf — Material Information Amendment, Group B

**Expected information**

The reporting company, dates, capital information, related organisations, and the previous disclosure reference.

**Correctly extracted**

- شرکت گروه پتروشیمی تابان فردا.
- Three date mentions.

**Missed or incomplete**

The organisations mentioned in the dividend-income explanation and the cross-disclosure relationship were not extracted.

**Assessment**

Similar to doc_04.pdf, the issuer was recognized but the financial explanation remains unstructured.

### doc_13.pdf — Annual General Meeting Invitation

**Expected information**

The brokerage company, national identifier, meeting date, publication date, financial year-end, and meeting agenda.

**Correctly extracted**

- Four date mentions.

**Incorrect extraction**

The corporate national identifier 10101548510 was classified as a registration number.

**Missed or incomplete**

The principal company name and correctly typed corporate identifier were not recovered.

No appointment relationship was inferred from the invitation agenda. This is appropriate because the invitation does not establish that the proposed appointments have occurred.

**Assessment**

Date extraction succeeded, but corporate identity extraction was incomplete and included a classification error.

### doc_14.pdf — Historical Board Representative Changes

**Expected information**

Seven corporate board organisations, their identifiers, previous representatives, the explicitly named new representative, and role information.

**Correctly extracted**

- The reporting company.
- حسین بهادری جهرمی.
- His national code.
- The associated represented organisation and its identifier.
- Position and representation relationships.
- Two document dates.

**Missed or incomplete**

Six additional organisational rows were not recovered as complete identity associations because they lacked a newly appointed representative with a personal identifier.

Previous representative names were not systematically extracted.

**Assessment**

The extractor recovered the row matching its identifier-based assumptions but missed other relevant historical and corporate information.

### doc_15.pdf — Extraordinary General Meeting Decisions

**Expected information**

The reporting company, six shareholder organisations, ownership percentages, share counts, four meeting officials, personal identifiers, and approved capital-increase information.

**Correctly extracted**

- Six shareholder organisation names.
- Share counts including 800,200,000 and 3,199,795,801.
- Ownership percentages of 20.01 and 79.99.
- Meeting-related dates.
- Some capital-increase information.

**Incorrect extraction**

The value 4,000,000,000 was incorrectly extracted as a percentage in addition to its valid share-count extraction.

**Missed or incomplete**

- The principal company name.
- Four meeting officials and their personal identifiers.
- Explicit shareholder relationships.
- Complete financial event attributes and monetary values.

The displayed amount “5.000 میلیارد ریال” also requires locale-aware numeric interpretation before conversion into a standardized monetary value.

**Assessment**

Shareholder table extraction partially succeeded. Cross-line percentage matching and incomplete financial and personal entity recognition remain important weaknesses.

### doc_16.pdf — CEO Appointment

**Expected information**

The reporting company, appointed CEO, national code, appointment date, and CEO relationship.

**Correctly extracted**

- شرکت گروه پتروشیمی تابان فردا.
- امیر قرنلی.
- Personal national code.
- Meeting date of 1403/05/13.
- CEO relationship.

**Assessment**

The principal appointment facts were recovered using split-table context and Persian reading-order interpretation.

### doc_17.pdf — Registered Capital Increase

**Expected information**

The company, previous capital, registered increased capital, retained-earnings contribution, authorisation date, decision date, and registration date.

**Correctly extracted**

- شرکت تأمین سرمایه کاردان.
- Previous capital: 25,000,000 million rials.
- Increased capital: 30,000,000 million rials.
- Retained-earnings contribution: 5,000,000 million rials.
- Three relevant dates.

**Missed or incomplete**

The financial values are retained as separate raw mentions rather than a structured capital-increase event.

**Assessment**

The reversed-amount extraction rule recovered important values that the initial extraction engine had missed.

### doc_18.txt — Auditor Appointments

**Expected information**

The company, primary and alternate auditing organisations, corporate identifiers, relevant dates, designated newspaper, and regulatory organisations.

**Correctly extracted**

- تأمین سرمایه کاردان.
- مؤسسه حسابرسی بیات رایان.
- مؤسسه حسابرسی آزمون پرداز ایران مشهود.
- Corporate identifiers.
- Two auditing relationships.
- Four dates.

**Incorrect extraction**

The newspaper was extracted as:

`دنیای اقتصاد بعنوان روزنامه کثیرالانتشار`

The intended organisation name is:

`دنیای اقتصاد`

**Assessment**

The main auditor relationships are supported by the source. The newspaper entity boundary remains incorrect.

### doc_19.txt — Board Appointments

**Expected information**

The reporting company, five individuals, five personal identifiers, five represented organisations, management roles, and meeting-related dates.

**Correctly extracted**

- Five individuals.
- Five personal national codes.
- Five represented organisations.
- Six position relationships.
- Five representation relationships.
- Corporate identity and relevant dates.

**Assessment**

The document provides strong evidence for cross-document identity resolution.

The person منصور سلطانی is identified as chairman of تأمین سرمایه کاردان on 1398/02/22.

### doc_20.txt — Historical Board Appointments

**Expected information**

The reporting company, five individuals, five personal identifiers, five represented organisations, their corporate identifiers, roles, and dates.

**Correctly extracted**

- Five individuals.
- Five personal national codes.
- Six corporate identifier mentions.
- Six position relationships.
- Five representation relationships.
- Three relevant dates.

**Assessment**

The additional corporate identifier rule recovered identifiers introduced using the expression “شماره ملی”.

The person منصور سلطانی is identified as a board member of سرمایه گذاری آتیه اندیشان مس on 1392/09/05.

This document and doc_19.txt support the required cross-company identity query.

## 5. Verified Incorrect Extraction Examples

### Error 1 — Share Count Incorrectly Classified as Percentage

**Document:** doc_15.pdf

**Audit reference:** E019

**Actual extracted value:** `4000000000 %`

**Expected interpretation:** A total share count of 4,000,000,000.

**Root cause:** The PDF text reading order places a percentage symbol next to a share-count value. The percentage regular expression does not sufficiently validate the numeric range or surrounding table context.

**Status:** Unresolved in the evaluated version.

**Potential improvement:** Prefer structured table-cell interpretation and apply category-specific validation. Ownership percentages should normally be bounded between zero and 100, unlike some financial percentage-change values.

### Error 2 — National Identifier Classified as Registration Number

**Document:** doc_13.pdf

**Audit reference:** E005

**Actual extracted type:** registration_number

**Actual extracted value:** `10101548510`

**Expected type:** national_id

**Root cause:** The PDF parser returns labels and values in an inconsistent order. The registration-number rule associates the value with the wrong preceding label.

**Status:** Unresolved in the evaluated version.

**Potential improvement:** Use layout-aware label-to-value association and identifier-specific structural validation.

### Error 3 — Incorrect Organisation Boundary

**Document:** doc_18.txt

**Actual extracted name:** `دنیای اقتصاد بعنوان روزنامه کثیرالانتشار`

**Expected name:** `دنیای اقتصاد`

**Root cause:** The organisation-boundary expression does not correctly handle the joined spelling “بعنوان”.

**Status:** Unresolved in the evaluated version.

**Potential improvement:** Expand boundary rules to support both joined and separated Persian legal-language expressions.

## 6. Extraction Totals by Information Category

| Category | Raw extracted mentions |
|---|---:|
| Organisations | 72 |
| People | 27 |
| Dates | 68 |
| Financial amounts | 11 |
| National IDs | 31 |
| National codes | 27 |
| Registration numbers | 12 |
| Roles | 66 |
| Percentages | 35 |
| Share counts | 10 |
| **Total** | **359** |

These are observed extraction totals rather than manually verified true-positive counts.

For the selected fact comparisons above:

- doc_02 contains three named appointees; all three were extracted.
- doc_05 contains three named appointees; all three were extracted.
- doc_09 contains seven current representative rows; all seven were extracted.
- doc_15 contains four named meeting officials; none were extracted.
- doc_19 contains five named appointees; all five were extracted.
- doc_20 contains five named appointees; all five were extracted.

These selected checks do not constitute an exhaustive corpus-wide evaluation.

## 7. Relationship Extraction Summary

| Relationship category | Raw count |
|---|---:|
| has_national_id | 31 |
| has_national_code | 27 |
| holds_position | 31 |
| represents | 20 |
| audits | 5 |
| **Total** | **114** |

Of these relationships:

- 58 are identifier associations.
- 56 are organisational, position, representation, or auditing relationships.

Financial and shareholder relationships are not comprehensively implemented.

## 8. Entity Resolution Evaluation

### Corporate Alias Resolution

The following organisation names were resolved into one canonical organisation using the same corporate national identifier:

- کارگزاری بورس آثل
- کارگزاری بورس اثل
- کارگزاری توسعه معاملات کیان

All three aliases were verified through a SQLite query.

### Cross-Document Person Resolution

The same person, منصور سلطانی, was resolved across doc_19.txt and doc_20.txt using a shared national code.

The structured database retains his distinct positions in:

- تأمین سرمایه کاردان
- سرمایه گذاری آتیه اندیشان مس

The position-specific SQL query returned this person with two distinct companies.

The broader SQL query returned 17 people associated with multiple organisations through position or representation relationships.

These results demonstrate the intended resolution and query behavior, rather than exhaustive correctness of every corporate connection.

## 9. Structured Database Results

| Metric | Count |
|---|---:|
| Documents | 20 |
| Canonical entities | 66 |
| Organisations | 42 |
| People | 24 |
| Aliases | 73 |
| Raw mentions | 359 |
| Raw relationships | 114 |
| Resolved organisational relationships | 56 |
| Relationship evidence records | 56 |
| Foreign key violations | 0 |

SQLite integrity checks returned `ok`.

Two consecutive full pipeline executions produced identical record counts.

The automated rebuild test also confirmed identical logical database contents across repeated builds.

No resolution warnings were generated, but this does not establish that all heuristic identity associations are correct.

## 10. Automated Testing Results

| Test category | Passed |
|---|---:|
| Document parsing | 36 |
| Persian normalization | 28 |
| Information extraction | 20 |
| Raw JSON storage | 12 |
| Database integration | 24 |
| **Total** | **120** |

**Full test execution time:** 11.19 seconds.

The test suite verifies software behavior, selected extraction examples, provenance preservation, referential integrity, identity resolution, and idempotency.

The 100% test pass rate must not be interpreted as 100% information extraction accuracy.

## 11. Unprocessed and Unresolved Information

The following limitations remain:

- doc_08.pdf requires OCR and was not semantically processed.
- Financial statement amounts in doc_03.xls remain largely unextracted.
- The reporting organisation in doc_03.xls could not be confidently linked.
- Financing and shareholder relationship extraction is incomplete.
- Historical and current representative relationships are not fully distinguished.
- Some Persian PDF labels and values remain incorrectly ordered.
- Identifier checksum validation is not implemented.
- Date validation is incomplete.
- Monetary unit interpretation is not fully standardized.
- Exact-name organisation resolution without identifiers remains heuristic.

Unsupported or ambiguous information is not deliberately completed using external assumptions.

## 12. Final Assessment

The implemented system provides a working, reproducible, local pipeline for heterogeneous Persian corporate documents.

Its strongest capabilities are multi-format parsing, source preservation, deterministic information extraction, identifier-based entity resolution, and relational querying.

The system performs particularly well on the tested Persian legal notices and selected structured PDF appointment tables.

Its principal weaknesses involve complex financial tables, scanned documents, Persian PDF reading order, entity boundaries, and historical relationship interpretation.

The current implementation should be regarded as an evidence-preserving prototype rather than a production-grade financial intelligence system.

Further improvement should prioritize OCR, layout-aware extraction, domain-specific financial event models, temporal relationship modeling, and an independently annotated evaluation dataset.

The known extraction errors are intentionally documented rather than concealed by successful automated test results.