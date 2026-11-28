# FilmCraft sweeps 26–30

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
| 26 | Color curve interaction and voice-over playback | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `12a79f163c9aeed92a54d7f061967ad7e7b06875` | 2 | 2 | 0 | 0 |
| 27 | MCP contact sheets and semantic edits | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `52ff0ae82a58b302256b8d5d93d8938206911fa6` | 1 | 0 | 1 | 0 |
| 28 | Caption marquee and ruler-marker movement | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `f6678f4ff24daed97fa1b51a197483c862f672cf` | 2 | 2 | 0 | 0 |
| 29 | Failed Save As, filler removal and CLI diagnostics | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `63610c7f80beda032bbd61557525fe83d9073b7c` | 3 | 3 | 0 | 0 |
| 30 | Timeline zoom and linked roll trims | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `e02b9d3eb0e35cfb4fbdec52f1b1bf25228ec607` | 2 | 2 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#4515](https://github.com/storytold/filmcraft/pull/4515) | `78ddef5841bd86fa9c2af566c9c47ef8f9dc570c` | 28 | Works in batch | Headless marquee checks: both builds selected mixed clip/caption boxes and caption-only boxes. Main also selected all three locked captions in the mixed-track case. The batch selected only the unlocked caption. |
| [#4528](https://github.com/storytold/filmcraft/pull/4528) | `dcae3fba5dd8b234b551274d46c4481915097f01` | 27 | Fails in batch | The merged CLI Release build failed compiling filmcraft-automation. Twelve call sites use Tick::as_seconds_f64(), which is missing from the pinned main API. The baseline MCP executable started and inspected the demo. Its tool list had none of the six new tools. The new MCP runtime checks could not start. |
| [#4552](https://github.com/storytold/filmcraft/pull/4552) | `2764ad7d5228722656903ee1e73ee0ff8017aa6e` | 30 | Works in batch | In headless UI checks, keyboard zoom moved the playhead on main by about 16 points alone and 34 points when interrupting a wheel zoom. The combined build kept it anchored in both checks. The wheel-scroll control passed on both builds. |
| [#4555](https://github.com/storytold/filmcraft/pull/4555) | `4eedff81c24e1a04edb814eab9f765f8958c0200` | 30 | Works in batch | Main moved the linked sound boundary during an Alt-roll video preview. The combined build kept sound in place during preview and after release. Plain linked and unlinked rolls behaved as expected on both builds. |
| [#4557](https://github.com/storytold/filmcraft/pull/4557) | `3043e5b18b9d58c57d0ff0c54321728058391f34` | 28 | Works in batch | Headless ruler drag checks: the markers stayed near their original two-second positions on main. The batch moved a range marker while preserving its duration, clamped a leftward drag at frame zero, and snapped a marker drag to the frame nearest the off-frame target. |
| [#4601](https://github.com/storytold/filmcraft/pull/4601) | `273da77ede6b716438768cee6806652159b6f075` | 29 | Works in batch | The FilmCraft CLI accepted the misspelled file.newBin parameter on main and emitted no warning. The combined build emitted the expected warning with the accepted parameter names, and a valid invocation emitted no warning. |
| [#4633](https://github.com/storytold/filmcraft/pull/4633) | `b80308efa55ca805a289f4500d2b6454a3075814` | 29 | Works in batch | The transcript command reported zero removals on main. The combined build removed the zero-length filler and verified the expected remaining transcript. |
| [#4650](https://github.com/storytold/filmcraft/pull/4650) | `7ebce6c646146b9a81da19b4afbd002972f45351` | 29 | Works in batch | The engine accepted the Save As destination as invalid on both builds. Main nevertheless changed the open project name to Renamed. The combined build preserved both the project and root bin names. |
| [#4938](https://github.com/storytold/filmcraft/pull/4938) | `671ed213fcd30ba05c347d20605e8e6c3602c598` | 26 | Works in batch | Headless Color Grading check: main's drag at the plot's top-right corner left both luma points unchanged. In the batch, the same drag moved the white endpoint below 0.9 and kept the original number of points. |
| [#5104](https://github.com/storytold/filmcraft/pull/5104) | `e8479ebd557ba67f0ccb14b94e6c1c94d0f61f62` | 26 | Works in batch | Playback mixer test: main had no playback-mute preference and remained audible during voice-over capture. In the batch, enabling the preference zeroed the playback samples during capture and the same callback resumed audio on stop. The off control stayed audible, and project and undo state were preserved. |

## Local merge notes

- **Batch 28.** #4557 conflicted in `crates/ui-egui/tests/it/marker_edit_ui.rs`. The resolution kept the existing test harness and added the PR’s marker drag test imports.
- **Batch 30.** #4552 conflicted in `crates/ui-egui/tests/it/timeline_scroll_ui.rs`. The resolution kept the existing test harness imports and added the PR’s `min_pps` import.
