# Evidence Table

## Required columns

Use these columns unless the task clearly needs a different schema:

- `record_id`
- `cite_key`
- `title`
- `year`
- `journal`
- `doi`
- `pmid`
- `status_keep_exclude`
- `screening_reason`
- `study_type`
- `population_dataset`
- `method_intervention`
- `comparator`
- `outcome_metric`
- `key_findings`
- `limitations`
- `relevance_to_review`
- `evidence_strength`
- `notes`
- `pdf_path`
- `text_path`

## Support grades

- `strong`: directly tests the same relationship, mechanism, method, or outcome and supports the claim.
- `partial`: supports only part of the claim, a narrower population, or a related method.
- `background`: useful context but not primary evidence for the specific claim.
- `contradictory`: conflicts with or limits the claim.
- `metadata-only`: title/abstract/metadata suggests relevance but full text or sufficient abstract evidence has not been checked.

Do not use `strong` for a paper that has only been screened by title.

## Extraction rules

Capture enough detail to let the review be audited:

- Use exact quantitative results when available.
- Preserve denominators, confidence intervals, p-values, horizons, datasets, and baselines when they matter.
- Separate the authors' claim from the evidence actually shown.
- Mark inferred interpretations as `inference`.
- Keep limitations concrete: bias, confounding, leakage, underpowered sample, weak baseline, missing ablation, short follow-up, lack of external validation.

## QA checks

Before drafting:

- every included paper has a study type and relevance note,
- every major review claim maps to at least one evidence-table row,
- contradictory evidence is not hidden,
- reviews/meta-analyses are not used as primary evidence when original studies are available,
- inaccessible papers are not over-interpreted.

