# FilmCraft sweeps 01–05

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
| 01 | Timeline editing | `a9429d82d2e5b87539eb38926d5fc0f2ddcd7724` | `0161ad982cd56b78f1aa6a24b888245bc5fda419` | 5 | 5 | 0 | 0 |
| 02 | Captions | `a9429d82d2e5b87539eb38926d5fc0f2ddcd7724` | `6413744aa74b60014f815628ede9b9cece964b32` | 4 | 4 | 0 | 0 |
| 03 | Media files and export | `a9429d82d2e5b87539eb38926d5fc0f2ddcd7724` | `24a577b9bb43062b5a62773ead8602195393391c` | 3 | 3 | 0 | 0 |
| 04 | Export destinations and overlays | `a9429d82d2e5b87539eb38926d5fc0f2ddcd7724` | `5129d01d953238ed7fdd30999ae7df471e7b4c2c` | 2 | 2 | 0 | 0 |
| 05 | Headless UI interactions | `a9429d82d2e5b87539eb38926d5fc0f2ddcd7724` | `8f5619384a58e58ea02060996b857abb3a7174fe` | 7 | 7 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations | Images |
| --- | --- | --- | --- | --- | --- |
| [#4944](https://github.com/storytold/filmcraft/pull/4944) | `f4ab3c4bc9c72bf77e70f6333c72f951176316c3` | 04 | Works in batch | While the same PNG sequence export was still active, main imported and relinked its last output path through a `..` alias. The batch rejected both with the export-in-progress error. An unrelated import still succeeded. |  |
| [#5116](https://github.com/storytold/filmcraft/pull/5116) | `09f50cdf38c02ef7fe7eee6068aa111a5f4fd9a0` | 01 | Works in batch | FilmCraft CLI `trim.rippleNext` and `trim.ripplePrevious`: main left a marker in the removed span and the later marker at frame 120. The batch deleted the in-span marker and moved the later marker to 96 in both directions. |  |
| [#5117](https://github.com/storytold/filmcraft/pull/5117) | `164610093b4605d7cca36ec3f949526fb7d45a90` | 01 | Works in batch | FilmCraft CLI `clip.insertFrameHoldSegment` with marker ripple enabled: main left the markers at and after the playhead in place. The batch shifted both by the inserted duration and kept the earlier marker fixed. |  |
| [#5118](https://github.com/storytold/filmcraft/pull/5118) | `561acc0e351f5ca7c2723f612ff88aa383d4424d` | 01 | Works in batch | FilmCraft CLI frame hold with `seconds: 1`: main inserted at one second. The batch inserted at the earlier playhead with a one-second frame-rounded duration. With #5117 active, markers also moved from the correct insertion point. |  |
| [#5119](https://github.com/storytold/filmcraft/pull/5119) | `5448961f6a4a21d9a9c80ffc478dba3311b6cd58` | 01 | Works in batch | FilmCraft CLI `clip.speedDuration` at 50% and 200%: the late marker stayed at frame 120 on main and moved to 168 or 96 in the batch. The batch removed markers in the old tail. Both disabled-ripple controls passed on both builds. |  |
| [#5128](https://github.com/storytold/filmcraft/pull/5128) | `f42795e9d0527837b4fed41a7ea12f5b1096a2b6` | 05 | Works in batch | Headless UI: double-clicking a text layer neither selected its text nor opened a closed Program panel on main. Both actions passed in the batch. |  |
| [#5142](https://github.com/storytold/filmcraft/pull/5142) | `1099b3139f7ac30977cec341fbecc80c65006569` | 03 | Works in batch | FilmCraft CLI probing opened the 24 px case variant on main. The batch opened the exact selected 16 px file. Both reported the existing frame gap. | <a href="images/batch-03/5142/main-selected.png" title="Main selected shot01.PNG (24 × 24)"><img src="images/batch-03/5142/main-selected.png" alt="Main selected shot01.PNG (24 × 24)" width="110"></a> <a href="images/batch-03/5142/batch-selected.png" title="Batch selected shot01.png (16 × 16)"><img src="images/batch-03/5142/batch-selected.png" alt="Batch selected shot01.png (16 × 16)" width="110"></a><br>These are the archived fixture PNGs selected by each recorded CLI probe. Main selected the uppercase-extension sibling. The combined build opened the exact lowercase path. Both probes reported the same missing sequence frame. |
| [#5144](https://github.com/storytold/filmcraft/pull/5144) | `cb4682b6d7196179216e7dfbdc24fe883027a00f` | 02 | Works in batch | FilmCraft CLI. Both invalid formats wrote files on main. The batch rejected both and wrote neither file. Valid WebVTT export passed on both. |  |
| [#5187](https://github.com/storytold/filmcraft/pull/5187) | `0dcefa64fafb91cc8179d0e489e0e236ca2fc9d4` | 02 | Works in batch | Native Release test. On main, the caption box ended at row 496 versus the requested margin at 496.8. In the batch, the margin assertion passed at all three outline widths. |  |
| [#5200](https://github.com/storytold/filmcraft/pull/5200) | `8bcaf5c270ded8f4675493380b5e594abfbce3f9` | 03 | Works in batch | FilmCraft CLI estimated 69,997 bytes on main. The batch estimated 196,608 bytes, matching the 24 encoded video packets measured independently with ffprobe. |  |
| [#5202](https://github.com/storytold/filmcraft/pull/5202) | `da6b407af07fbc57f959b18c861d5cda8c4295c6` | 03 | Works in batch | Main reported an unknown command. The batch wrote five sorted chapters, including elapsed hours, fallback titles and a multiline title normalized to one line. |  |
| [#5235](https://github.com/storytold/filmcraft/pull/5235) | `bd7c9ab045149079928437b49dd41699d39389b6` | 05 | Works in batch | Headless UI: an item on the timeline lacked its Used chip on main. In the batch, the chip tracked timeline use in List and Icon views. |  |
| [#5244](https://github.com/storytold/filmcraft/pull/5244) | `481f6fced6801530b126cd8eba092a16c1c7308e` | 05 | Works in batch | Headless UI: the Source monitor had no drop target on main. In the batch, dropping a Project item opened it, and dropping on the Program monitor left the Source monitor unchanged. |  |
| [#5245](https://github.com/storytold/filmcraft/pull/5245) | `7778e7c5d6e26007929ff3d294806af5992ae069` | 02 | Works in batch | FilmCraft CLI. Main did not recognize the command. The batch selected the caption at its start and within its span, kept the playhead fixed, and preserved the selection in a gap. |  |
| [#5246](https://github.com/storytold/filmcraft/pull/5246) | `2fef88a9122aecc1539e57e49dc8fff1c711c93d` | 05 | Works in batch | Headless UI: the font picker kept unrelated fonts after typing Noto Serif on main. In the batch it filtered to the matching family and selected it. |  |
| [#5248](https://github.com/storytold/filmcraft/pull/5248) | `b99eb513281022e5c9f7c9c995c4fa4a34d2dd68` | 05 | Works in batch | Headless UI: dropping a Project item onto Up left it in its old bin on main. In the batch the item moved out of that bin. |  |
| [#5250](https://github.com/storytold/filmcraft/pull/5250) | `bd4dcec8f4324d86246b3d845cb7ebccbaf280a7` | 05 | Works in batch | Headless UI: narrowing the export frame left its height at 1080 on main. In the batch, linked dimensions preserved aspect ratio and even height. Unlinking allowed independent changes. |  |
| [#5274](https://github.com/storytold/filmcraft/pull/5274) | `b01ceb000b467f288ac38d22e792ad0c55a871e5` | 02 | Works in batch | Native Release test. Main panicked on a 1 px frame. The batch handled heights 1, 2, and 3 and drew the caption at height 4. |  |
| [#5298](https://github.com/storytold/filmcraft/pull/5298) | `3da338c45dbb01c96d621d6363e0a4b9eddf2a44` | 01 | Works in batch | FilmCraft CLI `timeline.trim`: the unlocked, sync-locked caption stayed at frame 64 on main and moved to 68 then 62 in the batch. Locked and unsynchronized tracks stayed at 64. |  |
| [#5300](https://github.com/storytold/filmcraft/pull/5300) | `0af3bde1dfcb9e95c682e9bf0251cffc725eb3c4` | 05 | Works in batch | Headless UI across supported languages: on main, the German Send to Queue label measured 159 px in a 122 px button. Both buttons fit all the labels in the batch. |  |
| [#5327](https://github.com/storytold/filmcraft/pull/5327) | `f0ddbfca4d07918e734e587bef2eee51d2933b0e` | 04 | Works in batch | The CLI exported one frame with each of three overlays. On main, the EXIF Orientation 6 image matched the untagged sideways image. In the batch, its output PNG matched the pre-rotated upright reference byte for byte. | <a href="images/batch-04/5327/main.png" title="Main export"><img src="images/batch-04/5327/main.png" alt="Main export" width="110"></a> <a href="images/batch-04/5327/combined.png" title="Combined export"><img src="images/batch-04/5327/combined.png" alt="Combined export" width="110"></a> <a href="images/batch-04/5327/upright-reference.png" title="Upright reference"><img src="images/batch-04/5327/upright-reference.png" alt="Upright reference" width="110"></a><br>FilmCraft exported the same EXIF-tagged overlay sideways on main and upright in the combined build. The combined frame matched the upright reference byte for byte. |

## Local merge notes

- **Batch 05.** Merging #5248 and #5235 encountered overlapping test additions in `crates/ui-egui/tests/it/project_panel_ui.rs`. Each resolution kept the tests from both sides.
