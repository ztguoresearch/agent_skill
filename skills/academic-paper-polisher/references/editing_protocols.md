# Editing Protocols for CS and Deep Learning Papers

This reference gives practical editing procedures for common sections in computer science, AI, machine learning, and deep learning manuscripts.

## General Editing Sequence

Use this order unless the user asks for copyediting only:

1. Identify the section's technical function.
2. State the current problem, method, or local claim in one sentence.
3. Check whether the text provides enough technical evidence.
4. Repair structure and transitions.
5. Polish sentences.
6. Flag missing citations, baselines, metrics, or reproducibility details.
7. Summarize changes and author decisions.

## Full Manuscript Protocol

### Step 1: Technical Map

Create a map before rewriting:

```markdown
Title:
Target venue:
Task:
Problem:
Proposed method:
Main contribution:
Datasets:
Baselines:
Metrics:
Key results:
Ablations:
Reproducibility details:
Highest-risk issue:
```

### Step 2: Priority Diagnosis

Rank issues:

- **High**: blocks publication readiness, technical credibility, or reproducibility
- **Medium**: weakens clarity, persuasiveness, or venue fit
- **Low**: local style, grammar, or formatting issue

### Step 3: Revision Passes

Do not polish line by line until high-priority technical issues are handled.

Recommended sequence:
- Abstract and title
- Introduction and contribution framing
- Related work positioning
- Method explanation
- Experiment setup
- Results, ablations, and analysis
- Limitations
- Conclusion
- Citation, result, and formatting pass

## Abstract Protocol

A strong CS/deep-learning abstract should answer six questions:

1. What task or problem motivates the paper?
2. What limitation in existing methods creates the need for the work?
3. What method is proposed?
4. What is the key technical idea?
5. What experiments support the claim?
6. What is the main result or practical significance?

Editing moves:
- Replace vague verbs like "explore" with specific actions such as "propose," "introduce," "evaluate," or "demonstrate."
- Keep dataset and metric claims accurate.
- Avoid unsupported SOTA language.
- Keep the contribution concrete.
- Include numerical results only if the user supplied verified numbers.

## Introduction Protocol

Check for seven parts:

1. Task and application context
2. Technical challenge
3. Limitations of existing methods
4. Proposed method and key idea
5. Contributions
6. Experimental validation
7. Paper organization, if required by venue

Common fixes:
- Move the problem and contribution earlier.
- Convert broad motivation into a specific technical challenge.
- State contributions as concrete bullets when appropriate.
- Make sure each contribution is validated later by method or experiments.
- Remove background that does not serve the task or method.

## Related Work Protocol

Related work should position the method, not merely list papers.

Editing moves:
- Group papers by method family, such as CNNs, Transformers, graph neural networks, self-supervised learning, domain adaptation, or lightweight models.
- Explain the limitation that motivates the proposed method.
- Contrast the new method with the closest baselines.
- Mark missing citations rather than inventing them.
- Avoid dismissive phrasing; describe prior work accurately and fairly.

## Method Section Protocol

Check:

- Is the task formally or practically defined?
- Are inputs, outputs, and assumptions clear?
- Are modules introduced in the order they are used?
- Are equations and variables explained?
- Are loss functions, training objectives, and inference steps clear?
- Are model names and abbreviations consistent?

Editing moves:
- Start with an overview paragraph before module details.
- Explain why each module exists, not only what it is called.
- Keep notation stable across text, equations, algorithms, and figures.
- Separate architecture description from training details when needed.
- Flag missing implementation details.

## Experiment Section Protocol

Check:

- Datasets and splits
- Preprocessing
- Baselines
- Metrics
- Implementation details
- Hyperparameters
- Hardware or training budget when relevant
- Main results
- Ablation studies
- Sensitivity or robustness analysis when relevant

Editing moves:
- Make experimental setup reproducible before discussing results.
- Connect each table or figure to a specific claim.
- Avoid broad claims when only limited datasets were tested.
- Explain negative or mixed results honestly.
- Ensure textual claims match table and figure values.

## Results and Discussion Protocol

Check:

- Does the text identify the most important result?
- Does it explain why the result matters?
- Does it compare against strong baselines?
- Does it analyze failure cases or limitations?
- Does it avoid overgeneralizing from one dataset?

Editing moves:
- Report improvements with metric names and comparison targets.
- Prefer "improves F1 by 2.8 points over X" to "greatly improves performance."
- Separate observation, interpretation, and limitation.
- Mention variance, confidence intervals, or repeated runs if available.

## Limitation Section Protocol

A useful limitation section protects the paper from overclaiming.

Check:

- Dataset limitations
- Generalization limits
- Computational cost
- Model size or inference latency
- Sensitivity to hyperparameters
- Failure cases
- Ethical or deployment constraints when relevant

Editing moves:
- State limitations specifically.
- Avoid weakening the entire contribution.
- Connect limitations to future work only when the path is plausible.

## Conclusion Protocol

A conclusion should synthesize technical contribution and evidence.

Check:

- Does it restate the problem and method concisely?
- Does it summarize validated findings?
- Does it avoid adding new results?
- Does it state practical or research implications proportionally?

Editing moves:
- Replace generic praise with evidence-based summary.
- Keep future work tied to limitations.
- End with the paper's verified contribution, not broad hype.

## Sentence-Level Protocol

Prefer:
- Concrete technical subjects
- Precise verbs
- Metric-aware result claims
- Shorter sentences after dense method descriptions
- Consistent terminology and notation
- Moderate hedging when results are limited

Avoid:
- Decorative complexity
- Marketing language such as "excellent," "powerful," or "superior" without evidence
- Empty intensifiers such as "very," "greatly," or "significantly" unless tied to statistical or numerical evidence
- Unanchored claims like "many studies show"
- Passive voice when it hides the method or experiment design

## Revision Memo Template

Use after substantial edits:

```markdown
## Revision Memo

### Main Changes
1. ...
2. ...
3. ...

### Meaning-Sensitive Technical Changes
- ...

### Claims Needing Citation, Result Verification, or Author Confirmation
- ...

### Missing Experimental or Reproducibility Details
- ...

### Remaining Risks
- ...
```

