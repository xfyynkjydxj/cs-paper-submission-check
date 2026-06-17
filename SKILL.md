---
name: cs-paper-submission-check
description: |
  Pre-submission audit for computer science manuscripts before journal or conference submission. Use when Codex needs to review, self-check, score, or revise a CS paper, SCI manuscript, conference paper, thesis-derived article, or Chinese/English draft before投稿/投稿前自检/送审/返修转投. Covers theory, method, system, engineering application, experiment/evaluation, security/privacy, software engineering empirical, AI/ML, blockchain/distributed systems, and survey papers; checks novelty, problem framing, reproducibility, theory, experiments, baselines, ablation, threats to validity, writing risk, formatting, and reviewer-facing weaknesses.
---

# CS Paper Submission Check

Audit computer science manuscripts as a pre-submission reviewer. The goal is to prevent avoidable rejection by finding missing evidence, weak claims, unfair comparisons, unclear methods, and unfriendly writing before the paper is submitted.

## Inputs

Accept any of:

- Manuscript files: `.docx`, `.pdf`, `.tex`, `.md`, `.txt`
- Abstract, introduction, method, experiment, or conclusion text
- Reviewer-style concerns from the author
- Target journal/conference requirements
- Tables, figures, result summaries, or reference lists

If the manuscript is not provided, audit the available sections and state what cannot be checked.

## Core Workflow

### 1. Classify the Paper

First identify the closest paper type. If mixed, select a primary type and one secondary type:

- theory
- method design
- system architecture
- engineering application
- experimental evaluation / benchmark
- security and privacy
- software engineering empirical
- AI / machine learning
- blockchain / distributed systems
- survey / SoK / taxonomy

Then read `references/type-checklists.md` for the selected type(s). Do not apply every checklist equally; use the type classification to decide what matters most.

### 2. Build the Submission Map

Extract these fields:

- Research problem: what real problem is studied?
- Research gap: what is missing from prior work?
- Claimed contribution: what is new?
- Technical object: theorem, method, model, system, dataset, protocol, or taxonomy
- Evidence: proof, experiment, case study, benchmark, ablation, deployment, or analysis
- Target venue expectation: journal/conference level if known

Flag missing or vague fields immediately. A paper with no clear problem-gap-method-evidence chain is not ready.

### 3. Run the Type-Specific Audit

For each selected paper type, check the must-have closure:

- Theory: problem definition -> theorem -> proof -> complexity -> boundary
- Method: problem conflict -> modules -> algorithm/pseudocode -> ablation -> comparison
- System: bottleneck -> architecture -> implementation/simulation -> performance -> scalability
- Application: real scenario -> technical solution -> system/case -> metrics -> generalizable value
- Security: threat model -> defense -> security analysis -> attack experiment -> overhead
- AI/ML: task -> model -> strong baselines -> ablation -> stability/generalization
- Software engineering: RQs -> dataset -> empirical method -> threats to validity -> implications
- Survey: search scope -> taxonomy -> comparison -> research gaps -> future directions

If the closure is incomplete, mark it as a blocker rather than a minor issue.

### 4. Score the Paper

Use `references/rubric.md`. Score out of 100:

- Problem importance: 10
- Research gap: 10
- Method clarity: 15
- Theoretical rigor: 10
- Experimental design: 15
- Result analysis: 10
- Writing storyline: 10
- Submission friendliness: 10
- Format compliance: 5
- Low-level errors: 5

Optionally use `scripts/score_audit.py` to compute totals and risk bands from JSON scores.

### 5. Produce Reviewer-Facing Findings

Return findings in this order:

1. **Decision**: ready / minor revision / major revision / not ready
2. **Score**: total and risk band
3. **Top blockers**: 3-7 issues most likely to cause rejection
4. **Type-specific checklist result**: pass / partial / fail
5. **Revision plan**: what to fix first, in order
6. **Reviewer-risk wording**: claims or sentences that should be softened or rewritten
7. **Missing evidence**: experiments, proofs, baselines, ablations, citations, metrics
8. **Submission recommendation**: submit now, revise before submit, or downgrade/change venue

For each issue, include:

- Location if available
- Why reviewers care
- Severity: blocker / major / minor
- Concrete fix
- Safer wording if the problem is textual

## Audit Rules

- Be stricter than a friendly coauthor and more actionable than a generic reviewer.
- Do not praise vague novelty. Require a clear delta over the closest work.
- Do not accept “performance improved” without metric, baseline, setting, and explanation.
- Do not let simulations masquerade as deployment. Label prototype, simulation, trace-driven simulation, emulation, analytical model, or real deployment.
- Do not call perturbation, obfuscation, or anonymization “privacy-preserving” unless the paper states a formal privacy guarantee or threat model.
- Do not accept AI/ML results without fair data splits, strong baselines, ablation, and stability checks.
- Do not accept software engineering empirical claims if there is likely data leakage or no threats-to-validity discussion.
- Do not accept survey papers that only list papers without taxonomy, comparison dimensions, gaps, and search criteria.
- If a claim needs literature support and sources are absent, mark it as missing support rather than inventing citations.

## Common High-Risk Phrases

Replace broad claims with bounded, evidence-matched wording:

- Avoid: “This method guarantees privacy.”
  Use: “Under the considered adversary, the method reduces observable linkability in the evaluated setting.”
- Avoid: “The system improves performance by 80%.”
  Use: “Under the same simulation model and workload, the measured throughput increases by 80%.”
- Avoid: “The algorithm is optimal.”
  Use: “The theorem proves optimality under the relaxed capacity constraint.”
- Avoid: “The proposed framework contains module A, B, and C.”
  Use: “Module A addresses ..., Module B captures ..., and Module C reduces ....”

## Minimal Output Template

```markdown
## Submission Audit

**Paper type**:
**Decision**:
**Score**:

### Blockers
1. ...

### Type-Specific Checks
- ...

### Revision Plan
1. ...

### Safer Wording
- Original:
- Suggested:

### Final Recommendation
...
```

## Bundled Resources

- `references/type-checklists.md`: detailed checklists by CS paper type.
- `references/rubric.md`: scoring rubric and decision bands.
- `scripts/score_audit.py`: JSON-based scoring helper.
