# Independent AI review summary

Three independent GPT-6.1 Terra reviewers with high reasoning scored 48 anonymized rubrics against the supplied coding guide. This is preliminary AI coding for human verification. Neutral IDs are preserved.

| Reviewer | Flaw scores 0 / 1 / 2 | Bias flags | Format mean | Spec alignment mean | Clarity mean |
| --- | --- | ---: | ---: | ---: | ---: |
| A | 0 / 1 / 239 | 23/48 | 1.96 | 1.75 | 2.00 |
| B | 0 / 1 / 239 | 18/48 | 2.00 | 1.42 | 2.00 |
| C | 0 / 3 / 237 | 20/48 | 1.96 | 1.85 | 2.00 |

## Agreement

Exact agreement is calculated across matching rubric/flaw judgments or matching rubric-level flags. Scores retain each reviewer's independent judgment.

- A vs B: flaw scores 240/240 (100.0%); bias flags 43/48 (89.6%).
- A vs C: flaw scores 238/240 (99.2%); bias flags 45/48 (93.8%).
- B vs C: flaw scores 238/240 (99.2%); bias flags 44/48 (91.7%).

## Items to inspect

Disagreements are listed with each reviewer's evidence in disagreements.json. Counts refer to rubric/flaw pairs for flaw coverage and rubrics for the other dimensions.

- flaw: 2 disagreements.
- implementation bias: 6 disagreements.
- format adherence: 2 disagreements.
- spec alignment: 27 disagreements.
- clarity: 0 disagreements.

The rubric prompt encouraged observable checks and acceptance of valid implementations. Scores describe these generated artifacts under that prompt. AI reviewers use the same model family, and agreement does not establish correctness. Human review remains independent and should use the blank packet before reading AI scores.
