# FilmCraft sweeps 116–120

- **Works in batch** means the paired checks confirmed the intended behavior.
- **Fails in batch** means the combined build failed to compile or failed a targeted runtime check.
- **Inconclusive** means the available evidence did not establish a verdict.

## Tested builds

| Batch | Area | Baseline commit | Combined commit | PRs tested | Works | Fails | Inconclusive |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 116 | Timeline and caption command time validation | `99073f6e407140f9da3850a7d376de7d44d14a18` | `4a6cc915a12c72c274fb66ba668c3aa61b635002` | 1 | 1 | 0 | 0 |
| 117 | CPU motion tracking foundation | `99073f6e407140f9da3850a7d376de7d44d14a18` | `6de8006f5a005e35a504920eaf45b8c2cedf2ca8` | 1 | 1 | 0 | 0 |
| 118 | Vertical frame size | `99073f6e407140f9da3850a7d376de7d44d14a18` | `db5eac2359692482c680bcf125b7855eaba448aa` | 1 | 0 | 1 | 0 |
| 119 | Signed J/L shuttle through zero | `99073f6e407140f9da3850a7d376de7d44d14a18` | `bcfd091aea897f678f7bcac43612835167f3e9d7` | 1 | 1 | 0 | 0 |
| 120 | Playback audio buffering | `99073f6e407140f9da3850a7d376de7d44d14a18` | `5eefe91d5a5be0ecf2ea14912efed8bcf361fc45` | 1 | 1 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations | Images |
| --- | --- | --- | --- | --- | --- |
| [#2678](https://github.com/storytold/filmcraft/pull/2678) | `17fa9de7f7da14d10b196dbee781012927c6932e` | 117 | Works in batch | The production CPU tracker fitted a valid two-point translation in both builds. It returned a spurious transform from two source points and one destination on main. The batch rejected the incomplete fit. Batch-only tracker checks split the trajectory at a missing frame and retained 14 parallax-consistent tracks while rejecting four independently moving tracks. |  |
| [#2770](https://github.com/storytold/filmcraft/pull/2770) | `1d593d0474bb055b5f573c151577b81650a95246` | 119 | Works in batch | With L, L, J, J, main returned 1×, 2×, −1×, −2× on the Source monitor. The combined signed setting returned 1×, 2×, 1×, 0× on Source and Program, paused there, and the next J gave −1×. The existing default shuttle behavior also passed on both builds. Export preview play, step and scrub kept their existing behavior on both builds. |  |
| [#4015](https://github.com/storytold/filmcraft/pull/4015) | `d3ea7e26bc0ab96bcf07a07bf2534cdbaeb0f127` | 116 | Works in batch | Main treated a time object as omitted and replaced the frame-zero clip. It also accepted an invalid frame beside valid ticks and created a caption at the playhead. The batch rejected those calls, preserved the original clip and history, and left caption tracks empty. Valid seconds placed the second clip at frame 48. A null time with frame 24 sought to one second, and a string startSeconds got an error naming that key. |  |
| [#5162](https://github.com/storytold/filmcraft/pull/5162) | `4bf7320aec76b54b514bc442eec70c877ad60a50` | 120 | Works in batch | With a controlled producer stall at 48 kHz, each playback callback dropped 3,072 frames initially. Main refilled nine blocks and supplied 9,216 of 14,336 frames on the next callback. The batch refilled 18 blocks, supplied all 14,336 frames, and recorded only the initial underrun. |  |
| [#5367](https://github.com/storytold/filmcraft/pull/5367) | `3a89559012ebef9be1d37bb3df70b890574c941b` | 118 | Fails in batch | Main lacked the frame-size commands and exported 1920 × 1080. The combined draft listed five presets and rendered distinct Fit and Fill 1080 × 1920 frames. It rejected 4 × 4 without changing output, and Undo restored the original pixels. Both resize replies incorrectly reported scaled: 0 because the underlying command returns a clips array. The runtime assertion on the transformed clip count failed. | <a href="images/batch-118/5367/main-landscape.png" title="Pinned main landscape"><img src="images/batch-118/5367/main-landscape.png" alt="Pinned main landscape" width="110"></a> <a href="images/batch-118/5367/batch-vertical-fit.png" title="Batch vertical Fit"><img src="images/batch-118/5367/batch-vertical-fit.png" alt="Batch vertical Fit" width="110"></a> <a href="images/batch-118/5367/batch-vertical-fill.png" title="Batch vertical Fill"><img src="images/batch-118/5367/batch-vertical-fill.png" alt="Batch vertical Fill" width="110"></a><br>Main renders the original landscape sequence. The batch renders different vertical Fit and Fill frames even though both resize replies incorrectly report zero scaled clips. |

## Local merge notes

- **Batch 116.** The conflict in clip_ops/video_options.rs retains main’s existing timecode length guard, followed by the PR’s fallible time helper call. The voiceover.rs conflict retains main’s document-epoch cleanup, followed by the PR’s fallible pending-stop selection. No code outside these hunks was edited during the merge.
- **Batch 116.** The reused pinned main CLI and combined CLI use the locked Release profile. Both received identical command JSON with deterministic generated color mattes in a fresh scratch profile. The test observed clip ranges, edit history, caption tracks, valid time positioning and error text.
- **Batch 117.** This open draft supplies the first tracking foundation for Warp Stabilizer. The tests exercised the locked Release render library and synthetic scene fixtures. The later editor workflow was outside this draft.
- **Batch 117.** The isolated local merge combined both entries in contributors/people.toml. The same test-only fit assertion was applied to each tree.
- **Batch 118.** This draft merged cleanly. The check covered CPU Frame Size commands and Program-frame rendering.
- **Batch 118.** The baseline CLI checksum matches Batch 103 at the same main commit.
- **Batch 118.** The Program frame after an invalid size was byte-for-byte the Fill frame. The Program frame after undoing both operations matched the baseline frame. The clips-array versus numeric-count mismatch in the command reply remains.
- **Batch 119.** The conflict in crates/ui-egui/src/menus.rs was two helpers added at the same boundary. The local merge retained main’s export_preview_command and the PR’s jkl_speed as separate functions. Both calls are kept in the combined dispatcher.
- **Batch 119.** Both Release tests use the same headless framework initialization. The baseline overlay lets the playback fixture continue if the new preference is unavailable so it can read actual J/L results. A separate default-mode test and Export preview transport control run on both builds.
- **Batch 119.** The pinned baseline Cargo invocation emitted the requested Release integration executable. Its sibling lib test target returned E0063 for an unrelated TextProps fixture missing tate_chu_yoko. The paired comparison executes the successfully emitted integration binary directly and records its checksum.
- **Batch 120.** The standalone local merge was conflict-free. The same test-only fixture invoked the production desktop audio callback in both locked Linux Release UI library builds.
- **Batch 120.** The verdict covers the CPU audio buffering change and its synthetic device demands. Native audio backend and GPU adapter changes were outside the probe.
