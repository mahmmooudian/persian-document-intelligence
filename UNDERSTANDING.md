# Dataset Understanding

## 1. Dataset Overview

The corpus consists of 20 Persian documents: 10 PDF files, 8 TXT files, 1 DOCX file, and 1 XLS file containing HTML tables. These documents include corporate change notices, board appointments, shareholder information, capital increases, financial statements, meeting invitations, and securities issuance approvals.

Initial inspection revealed heterogeneous document structures, Persian and Arabic character inconsistencies, varying date formats, missing identifiers, historical company names, complex tables, and potentially scanned documents. Several individuals and organizations appear across multiple documents and reporting periods.

## 2. Extraction Scope and Objectives

I aim to extract organizations, individuals, national identifiers, dates, financial amounts, and evidence-supported relationships, including board membership, representation, auditing, shareholding, and financing.

The objective is to identify shared entities, discover cross-document connections, and preserve historical organizational relationships.

Raw extractions will retain their original text and source locations. Normalized entities and relationships will be stored in SQLite, prioritizing national identifiers for entity resolution while preserving alternative and historical names.

## 3. Out of Scope

Signatures, seals, barcodes, addresses, educational qualifications, external data enrichment, and unsupported relationships are excluded from the primary scope. Documents without identifiable organizations will remain unlinked rather than being assigned through unsupported assumptions.

## 4. Questions for the Employer

1. Should historical organizational relationships be preserved alongside the latest known relationships?
2. When national identifiers are missing, should ambiguous entities remain separate or be resolved using name similarity and contextual evidence?
3. Should financial extraction cover every monetary cell in financial tables or prioritize significant corporate financial events?