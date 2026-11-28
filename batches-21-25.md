# FilmCraft sweeps 21–25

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
| 21 | Media import at startup and project close | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `f19ae7cea20d3b3e54316ac939f495e85478f1f7` | 2 | 2 | 0 | 0 |
| 22 | Curve editing, keyframes and track heights | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `57848ba3a5497e501d5e2a52074669e13145fa90` | 3 | 2 | 1 | 0 |
| 23 | Timeline selection and CLI preset persistence | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `f3c7017af7eb316a66eb1abf93500c91e8fbfad7` | 2 | 2 | 0 | 0 |
| 24 | CLI saves and caption boundaries | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `1912e9443a254804a5735732d0f6fd1b30a211dc` | 3 | 3 | 0 | 0 |
| 25 | Media imports and queued export results | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `deb9825fee7b56a8cada7583191cc5e8a0c8df54` | 3 | 2 | 0 | 1 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#4501](https://github.com/storytold/filmcraft/pull/4501) | `e1052d20b413ba6e7dff71d8629d77fac5e2421a` | 24 | Works in batch | FilmCraft CLI at 23.976 fps: main split both clips and captions at the raw 3.5-second position, 889,056,000,000 ticks. The batch aligned both split edges and the second clip's source-in to frame 84 at 889,945,056,000 ticks. This held for seconds and explicit tick inputs. |
| [#4575](https://github.com/storytold/filmcraft/pull/4575) | `e0eca795357e6fa4fc5deb7bd286d0dd77931010` | 24 | Works in batch | FilmCraft CLI rejected the whole SRT import on main because one cue was outside supported bounds. The batch imported the valid cue and reopened the saved project successfully. The import reply still reported two captions even though the stored track held one. |
| [#4600](https://github.com/storytold/filmcraft/pull/4600) | `9a0e1f2d1e3582377339f6df537b9d3e87f054b7` | 24 | Works in batch | FilmCraft CLI: both builds exited 1 after the second command failed and skipped the requested final save. The batch diagnosed the skipped save for both --save and --save-as. An explicit save within the script remained on disk, and --keep-going still saved the completed edit. |
| [#4641](https://github.com/storytold/filmcraft/pull/4641) | `515d8a959e48d820a025c9b341df5c3c4f2d7c32` | 25 | Works in batch | CLI control-channel test: an older failed or offline export made the newly queued export fail on main, and the older path appeared in the diagnostics. The batch reported only the new export's result. Its own failure and offline-media controls still failed. |
| [#4645](https://github.com/storytold/filmcraft/pull/4645) | `db2961c6f917733da961745586a8a6be8e5cb094` | 25 | Inconclusive | Both builds decoded the empty-ID3v2 and stacked-ID3v2 fixtures and returned the expected gapless sample count and original file length. The targeted check did not reproduce the reported failure on main. |
| [#4762](https://github.com/storytold/filmcraft/pull/4762) | `96ae4282d7fb5371d353b33669038c12a2feb3f5` | 23 | Works in batch | FilmCraft CLI: main reported an unknown command for Select Forward and Select Backward. At the frame-48 cut, the batch selected the later clip and caption forward and the earlier clip and caption backward. Explicit time selected both backward at frame 96 and cleared both selections forward. |
| [#4785](https://github.com/storytold/filmcraft/pull/4785) | `fe897adb446621ddb7937f86331b4e16a048abe7` | 25 | Works in batch | The repeated AAF import on main created a (3).wav copy instead of reusing (2).wav. The batch reused the existing extracted audio for both AAF and OMF without rewriting it. A different same-length file stayed intact and forced a new filename. |
| [#4808](https://github.com/storytold/filmcraft/pull/4808) | `248ae832160c01b1181d38a1d7af84612b19d60a` | 23 | Works in batch | FilmCraft CLI: main reported successful preset imports, then a fresh process listed none of them and scanned zero files. The batch persisted the two imports in the data directory, scanned two library files, and listed both imports plus the separately added preset across fresh processes. |
| [#4919](https://github.com/storytold/filmcraft/pull/4919) | `ca9492a42a99d600baa91440057f92309229f146` | 21 | Works in batch | Closing a project on main retained the session's old media pool and current frame server. The batch replaced both, left no other owner of the old frame server, and preserved the proxy preference. |
| [#5011](https://github.com/storytold/filmcraft/pull/5011) | `0d06904e2d27eb9be2989ef0801cebbde0c4e2ac` | 22 | Fails in batch | Headless curve editor test: dragging the white endpoint left the luma curve at [[0, 0], [1, 1]] on main and in the batch. The editor and effect parameter were available, but the expected endpoint movement failed in the combined build. |
| [#5012](https://github.com/storytold/filmcraft/pull/5012) | `37d8208764b9bd5ba5b1c4f08d6c0f60c1d4c8ce` | 22 | Works in batch | Headless Effect Controls test: main added a keyframe at 1,504,430,927,999 ticks, one tick before the out point. The batch put it on the last frame at 1,493,836,344,000 ticks and the next-keyframe control navigated to it. |
| [#5091](https://github.com/storytold/filmcraft/pull/5091) | `53e9e3afcf58cba73a700f83cc7aacdc118aae9b` | 22 | Works in batch | Headless track resize tests: dragging V1 changed V2 from 24 to 39 points on main. Dragging the final audio track also changed A1 from 24 to 39. The batch changed only the selected track and kept contiguous row geometry. |
| [#5299](https://github.com/storytold/filmcraft/pull/5299) | `bd593d00925863004856cd2ac3dc19f1c3b9ea03` | 21 | Works in batch | The startup media-import path on main imported a WAV and marked the clean project edited. The batch imported the WAV while keeping an empty project and the demo clean. It also preserved existing unsaved edits, and a normal import still marked the session edited. |

## Local merge notes

- **Batch 22.** #5091 conflicted in `crates/ui-egui/tests/it/timeline_track_height_ui.rs`. The resolution kept the existing test harness imports and added the PR’s `Queryable` import.
- **Batch 23.** #4808 conflicted in `contributors/people.toml`. The resolution kept the contributor entries from both sides.
- **Batch 25.** #4641 conflicted in `apps/filmcraft-cli/tests/it/cli.rs`. The resolution kept the existing hardware fallback test and the PR’s export queue test.
- **Batch 25.** #4645 conflicted in `contributors/people.toml`. The resolution kept the contributor entries from both sides.
