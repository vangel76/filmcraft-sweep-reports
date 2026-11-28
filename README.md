# FilmCraft PR sweep reports

Targeted runtime comparisons of FilmCraft pull requests on Linux. Each report lists the exact tested PR commits, the baseline and combined Release builds, and what each check observed.

## How we test

A **batch** is one test build of FilmCraft with a group of pull requests merged locally into a fixed `main` commit. The **baseline** is that same `main` commit. Both builds use Cargo's Release profile with `--locked` on Linux. Each PR row names its exact tested commit and the batch that contains it.

Once the required test target builds, each PR gets a targeted runtime check for the behavior it changes. We run FilmCraft CLI commands against controlled projects and media, then check the resulting edits, output files or errors. Where needed, headless UI tests drive controls or focused Rust tests check behavior such as caption placement. The last column shows what happened on each build.

- **Works in batch** means the baseline showed the expected old behavior and the combined build showed the intended behavior in the listed checks. For a test-only PR, the row can record that the added regression check passed on both builds.
- **Fails in batch** means a required test target failed to build or a valid runtime check showed that the intended behavior failed in the combined build.
- **Inconclusive** means the check could not establish a reliable verdict.

The three verdict counts add up to **PRs tested**. Each tested PR counts once per batch. Use the verdicts to prioritize merge review for the tested commits. Their scope is the listed scenarios on Linux with those PRs combined. Standalone PR behavior, other platforms and release packaging require separate evidence.

We group PRs by related behavior or shared test setup and size each batch by how many PRs can share one Release build while still giving every PR its own targeted check. Starting with Batch 53, we aim for five to ten PRs that share a Release target.

| Batches | PRs tested | Works in batch | Fails in batch | Inconclusive |
| --- | ---: | ---: | ---: | ---: |
| [01–05](batches-01-05.md) | 21 | 21 | 0 | 0 |
| [06–10](batches-06-10.md) | 18 | 18 | 0 | 0 |
| [11–15](batches-11-15.md) | 15 | 15 | 0 | 0 |
| [16–20](batches-16-20.md) | 13 | 12 | 1 | 0 |
| [21–25](batches-21-25.md) | 13 | 11 | 1 | 1 |
| [26–30](batches-26-30.md) | 10 | 9 | 1 | 0 |
| [31–35](batches-31-35.md) | 10 | 9 | 1 | 0 |
| [36–40](batches-36-40.md) | 9 | 9 | 0 | 0 |
| [41–45](batches-41-45.md) | 9 | 9 | 0 | 0 |
| [46–50](batches-46-50.md) | 7 | 7 | 0 | 0 |
| [51–55](batches-51-55.md) | 19 | 18 | 1 | 0 |
| [56–60](batches-56-60.md) | 27 | 24 | 1 | 2 |
| [61–65](batches-61-65.md) | 25 | 20 | 4 | 1 |
| [66–70](batches-66-70.md) | 26 | 23 | 3 | 0 |
| [71–75](batches-71-75.md) | 30 | 25 | 2 | 3 |

Each linked report explains the method and verdicts and contains the evidence for every listed PR. Use the results to prioritize merge review for the tested commits and scenarios.

## Reproduce a check

The caption-gap example includes the executable CLI test from Batch 13, the expected observations on each build, and instructions to reproduce the two tested source trees. [Reproduce PR #4967](examples/caption-gap/README.md)

## Negative controls

We reran the four checks from Batch 13 with the baseline `main` executable in both roles. As expected, all four checks reported **Fails in batch** when evaluating `main` as the candidate. The actual combined Release build passed the same four checks.
