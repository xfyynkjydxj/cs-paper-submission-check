# Scoring Rubric

Score each dimension with the listed maximum. Penalize missing evidence more heavily than imperfect prose.

| Dimension | Points | Check |
|---|---:|---|
| Problem importance | 10 | Real, important, and nontrivial problem |
| Research gap | 10 | Clear limitation in prior work and closest-work delta |
| Method clarity | 15 | Reproducible, explained, parameterized, and implementable |
| Theoretical rigor | 10 | Definitions, assumptions, proofs, complexity, boundaries |
| Experimental design | 15 | Data, baselines, metrics, ablation, fairness, stability |
| Result analysis | 10 | Explains phenomena, not just restates tables |
| Writing storyline | 10 | Abstract, introduction, method, experiment, and conclusion form a closed argument |
| Submission friendliness | 10 | Avoids overclaiming and reviewer-triggering wording |
| Format compliance | 5 | Figures, tables, formulas, citations, numbering, venue format |
| Low-level errors | 5 | Typos, units, spacing, broken references, inconsistent terms |

## Decision Bands

- 90-100: Ready to submit.
- 80-89: Submit after minor revision.
- 70-79: Needs targeted revision before submission.
- 60-69: Major reviewer risk; do not submit without revision.
- <60: Not ready.

## Severity Rules

Treat as a blocker when:

- The paper type's evidence closure is incomplete.
- Claimed novelty is unclear against closest work.
- The method cannot be reproduced.
- Main experiments lack strong baselines.
- A security/privacy claim lacks threat model or matching evidence.
- A theory claim lacks definitions, proof, or boundary conditions.
- An AI/ML paper lacks ablation or fair splitting.
- A survey lacks taxonomy and selection criteria.

Treat as major when:

- Evidence exists but is thin or poorly explained.
- Baselines are acceptable but not current.
- Result analysis explains only part of the findings.
- Writing overclaims beyond the evidence.

Treat as minor when:

- The issue is formatting, wording, local clarity, or missing small details.

## Final Core Question

Before recommending submission, answer:

> Does this paper transform a real and worthwhile problem into a clear method, model, system, or taxonomy, and close the loop through theory, experiments, applications, or structured analysis?

If the loop is incomplete, recommend revision before submission.
