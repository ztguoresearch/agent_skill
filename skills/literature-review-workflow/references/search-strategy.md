# Search Strategy

## Source hierarchy

Prefer structured, auditable sources:

1. DOI/PMID/PMCID lists supplied by the user.
2. OpenAlex for broad discovery, metadata, OA status, and OA PDF locations.
3. PubMed/NCBI E-utilities for biomedical PMID/PMCID records.
4. Crossref for DOI metadata.
5. Publisher, repository, or PubMed Central pages for full-text verification.
6. General web search only as a discovery aid, not as the sole metadata source.

## Query design

Create 2-5 query variants:

- precise concept query with core terms,
- synonym query with alternative terminology,
- methods or mechanism query,
- domain/population query,
- narrow high-specificity query for recent or flagship papers.

For biomedical questions, translate into PICO/PECO:

- Population/problem,
- Intervention/exposure,
- Comparator if relevant,
- Outcome.

For AI, data, or methods reviews, define:

- task,
- data/domain,
- method family,
- baselines/comparators,
- metrics,
- deployment or reproducibility boundary.

## Eligibility criteria

Write inclusion and exclusion criteria before screening:

- publication years,
- document types to include or exclude,
- language restrictions,
- required population/model/dataset,
- required method or endpoint,
- minimum evidence level if relevant,
- whether reviews are background only or analyzable records.

## Legal access rules

Use only:

- open-access PDFs from publisher/repository/PMC/OA locations,
- PDFs supplied by the user,
- PDFs the user explicitly says they have rights to use.

Do not use:

- Sci-Hub, shadow libraries, leaked PDFs, login-bypassing URLs,
- automated scraping behind paywalls,
- CAPTCHA evasion,
- institutional access workarounds.

If no legal PDF is available, keep the metadata, abstract, landing page, and an `inaccessible_full_text` note.

## Deduplication

Deduplicate in this order:

1. normalized DOI,
2. PMID or PMCID,
3. normalized title plus year,
4. manual decision for preprint/article pairs.

Keep preprint and peer-reviewed versions separate only when the user needs version history.

