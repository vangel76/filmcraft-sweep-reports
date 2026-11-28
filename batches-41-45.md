# FilmCraft sweeps 41–45

## How we test

A **batch** is one test build of FilmCraft with a group of pull requests merged locally into a fixed `main` commit. The **baseline** is that same `main` commit. Both builds use Cargo's Release profile with `--locked` on Linux. Each PR row names its exact tested commit and the batch that contains it.

Once the required test target builds, each PR gets a targeted runtime check for the behavior it changes. We run FilmCraft CLI commands against controlled projects and media, then check the resulting edits, output files or errors. Where needed, headless UI tests drive controls or focused Rust tests check behavior such as caption placement. The last column shows what happened on each build.

- **Works in batch** means the baseline showed the expected old behavior and the combined build showed the intended behavior in the listed checks.
- **Fails in batch** means a required test target failed to build or a valid runtime check showed that the intended behavior failed in the combined build.
- **Inconclusive** means the check could not establish a reliable verdict.

The three verdict counts add up to **PRs tested**. Each tested PR counts once per batch. Use the verdicts to prioritize merge review for the tested commits. Their scope is the listed scenarios on Linux with those PRs combined. Standalone PR behavior, other platforms and release packaging require separate evidence.

## Tested builds

| Batch | Area | Baseline commit | Combined commit | PRs tested | Works | Fails | Inconclusive |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 41 | Effect ordering and Color Grading wheel controls | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `3cad12d65173190f39c72abe69a7fe9eb0530216` | 2 | 2 | 0 | 0 |
| 42 | Effect Controls clipboard and shortcuts | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `26e3d54b574c95e5d3fd5bfda1e7e8acddcb0c68` | 1 | 1 | 0 | 0 |
| 43 | Grouped clip parameter changes and LUT imports | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `7b01b5903506cdb8bb93c33a45be3832645bf72a` | 2 | 2 | 0 | 0 |
| 44 | Source scrub playback and monitor marker flags | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `5701fe5fe67c291cfb06bd9e148aab05da96702d` | 2 | 2 | 0 | 0 |
| 45 | Export audio retries and 10-bit conversion | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `b72b0f948580b11e054f81174865ee3b48da6e59` | 2 | 2 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#4610](https://github.com/storytold/filmcraft/pull/4610) | `f148bf4b89782e2ab4fc32dd50af29e9402bfb2f` | 44 | Works in batch | Dragging the Source scrub bar or waveform left playback running on main. The combined headless UI stopped playback during either drag, kept it stopped after release, and opened no scrub audio stream when the setting was off. |
| [#4637](https://github.com/storytold/filmcraft/pull/4637) | `f2ade9c0ea242e2a4914b1e421c506c05cdda63d` | 45 | Works in batch | A stepped MJPEG export with a fixture that temporarily withheld audio lost audio on main. The combined export produced bytes identical to its reference without pending audio. The check simulated the web retry pattern in the native Release test. |
| [#4694](https://github.com/storytold/filmcraft/pull/4694) | `a3433f073055cf8fbcbd2fd5bf7ca0b891150b9e` | 43 | Works in batch | Main rejected grouped CLI scale edits and left both clips at 100. The combined build set both to 150, rejected an edit with a missing clip without changing either scale, and restored both to 100 in one undo. |
| [#4729](https://github.com/storytold/filmcraft/pull/4729) | `be09f2ee0a4d4351da12a4f6d5cd3a9dc7b63700` | 45 | Works in batch | Main panicked on a short source buffer. The combined build converted its complete rows and left the other rows untouched. Both builds matched the reference color formulas on the tested complete frames. For 1080p RGBA conversion, medians from three interleaved runs per build with fixed CPU affinity were 12.01 → 6.30 ms with one Rayon thread and 3.52 → 2.11 ms with four. |
| [#4736](https://github.com/storytold/filmcraft/pull/4736) | `84de10789be47d218a70ab3b2abc6f69616340b0` | 41 | Works in batch | Main exposed no X and Y controls for the Color Grading wheel in Effect Controls. The combined headless UI edited the two axes individually and read back the expected parameter values. |
| [#4838](https://github.com/storytold/filmcraft/pull/4838) | `90ede173c3c47a65f4b6116e5fab2fe45e9b1430` | 44 | Works in batch | Neither monitor showed the expected flag on the marked frame on main. The combined headless UI flagged the current marker in the Source and Program monitors and checked flag visibility against playhead position. |
| [#5105](https://github.com/storytold/filmcraft/pull/5105) | `0956f066a774e3563e2ca856c570cc60310a8a09` | 43 | Works in batch | Main rejected the CLI multi-path LUT import. The combined build rolled back the request with a missing file, imported two unique LUTs from three paths, reused the duplicate, and removed both imported LUTs with one undo. |
| [#5247](https://github.com/storytold/filmcraft/pull/5247) | `3d86ec371f34296abc519bcf2f5df9a6ae7b14a1` | 42 | Works in batch | Main routed five tested Effect Controls shortcut cases to timeline behavior, including removing the selected clip or caption on Cut. The combined build cut, copied and pasted effects or Motion as expected, preserved the clips and caption, and passed the two Delete and transition-selection controls that also passed on main. |
| [#5323](https://github.com/storytold/filmcraft/pull/5323) | `ce83d1a70c718625cfed0e709d0926eb9e98051c` | 41 | Works in batch | The baseline CLI reported that effects.reorder was unknown. The baseline headless fixture stopped at a renamed control ID. The combined UI checks confirmed reordering on drag release, separate headers for duplicate effects and Alt-arrow moves with focus retained. |

## Local merge notes

- **Batch 41.** #5247 conflicted with #5323 in `crates/engine/src/lib.rs` and `crates/ui-egui/tests/it/main.rs`. It moved to Batch 42.
- **Batch 43.** #4694 conflicted in `crates/ui-egui/README.md`. The resolution kept the current documentation and added the PR’s selected clip parameters section.
