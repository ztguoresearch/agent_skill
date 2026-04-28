---
name: academic-paper-polisher
description: Academic manuscript polishing and revision framework for computer science, AI, machine learning, and deep learning papers. Use when users want to revise an existing technical draft, improve academic prose, strengthen contributions, polish abstracts or introductions, clarify methods, improve related work or experiment discussion, prepare for arXiv or venues such as IEEE, ACM, NeurIPS, ICML, ICLR, CVPR, ACL, AAAI, IJCAI, or KDD, or convert rough writing into publication-ready scholarly style. Preserves technical claims while supporting diagnostic review, structural revision, paragraph improvement, sentence-level polishing, citation checks, experiment-integrity checks, and final quality evaluation.
---

# Academic Paper Polisher

## Overview

This skill improves existing computer science, artificial intelligence, machine learning, and deep learning manuscripts. It is designed for technical papers with methods, models, datasets, experiments, baselines, ablations, metrics, and reproducibility requirements.

**Input**: Existing manuscript, chapter, section, abstract, introduction, related work, method, experiment section, results analysis, conclusion, response to reviewers, or rough technical draft.

**Output**: Revised manuscript or section, revision notes, unresolved technical issues, and quality evaluation report.

**Companion skills**:
- Use **academic-paper-strategist** first when the research problem, novelty, baseline positioning, or paper outline is unclear.
- Use **academic-paper-composer** first when the user has a detailed outline but no complete draft.
- Use **academic-paper-polisher** when there is already text to improve.

## Core Principles

1. **Preserve technical truth**: Improve writing without changing model behavior, experimental claims, dataset facts, or numerical results.
2. **Do not invent citations or results**: Flag missing references, baselines, metrics, ablations, hyperparameters, and dataset details; never fabricate them.
3. **Separate revision levels**: Distinguish technical-content problems from structure, paragraph, and sentence problems.
4. **Keep novelty precise**: State contributions clearly without overstating SOTA, generality, or causal claims.
5. **Respect CS venue style**: Match the target venue, citation format, section conventions, and expected level of technical detail.
6. **Prefer clarity over ornament**: Deep learning papers need precise problem formulation, readable method explanation, reproducible experiments, and disciplined result interpretation.

## When to Use This Skill

Use this skill for:

- Full CS/AI/deep-learning paper polishing before submission
- Abstract, introduction, related work, method, experiment, result, limitation, or conclusion revision
- Academic tone and sentence-level refinement for technical writing
- Technical contribution and novelty statement improvement
- Method section clarity and notation consistency
- Experiment design, baseline, ablation, and metric presentation checks
- English academic writing polish for non-native drafts
- Chinese academic writing polish when the manuscript is in Chinese
- Reviewer-style diagnosis before submission
- Revision after supervisor, peer, or reviewer feedback

Do not use this as the only workflow when the draft lacks a viable research question, method, experiment plan, or baseline comparison. In that case, recommend a short strategist pass first.

## Required Input

Ask for missing information only when it materially affects revision. Otherwise proceed with sensible assumptions.

Minimum input:
- Draft text or file path
- Desired output language
- Revision depth

Recommended input:
- Target venue or template, such as IEEE, ACM, arXiv, NeurIPS, ICML, ICLR, CVPR, ACL
- Citation style
- Page or word limit
- Task type, such as classification, detection, segmentation, generation, recommendation, prediction, or representation learning
- Model name and core contribution
- Datasets, baselines, metrics, and key results
- Whether numerical results and claims must remain exactly unchanged
- Whether the user wants clean rewrite, tracked-style notes, or both

## Revision Depths

Use one of these levels. If the user does not specify, default to **Level 2** for sections and **Level 3** for full manuscripts.

| Level | Name | Use When | Output |
|---|---|---|---|
| 0 | Diagnosis only | User wants critique before edits | Issues + priorities |
| 1 | Copyedit | Text is technically sound but rough | Grammar, concision, consistency |
| 2 | Academic polish | Text needs clearer scholarly CS style | Improved prose + transitions |
| 3 | Deep revision | Structure, novelty, method, or experiment explanation needs work | Reorganized sections + rewritten passages |
| 4 | Submission polish | Paper is near final | Title, abstract, formatting, reproducibility, checklist |

## Workflow

### Phase 1: Intake and Technical Map

1. Identify manuscript type:
   - Full paper
   - Abstract
   - Introduction
   - Related work
   - Method/model section
   - Experiment setup
   - Results and discussion
   - Ablation or analysis section
   - Limitation section
   - Conclusion
   - Response to reviewers

2. Create a quick technical map:
   - Research problem and task
   - Claimed contribution
   - Proposed method/model
   - Datasets and experimental setting
   - Baselines and comparison methods
   - Metrics and key numerical results
   - Ablations or sensitivity analyses
   - Main limitations
   - Claims that need evidence or citation

3. Load references when needed:
   - `references/revision_standards.md` for CS/deep-learning quality rubrics and revision levels
   - `references/editing_protocols.md` for section-specific editing patterns

### Phase 2: Diagnostic Review

Evaluate the draft across seven dimensions:

1. Problem, novelty, and contribution clarity
2. Method explanation and technical soundness
3. Experiment design and evidence quality
4. Structure and section flow
5. Paragraph coherence
6. Prose clarity, terminology, and notation consistency
7. Citation, result, reproducibility, and submission integrity

For full manuscripts or high-stakes revisions, create a diagnostic report:

```markdown
# Manuscript Diagnosis

## Overall Assessment
- Revision depth recommended:
- Main strengths:
- Main risks:

## Technical Map
- Task:
- Method:
- Datasets:
- Baselines:
- Metrics:
- Key results:

## Priority Issues
1. [High] ...
2. [Medium] ...
3. [Low] ...

## Revision Plan
- Technical framing pass:
- Method/experiment clarity pass:
- Paragraph pass:
- Sentence and style pass:
- Integrity pass:
```

### Phase 3: Revision Passes

Apply revision in this order. Do not start with sentence polish if novelty, method clarity, or experiment interpretation is broken.

#### Pass A: Technical Framing Revision

Use when Level 3 or 4 is requested, or when diagnosis shows technical-positioning problems.

- Clarify problem statement, motivation, and task setting
- State contributions as concrete technical claims
- Repair introduction roadmap and section ordering
- Make related work position the method against relevant baselines and families of approaches
- Flag novelty claims that require stronger evidence or citation

#### Pass B: Method and Experiment Revision

- Improve model/method explanation without changing technical meaning
- Check consistency of module names, symbols, equations, and algorithm descriptions
- Clarify datasets, preprocessing, implementation details, metrics, and evaluation protocol
- Strengthen baseline, ablation, and result discussion
- Flag missing reproducibility details, such as hyperparameters, hardware, training schedule, seeds, or code availability

#### Pass C: Paragraph Revision

- Add or sharpen topic sentences
- Make each paragraph serve one technical purpose
- Improve transitions between problem, method, experiments, and conclusions
- Move misplaced definitions, implementation details, or result interpretation
- Split overloaded paragraphs

#### Pass D: Sentence-Level Academic Polish

- Prefer precise verbs and concrete technical claims
- Remove filler, vague superiority language, and repetition
- Replace broad claims like "greatly improves" with result-aware phrasing
- Keep terminology, abbreviations, notation, tense, and voice consistent
- Preserve the author's technical intent while making the prose more scholarly

#### Pass E: Citation, Result, and Reproducibility Integrity

- Mark unsupported related-work or SOTA claims
- Check whether citations are placed where the claim needs support
- Flag references mentioned in text but absent from bibliography
- Flag bibliography entries not cited in text
- Check whether metrics, tables, figures, and text claims agree
- Never invent page numbers, DOIs, authors, venues, numerical scores, datasets, or implementation details

#### Pass F: Submission Polish

Use for Level 4:

- Polish title, abstract, keywords, and contribution list
- Check introduction promises against experiments and conclusion
- Verify section headings, table/figure captions, notation, and citation format
- Produce venue-oriented submission and reproducibility checklist

### Phase 4: Quality Evaluation

For substantial revisions, use `scripts/revision_quality_check.py`.

Typical sequence:

```bash
python scripts/revision_quality_check.py
```

Use it to:
- Create a revision evaluation template
- Score the revised draft
- Generate a revision quality report
- Compare before/after scores when both evaluations are available

Quality gate:
- Full manuscript: target score >= 56/70
- Section revision: target score >= 40/50
- No dimension should remain below 60% unless explicitly documented

### Phase 5: Final Deliverables

For short sections:
- Revised text
- Key changes
- Remaining technical or citation issues

For full manuscripts:
- Clean revised manuscript
- Revision memo
- Diagnostic report
- Quality report
- Submission and reproducibility checklist

## Output Style

When returning revisions in chat:

1. Start with the revised text if the user asked for direct polishing.
2. Then provide a short revision memo.
3. Keep comments focused on changes that affect technical meaning, novelty, experiment claims, style, or submission readiness.
4. Use Chinese explanations when the user asks in Chinese, unless the manuscript itself is English and the user wants English-only output.

## Failure Modes to Avoid

- Do not make technical claims stronger than the evidence supports.
- Do not invent datasets, baselines, metrics, ablations, citations, or result numbers.
- Do not turn a concrete method into vague marketing language.
- Do not erase important implementation details while polishing prose.
- Do not change equations, algorithm steps, metric names, or numerical values unless the user explicitly asks.
- Do not claim SOTA unless the draft provides evidence and a complete comparison.
- Do not ignore reproducibility details in deep learning papers.
- Do not rewrite terminology inconsistently across sections.
