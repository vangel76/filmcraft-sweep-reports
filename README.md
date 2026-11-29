# FilmCraft PR sweep reports

Targeted runtime comparisons of FilmCraft pull requests on Linux, from Batch 101 onward.
[First pass, batches 1–100, and test method](readme-first-pass.md)

- **Works in batch** means the paired checks confirmed the intended behavior.
- **Fails in batch** means the combined build failed to compile or failed a targeted runtime check.
- **Inconclusive** means the available evidence did not establish a verdict.

| Batches | PRs tested | Works in batch | Fails in batch | Inconclusive |
| --- | ---: | ---: | ---: | ---: |
| [101–105](batches-101-105.md) | 26 | 25 | 1 | 0 |

<!-- BEGIN GENERATED VERDICT LISTS -->

## Failed PRs

- [#4339](https://github.com/storytold/filmcraft/pull/4339) · Both CLI builds exported six DNxHR video frames, confirmed by ffprobe. Both replies named the encoder as software. The combined CLI reply still omitted the promised machine-readable encoder_id and matched the baseline on this field. [Batch 102](batches-101-105.md#pr-verdicts)

## Inconclusive PRs

No published results with this verdict.

<!-- END GENERATED VERDICT LISTS -->
