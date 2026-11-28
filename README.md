# FilmCraft PR sweep reports

Targeted runtime comparisons of FilmCraft pull requests on Linux. Each report lists the exact tested PR commits, the baseline and combined Release builds, and what each check observed.

| Batches | PRs tested | Works in batch | Fails in batch | Inconclusive |
| --- | ---: | ---: | ---: | ---: |
| [01–05](batches-01-05.md) | 21 | 21 | 0 | 0 |
| [06–10](batches-06-10.md) | 18 | 18 | 0 | 0 |
| [11–15](batches-11-15.md) | 15 | 15 | 0 | 0 |

Each linked report explains the method and verdicts and contains the evidence for every listed PR. Use the results to prioritize merge review for the tested commits and scenarios.

## Negative controls

We reran the four checks from Batch 13 with the baseline `main` executable in both roles. As expected, all four checks reported **Fails in batch** when evaluating `main` as the candidate. The actual combined Release build passed the same four checks.
