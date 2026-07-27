---
name: paper-novelty-design
description: Design, audit, and rewrite academic paper novelty claims into defensible contributions. Use when the user asks to design论文创新点, evaluate novelty, formulate contributions, convert an idea into Problem-Method-Insight, test可证伪性/falsifiability, pressure-test a proposed method, distinguish real innovation from pseudo-innovation, or write contribution statements for introductions, abstracts, proposals, theses, or research papers across technical and empirical fields.
---

# Paper Novelty Design

Use this skill to help a researcher turn a rough idea into a paper-ready, review-resistant contribution. The core move is: define the specific problem, choose the method because it targets that problem, extract an insight that can travel beyond the paper, then make the insight falsifiable by experiments or evidence.

## Default Workflow

1. Clarify the research object.
   - Identify field, task, target venue or thesis context, current idea, closest works, data or evidence, and constraints.
   - If the user gives a paper draft, notes, DOCX, PDF, or abstract, extract the candidate contribution before giving advice.
   - If closest works are unknown and novelty matters, say that literature search is required before making strong "first" or "new" claims.

2. Rewrite the idea as a three-layer novelty statement.
   - `Problem`: the bounded unresolved problem, limitation, contradiction, or gap.
   - `Method`: the specific intervention used to address that problem.
   - `Insight`: the portable claim the field can take away if the evidence holds.
   - Reject "our method performs better" as an Insight. Treat it as evidence, not the contribution.

3. Check for pseudo-innovation traps.
   - Motivation missing: the method is described, but the problem it solves is vague.
   - Engineering stack: known tricks are combined without a new principle or reusable pattern.
   - Domain transplant: a method from another field is moved over without field-specific adaptation or discovery.
   - Metric-only story: the contribution rests mainly on small benchmark gains.
   - Fragile "first" claim: the novelty depends on being first rather than being worth doing.

4. Convert the core insight into falsifiable propositions.
   - Write 1-3 propositions that could be contradicted by data, ablation, robustness checks, theory, or qualitative evidence.
   - For each proposition, specify support conditions and failure conditions.
   - If no plausible evidence could refute the claim, narrow the scope until it can be tested.

5. Design pressure tests.
   - Repetition test: has this been done, or is it only a small variant of adjacent work?
   - Motivation test: does the method logically address the problem?
   - Falsifiability test: what result would force revision or rejection of the insight?
   - Differentiation test: what is different at the Problem, Method, technical-detail, evidence, and Insight layers?
   - Story test: can the contribution be stated in one sentence, three sentences, and one short paragraph?

6. Produce paper-facing output.
   - Give a revised novelty statement.
   - Give contribution bullets suitable for an introduction.
   - Give falsifiable hypotheses and matching evidence plan.
   - Give risks reviewers may attack and concrete repairs.
   - Flag claims that require external literature verification.

7. Manage iteration when evidence changes.
   - If results support the initial insight, narrow the claim and state its boundary conditions.
   - If results are weak, shrink the problem scope or recast the contribution as a tested limitation, not as inflated performance.
   - If experiments reveal an unexpected stable pattern, consider making that pattern the new Insight.
   - Recommend a novelty evolution log with version, evidence, revision reason, and next test when the project is ongoing.

## Output Patterns

For a rough idea, use this structure:

```markdown
## Novelty Diagnosis
Verdict: [strong / promising but underspecified / mostly engineering / too close to prior work]

## Three-Layer Statement
| Layer | Draft |
|---|---|
| Problem | ... |
| Method | ... |
| Insight | ... |

## Falsifiable Propositions
| Proposition | Supporting evidence | Refuting evidence | Required test |
|---|---|---|---|
| ... | ... | ... | ... |

## Reviewer Pressure Points
| Risk | Likely reviewer question | Repair |
|---|---|---|
| ... | ... | ... |

## Contribution Statement
1. ...
2. ...
3. ...
```

For a mature manuscript contribution section, use this structure:

```markdown
## Revised Contributions
1. We identify [specific gap/problem] and show [portable insight].
2. We propose [method], whose key design choice is [distinctive mechanism] motivated by [the insight].
3. We evaluate [method] on [evidence scope] and show [specific result], with ablations supporting [the insight].
4. Optional: We release/provide [benchmark, dataset, code, taxonomy, or analysis] that is genuinely reusable.

## What Each Contribution Must Prove
| Contribution | Evidence needed | Weakest link |
|---|---|---|
| ... | ... | ... |
```

For an ongoing project, add:

```markdown
## Novelty Evolution Log
| Version | Current insight | New evidence | Revision reason | Next falsification test |
|---|---|---|---|---|
| v1 | ... | ... | ... | ... |
```

## Writing Rules

- State novelty through the research claim, not through adjectives like "novel", "first", "advanced", or "state-of-the-art".
- Prefer bounded claims: specify task, data type, setting, mechanism, population, or assumptions.
- Do not invent citations, baselines, datasets, mechanisms, or results.
- Do not overclaim causality or generality beyond the evidence.
- Treat performance improvements as evidence for an insight, not as the insight itself.
- When using "first", narrow the scope and mark it as requiring literature verification.
- Preserve the user's actual research direction. Improve the claim before proposing a different project.
- Keep contribution statements to 3-4 items. If there are more, merge weaker items or move routine analyses out of the contribution list.
- Put the insight before the model name when possible: readers should first see what the work teaches, then how it achieves that.
- For machine-learning or time-series papers, map claims to concrete settings such as datasets, horizons, variables, periodicity, missingness, anomaly type, or deployment constraint.

## Quick Prompts To Run Internally

Use these checks as internal lenses, not necessarily as text shown to the user:

- "What exact reviewer objection would reject this as insufficiently motivated?"
- "What adjacent paper would make this look incremental?"
- "If the main experiment fails, which part of the insight collapses?"
- "What ablation or contrast would make the method's logic visible?"
- "What can a reader reuse from this paper besides the model name?"

## Final Response Style

Be direct and constructive. Give the user a usable rewritten version, not only critique. If the idea is weak, say why and show the shortest path to make it stronger.
