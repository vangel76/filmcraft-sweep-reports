# FilmCraft sweeps 16–20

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
| 16 | Panel menus and timeline divider | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `67f586a4d30ad5d73113f6062837eafc0b3ba5bf` | 2 | 2 | 0 | 0 |
| 17 | Codec seeking and read recovery | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `687f94b296b9d94d726a491c4eac9f84169fd3b6` | 3 | 3 | 0 | 0 |
| 18 | Shift-Razor test target integration | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `74d38a613bcd3b046907e80cdfe8652c6c844f20` | 1 | 0 | 1 | 0 |
| 19 | Panel menus, Effect Controls and window chrome | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `a5dba64297285610f1b828b60ff71934670b3184` | 5 | 5 | 0 | 0 |
| 20 | APV indexing and H.264 seek accuracy | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `23179ec41fa4476ed9a2032fc2f4692420ac11a4` | 2 | 2 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#4810](https://github.com/storytold/filmcraft/pull/4810) | `51d022d15c53a1cd34d9aa3d1f63c2e572a0e857` | 16 | Works in batch | Headless timeline drag starting two points above the divider reduced V1 track height from 24 to 22 points on main. In the batch, drags one and two points above the divider moved it while preserving track heights. Resizing between V1 and V2 still worked. |
| [#4811](https://github.com/storytold/filmcraft/pull/4811) | `0079e87cec80e48f913c962992aae53a18968c7e` | 19 | Works in batch | Headless Panel menu tests: on main the Project menu stretched across the Timeline, intercepting an outside click. In the batch, each panel menu used its own content width. Both the Timeline click and Escape closed the Project menu. |
| [#4845](https://github.com/storytold/filmcraft/pull/4845) | `8bdd8e6d63bf30e18e67a36e4f51860bc3051500` | 20 | Works in batch | H.264 open-GOP seek test with FFmpeg as the independent pixel reference. On main, a seek to frame 39 differed by up to 128 sample values. The batch matched the reference on all tested seeks. The closed-GOP and IDR controls passed on both builds. |
| [#4939](https://github.com/storytold/filmcraft/pull/4939) | `26247e02c57ebf60cb850d6a7e012e81b1935a5c` | 19 | Works in batch | Headless Effect Controls test: dragging past the ruler edge landed one frame after the clip on main. In the batch, both a click at the edge and a drag past it stopped on the clip's last frame, and the handle disappeared beyond the clip. |
| [#4959](https://github.com/storytold/filmcraft/pull/4959) | `35f3e34d386aca70fe30db64f4d2d9d5eb3ea231` | 18 | Fails in batch | The required headless Release test target failed to compile after the local merge. The merged caption_razor_ui.rs uses Rect and pos2 without importing them. A standalone merge of this PR into the same main commit produces the identical test file. The Shift-Razor runtime cases remain untested. |
| [#4989](https://github.com/storytold/filmcraft/pull/4989) | `5194767767aa85bd4cc39b3d64f722dba8e9a328` | 19 | Works in batch | Headless graphics properties test: on main the Responsive Design – Time roll controls vanished when a layer was selected. The batch kept the controls available with a layer selected. |
| [#4998](https://github.com/storytold/filmcraft/pull/4998) | `63fc689fc9b9e375f759bcf69bdb689714f157a4` | 19 | Works in batch | Headless fullscreen test: on main the second toggle still returned true, and the second header click failed to request exit. The batch issued enter and leave in sequence through both entry points. |
| [#5000](https://github.com/storytold/filmcraft/pull/5000) | `69e7cd3f86e0d45bcaf5bc7c73dbc18df4b7a5dc` | 19 | Works in batch | Headless narrow header test: main let Help overlap the Discord button by about 39.3 points. The batch prevented overlap across tested widths. The wide-window control displayed all menus on both builds. |
| [#5009](https://github.com/storytold/filmcraft/pull/5009) | `235a73234f503144043f8b86bf29a474e63508a8` | 17 | Works in batch | MPEG-2 MXF test with a rewrapped excerpt and missing temporal index offsets. Main reported 242 frames where 240 were expected. The batch reported 240 and matched the original camera file in presentation order across sequential and randomized reads. |
| [#5017](https://github.com/storytold/filmcraft/pull/5017) | `fa0fa93e537de47526b613ff7eb6de2ad9d64b83` | 17 | Works in batch | Matroska Opus test with a transient read error during open. Main returned audio with 287,736 differing samples in channel 0 at one injected read. In the batch, each injected I/O failure either returned an error or produced audio identical to the clean reference. Simulated deferred reads set the retry signal. |
| [#5018](https://github.com/storytold/filmcraft/pull/5018) | `da3f87ff7d3070c111797b889240f8c2bde95755` | 17 | Works in batch | AAC pre-roll test with a transient packet read failure. A repeated MP4 seek on main returned 1,848 differing samples. In the batch, retries converged to the clean reference for MP4 and Matroska, including the simulated deferred read. |
| [#5106](https://github.com/storytold/filmcraft/pull/5106) | `771e41bc898e90eba2700901d51961911816fdbd` | 16 | Works in batch | Headless Panel menu test: main left a 4-point gap between consecutive menu items and gave them different widths. The batch drew contiguous rows of equal width. |
| [#5221](https://github.com/storytold/filmcraft/pull/5221) | `64b33e59e84d69e0219bc6bc38fbed3be759889f` | 20 | Works in batch | Focused APV test for the indexing refactor. Both builds read a bare access unit and returned the same complete two-picture prefix before a truncated tail. The checks covered file and memory opens, different decoded frames, and a seek past the prefix holding the final image. |

## Local merge notes

- **Batch 18.** Git merged #4959 automatically. The merged test then failed to compile because it lacked the `Rect` and `pos2` imports. The other two PRs in the combined build, #5106 and #4810, were tested in Batch 16.
