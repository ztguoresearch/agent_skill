# Revision Standards for CS and Deep Learning Papers

This reference defines quality standards for polishing existing computer science, AI, machine learning, and deep learning manuscripts.

## Revision Philosophy

Good polishing makes a technical paper easier to verify. A stronger draft should make it easier to answer:

1. What problem and task does the paper address?
2. What is the proposed method or model?
3. What is technically new compared with prior work?
4. What experiments support the claim?
5. Are datasets, baselines, metrics, ablations, and limitations clear?
6. Can another researcher understand and reproduce the main setup?

Polishing must not hide weak experiments under smoother prose. When evidence is missing, flag the gap rather than inflating the claim.

## Revision Levels

### Level 0: Diagnosis Only

Use when the user wants critique before edits.

Deliver:
- Main strengths
- Main risks
- Missing technical evidence
- Prioritized revision plan
- Suggested revision depth

### Level 1: Copyedit

Use when the technical content and structure are already strong.

Fix:
- Grammar
- Punctuation
- Typos
- Wordiness
- Repetition
- Abbreviation and notation consistency

Avoid:
- Moving sections
- Changing technical claims
- Adding new results
- Rewriting equations or algorithms

### Level 2: Academic Polish

Use when the draft is technically sound but does not yet read like polished CS prose.

Improve:
- Problem formulation
- Contribution phrasing
- Topic sentences
- Transitions
- Sentence clarity
- Terminology consistency
- Result-aware claim wording
- Formal but readable technical tone

### Level 3: Deep Revision

Use when the paper has real structure, novelty, method, or experiment-presentation problems.

Revise:
- Section order
- Introduction framing
- Related work positioning
- Method explanation
- Experiment setup description
- Result and ablation analysis
- Limitation statement
- Paragraph architecture

Document:
- What was moved
- What was rewritten
- What technical claims need author confirmation
- What missing details must be supplied by the author

### Level 4: Submission Polish

Use when the paper is close to final.

Check:
- Title
- Abstract
- Keywords
- Contribution list
- Figures and tables
- Citation style
- Bibliography consistency
- Venue requirements
- Reproducibility details
- Introduction-experiment-conclusion alignment

## Seven-Dimension Rubric

Use this for full-manuscript evaluation. Score each dimension 1-10.

### 1. Problem, Novelty, and Contribution Clarity

High score:
- Task and problem setting are explicit.
- Contributions are concrete and technically specific.
- Novelty is distinguished from prior work without overclaiming.
- The abstract and introduction communicate the same contribution.

Low score:
- The problem is vague or too broad.
- Contributions sound generic, such as "improve accuracy" without mechanism.
- Novelty is asserted but not contrasted with related work.
- Claims exceed the evidence shown in experiments.

### 2. Method Explanation and Technical Soundness

High score:
- Model architecture, modules, loss functions, training pipeline, and inference process are clear.
- Notation, symbols, and terminology are consistent.
- Method claims are plausible and connected to the problem.
- Algorithmic steps are readable and reproducible at a conceptual level.

Low score:
- Method description is mostly promotional or too abstract.
- Important modules are named but not explained.
- Notation changes across sections.
- The text does not explain why the method should work.

### 3. Experiment Design and Evidence Quality

High score:
- Datasets, splits, preprocessing, metrics, baselines, and implementation details are clear.
- Baselines are appropriate and fairly described.
- Ablation studies test the contribution rather than decorative variants.
- Result discussion explains patterns, failures, and limitations.

Low score:
- Datasets or metrics are not specified.
- Baselines are weak, missing, or unclear.
- Ablations do not isolate the proposed components.
- Text claims do not match tables or figures.

### 4. Structure and Section Flow

High score:
- Standard CS paper flow is clear: problem, related work, method, experiments, analysis, conclusion.
- The introduction promises what the method and experiments actually deliver.
- Each section has a clear technical function.
- Transitions explain why the next section matters.

Low score:
- Sections feel out of order.
- Experiment discussion appears before setup is understandable.
- Related work is a list rather than positioning.
- Conclusion claims more than experiments support.

### 5. Paragraph Coherence

High score:
- Paragraphs have clear topic sentences.
- Each paragraph develops one technical point.
- Evidence and interpretation are connected.
- Paragraph transitions guide the reader through the technical logic.

Low score:
- Paragraphs mix motivation, method, results, and claims without order.
- Tables or citations are mentioned without interpretation.
- Important claims appear only at paragraph endings.

### 6. Prose Clarity, Terminology, and Notation

High score:
- Sentences are precise and readable.
- Terms and abbreviations are introduced before use.
- Numerical claims are expressed accurately.
- Notation, model names, dataset names, and metric names are consistent.

Low score:
- Sentences are overloaded or ambiguous.
- Key terms shift meaning.
- The prose relies on vague language like "obviously," "significantly better," or "very powerful" without evidence.
- Abbreviations or symbols are inconsistent.

### 7. Citation, Result, Reproducibility, and Submission Integrity

High score:
- Related-work claims are cited.
- In-text references and bibliography match.
- Tables, figures, and text agree on numerical results.
- Reproducibility details are present or clearly flagged.
- Venue constraints and style expectations are considered.

Low score:
- SOTA or related-work claims lack citations.
- References are incomplete or inconsistent.
- Numbers differ between text and tables.
- Hyperparameters, training details, datasets, or code availability are missing.

## Section-Level Rubric

Use this for abstracts, introductions, related work, method, experiment, or result sections. Score each dimension 1-10.

1. Section purpose clarity
2. Technical content development
3. Evidence, result, or citation support
4. Structure and flow
5. Prose, terminology, and venue fit

Passing target: 40/50.

## Common Revision Patterns

### Vague Contribution

Before:
"This paper proposes an improved deep learning model with better performance."

After:
"This paper proposes a lightweight attention-augmented convolutional network that improves feature fusion for small-sample defect classification while reducing inference cost."

### Unsupported SOTA Claim

Problem:
"Our method achieves state-of-the-art performance on several datasets."

Better:
"Our method obtains the best reported accuracy among the compared baselines in Table 3. Broader SOTA claims require comparison with recent methods on the same dataset split."

### Weak Method Explanation

Before:
"The attention module improves feature representation."

After:
"The attention module reweights channel responses before multi-scale fusion, allowing the classifier to emphasize defect-relevant local patterns that are diluted in the backbone feature map."

### Weak Result Discussion

Before:
"The proposed method performs better than other methods."

After:
"Compared with ResNet-50, the proposed model improves F1 by 2.8 points on Dataset A. The gain is largest for minority classes, suggesting that the multi-scale fusion module primarily improves recall under class imbalance."

### Overclaiming

Before:
"This method solves the problem of image classification."

After:
"This method improves classification performance in the evaluated small-sample setting, but further testing is needed on larger and more diverse datasets."

## Quality Gates

### Full Manuscript

Proceed to submission polish only when:
- Total score >= 56/70
- No dimension below 6/10
- Unsupported claims are flagged or supported
- Text claims agree with tables and figures
- Datasets, baselines, metrics, and key implementation details are clear
- Introduction, experiments, and conclusion are aligned

### Section Revision

Proceed when:
- Total score >= 40/50
- No dimension below 6/10
- The section's role in the paper is clear
- Technical terminology and notation are consistent
- The revision does not introduce unverified claims

