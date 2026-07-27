---
name: literature-review-workflow
description: End-to-end academic literature review workflow for DOI/PMID/query retrieval, legal open-access PDF discovery and download, PDF text extraction, paper triage, deep-reading notes, evidence tables, and cited narrative/scoping/systematic-style review drafts. Use when the user asks for 文献批量下载, DOI/PMID检索, 开放获取PDF下载, 论文精读, 证据表, 文献综述, literature review, review draft, evidence synthesis, or turning many papers into structured notes and a review.
---

# Literature Review Workflow

## Core stance

Turn a topic, DOI/PMID list, folder of PDFs, or search query into a traceable review package:

1. search or ingest records,
2. locate legal open-access PDFs,
3. extract text,
4. screen and deep-read papers,
5. build an evidence table,
6. draft a review with explicit citation anchors and uncertainty notes.

Never bypass paywalls, login walls, robots restrictions, CAPTCHAs, institutional license terms, or publisher access controls. Download only open-access PDFs, user-provided PDFs, or files the user explicitly has rights to use. Mark inaccessible papers instead of trying to evade access barriers.

Default to Chinese outputs when the user writes in Chinese. Preserve titles, methods, datasets, gene/protein/model names, statistics, and citation metadata in English where precision matters.

## Quick start

Use the pipeline script when internet access is available or the user provides DOI/PMID lists:

```bash
python scripts/open_lit_pipeline.py --query "topic terms" --max-results 50 --download-pdf --extract-text --outdir output/lit-review
python scripts/open_lit_pipeline.py --doi-file dois.txt --pmid-file pmids.txt --download-pdf --extract-text --outdir output/lit-review
python scripts/open_lit_pipeline.py --demo --outdir output/lit-review-demo
```

The script writes:

- `metadata.json`: normalized bibliographic records.
- `screening.csv`: title/abstract screening sheet.
- `evidence_table.csv`: extraction table template for synthesis.
- `pdfs/`: legally downloaded open-access PDFs when available.
- `text/`: extracted PDF text when a local PDF parser is available.
- `report.md`: counts, download status, and next-step checklist.

If network is blocked, ask for approval to run the script with network access, or continue from user-provided DOI/PMID/PDF files.

## Workflow

### 1. Define the review question

Convert the user request into a focused review question before collecting papers:

- biomedical or intervention review: use PICO/PECO when helpful,
- qualitative or social-science review: use SPIDER when helpful,
- method/AI/tool review: define task, data/domain, baselines, metrics, and deployment boundary,
- broad narrative review: define 3-6 conceptual themes and expected exclusions.

Read `references/search-strategy.md` when query design, eligibility criteria, or database choice matters.

### 2. Retrieve records

Accept any combination of:

- search query terms,
- DOI list,
- PMID list,
- local PDF folder,
- existing bibliography file (`.ris`, `.enw`, `.bib`, `.csv`) if the environment has tooling to parse it.

Prefer structured metadata sources such as OpenAlex, PubMed/NCBI, Crossref, publisher pages, and repository pages. Use web search only as a discovery aid when structured APIs are insufficient.

Deduplicate by DOI first, then PMID/PMCID, then normalized title.

### 3. Download legal PDFs and extract text

Use open-access locations from OpenAlex, PubMed Central, Unpaywall-style records, publisher OA pages, or user-provided files. Do not use shadow-library sources.

If the script cannot extract text because PyMuPDF, pypdf, or PyPDF2 is unavailable, keep the PDF paths and continue with metadata/abstract triage. Ask before installing dependencies.

### 4. Screen and prioritize papers

Screen in two passes:

1. Title/abstract pass: mark `include`, `maybe`, or `exclude` with a short reason.
2. Full-text pass: mark final inclusion, study type, evidence type, and relevance.

Always keep an exclusion reason for borderline or excluded papers. For large sets, sample a few excluded records to check whether the criteria are too narrow.

### 5. Deep-read included papers

For each included paper, capture:

- research question and claimed contribution,
- study design or method family,
- population/model/dataset/material,
- intervention/exposure/method and comparator,
- outcome metrics or endpoint definitions,
- key findings with numbers where available,
- limitations, bias, leakage, confounding, or reproducibility risks,
- direct relevance to the review question.

For time-series papers, use `time-series-paper-reader` if available and the task involves forecasting, classification, anomaly detection, representation learning, or temporal medical/sensor/financial data.

### 6. Build the evidence table

Use `evidence_table.csv` as the source of truth. Fill it before drafting. Read `references/evidence-table.md` when deciding columns, support grades, or how to handle conflicting evidence.

Do not cite a paper as strong support solely from title/abstract metadata. Label support as `strong`, `partial`, `background`, `contradictory`, or `metadata-only`.

### 7. Draft the review

Draft from the evidence table, not from memory. Use a structure that matches the review type:

- narrative review: concept map -> themes -> synthesis -> gaps,
- scoping review: search scope -> included evidence map -> areas of concentration and absence,
- systematic-style review: methods -> selection -> evidence synthesis -> risk/limitations,
- method review: problem -> method families -> comparison dimensions -> open problems.

Read `references/review-drafting.md` for section templates and synthesis rules.

Use citation anchors such as `[Author Year, DOI]` or numbered placeholders tied to the evidence table. Never fabricate references.

## Output package

Unless the user asks for a different location, create a single output folder:

```text
output/lit-review/
  metadata.json
  screening.csv
  evidence_table.csv
  notes/
  pdfs/
  text/
  review_draft.md
  report.md
```

For small tasks, a single `review_draft.md` plus `evidence_table.csv` is enough. For large tasks, preserve intermediate files so the user can audit selection and citations.

## Resource guide

| File | Open when |
|---|---|
| `scripts/open_lit_pipeline.py` | Need to search OpenAlex, resolve DOI/PMID metadata, download legal OA PDFs, extract text, or create review tables |
| `references/search-strategy.md` | Need query design, eligibility criteria, source hierarchy, or legal access guidance |
| `references/evidence-table.md` | Need evidence extraction schema, support grading, or QA rules |
| `references/review-drafting.md` | Need review structure, synthesis language, or draft QA checklist |

