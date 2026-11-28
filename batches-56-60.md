# FilmCraft sweeps 56–60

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
| 56 | Timeline paging, markers, quit dialog and bin drags | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `81c86576601dc6c3ebbfb8e924bec0eb53414fe1` | 5 | 4 | 1 | 0 |
| 57 | Audio sync, clip placement, timecodes and marker export | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `2283aeb323e1fe1ad8841c4ef7cf9748a31e5a7a` | 6 | 6 | 0 | 0 |
| 58 | CLI jobs, clip flags, project links and export source protection | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `a5ed264dc3781e0e6da46648c84259edaf65a598` | 5 | 5 | 0 | 0 |
| 59 | CPU audio, scaling, nested rendering and transitions | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `eddab1df05f797df988a2c255bb06a3e9b6840dc` | 5 | 3 | 0 | 2 |
| 60 | Prompter, marker recording, Home and transport | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `9162e631754016f7e8a206a2b1f8f1bd2aab3239` | 6 | 6 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#3589](https://github.com/storytold/filmcraft/pull/3589) | `d29b2737a45a6b0dc0ca642fdb3fec4f90c29494` | 60 | Works in batch | The opposite Source shuttle key jumped to −1× on main when +4× was expected. The combined headless transport stepped down speed before reversing and passed the forward and reverse controls. |
| [#3660](https://github.com/storytold/filmcraft/pull/3660) | `c4fed6f5ab87c8ca30e8f0920d0b8128e4da5c3d` | 58 | Works in batch | Main exported over the imported WAV and changed its bytes. The combined CLI refused to export over that source and its SHA-256 digest stayed unchanged. |
| [#3703](https://github.com/storytold/filmcraft/pull/3703) | `ab2bf38399db24af7c28d1f07fd1dbd77aa5e120` | 60 | Works in batch | The timeline scale on main stayed at 50 on the tested Ctrl-wheel pinch. The combined UI zoomed on the pinch, and both builds retained horizontal scrolling for a mostly sideways swipe. |
| [#3950](https://github.com/storytold/filmcraft/pull/3950) | `460625e33139221e6cdd07ecc49679a0723f17d9` | 56 | Works in batch | At an existing marker, Add Marker on main failed to open the edit dialog. The combined UI opened the existing marker’s dialog and both builds still added a marker at an unoccupied position. |
| [#3956](https://github.com/storytold/filmcraft/pull/3956) | `82718a3991952b355ceb62e7ee856aaa0c90bf7d` | 56 | Fails in batch | The headless Release target failed to compile because the new modal test calls Driver::new(), which the auto-merged driver lacks. The same test file resulted from a standalone merge. The modal runtime check could not run. |
| [#3957](https://github.com/storytold/filmcraft/pull/3957) | `414bdb3a441c377d967378974b9c1bdb0969f131` | 57 | Works in batch | Main left the selected clip at its old length and missed the expected ripple positions. The combined Speed/Duration command applied the typed duration across the selected clips and moved later clips as expected for a longer edit. |
| [#3962](https://github.com/storytold/filmcraft/pull/3962) | `b8942beca1e34cb50e660df7e5ed3aa7cf439635` | 57 | Works in batch | Main rejected the valid source-relative timecode and accepted the out-of-range source-in control. The combined timeline placement resolved the valid timecode from the source start and rejected the out-of-range request. |
| [#3975](https://github.com/storytold/filmcraft/pull/3975) | `b1738494e54555026844246e3683381327541443` | 60 | Works in batch | The new regression test ran on both builds and confirmed that the active loop button uses the accent color. |
| [#3981](https://github.com/storytold/filmcraft/pull/3981) | `fb760931b42ecdf1fb6f70d6704e207c25e3b79f` | 58 | Works in batch | Main rejected the clip.mute and clip.solo commands. The combined CLI accepted both and the saved project contained both flags on the targeted video clip. |
| [#4007](https://github.com/storytold/filmcraft/pull/4007) | `e8975322c138372a11970414439dad12ce1467da` | 58 | Works in batch | Main replaced the project symlink and neither new bin reached the target. The combined CLI preserved the link and both Save and Save As wrote their changes to the target project. |
| [#4035](https://github.com/storytold/filmcraft/pull/4035) | `d8aad025f6c0060b9342de628f7934a03f2a4b0d` | 57 | Works in batch | Main omitted the count of replaced Volume keyframes in the ducking command result. The combined engine returned the expected replacement count. |
| [#4077](https://github.com/storytold/filmcraft/pull/4077) | `6315897f4955855a606da5cea175906d619a7079` | 59 | Inconclusive | Both builds kept the generated letterbox bars outside the checked portrait window. The fixture did not establish a behavior difference. |
| [#4080](https://github.com/storytold/filmcraft/pull/4080) | `4708db2bfd51961527d408402cd5a1b166584b04` | 57 | Works in batch | Main moved two clips even though only the camera had a reliable audio match, and its reported start disagreed with the landed frame. The combined command left unrelated music in place and reported the landed frame and time. |
| [#4097](https://github.com/storytold/filmcraft/pull/4097) | `dcc5afa966189b3d13201c0ede8aa53e73770222` | 57 | Works in batch | Main imported both FFmpeg-generated MOVs without recording the reel. The combined import stored A001 as Tape Name on the clip that named it, left the other blank, and retained the name through undo and redo. |
| [#4144](https://github.com/storytold/filmcraft/pull/4144) | `e50e9f8ce9dcca94522282b763ee370cd7be9304` | 58 | Works in batch | The CLI on main returned successfully with the Project Manager copy present and the queued WAV absent. The combined CLI returned after both the collected project and a WAV larger than its header had been written. |
| [#4154](https://github.com/storytold/filmcraft/pull/4154) | `3a22ac63a81d7faf227d9e236293a39329e9360b` | 58 | Works in batch | With the target project’s lock held, main saved through a link in another folder without waiting for that lock. The combined CLI reported waiting and saved successfully after release. |
| [#4169](https://github.com/storytold/filmcraft/pull/4169) | `609327c84483c247f00a050963518fc5b0249266` | 60 | Works in batch | Main stayed in Import after a Home drop. The combined UI switched to Edit, imported the still into the bin and created no sequence or placement. |
| [#4219](https://github.com/storytold/filmcraft/pull/4219) | `a2ea971154c2bb3c26f49208e4412224375a2e29` | 59 | Works in batch | The controlled nested render issued 16,384 source lookups on main. The combined CPU renderer stayed within the fixture’s 8,192-lookup bound and reported budget exhaustion. |
| [#4246](https://github.com/storytold/filmcraft/pull/4246) | `9144bca882226b80f845f18fa08c96488adf41dd` | 59 | Works in batch | At 0.7777×, the samples on main changed when the same read was split into 333-sample chunks. The combined mixer produced identical samples across the tested chunk sizes and matched the expected interpolated samples for forward and reverse playback. |
| [#4268](https://github.com/storytold/filmcraft/pull/4268) | `b6e2121d5cd834094ba31dae76de0d2c1df810ec` | 59 | Inconclusive | Both builds passed the enlarged-camera layer and shortcut assertions. This check did not measure how much of the source frame each build converted. |
| [#4312](https://github.com/storytold/filmcraft/pull/4312) | `7a670438f6b20d8df6b0f808a3382be99b608c94` | 56 | Works in batch | Page Down moved the main timeline less than the visible width, and a page request during wheel zoom was lost. The combined check advanced a full screen, including during the zoom. |
| [#4338](https://github.com/storytold/filmcraft/pull/4338) | `d73ee97112c74ce3123f0b41441c9b5c19df7abd` | 57 | Works in batch | Main exported zero Duration Frames for a marker spanning adjacent timecodes at 11 fps. The combined marker CSV duration matched the displayed start and end timecodes. |
| [#4347](https://github.com/storytold/filmcraft/pull/4347) | `326f927b6151f27dc560cec4e2c091a93915f95d` | 56 | Works in batch | Main exposed a tooltip for a marker with neither author nor comment. The combined Markers panel showed a tooltip only when the marker had information to display. |
| [#4462](https://github.com/storytold/filmcraft/pull/4462) | `ab26f4b5c535a6940fa0ef68feb980c3a55fab1e` | 56 | Works in batch | The List and Icon view drag-to-bin coverage passed on both builds. In the additional check, main exposed no zero-height card for the harness to target. The combined build exposed the clipped card with zero height and rejected click and drag requests targeting it. |
| [#4479](https://github.com/storytold/filmcraft/pull/4479) | `9509f62fd6812cd8775b5081f0c971c54786531f` | 59 | Works in batch | For a Rec. 709 Cross Dissolve from encoded 1.0 to 0.2, main produced a midpoint of 0.7462. The combined renderer produced the expected encoded midpoint of 0.6 within tolerance. |
| [#5267](https://github.com/storytold/filmcraft/pull/5267) | `2d25ecc06b9c99cf7a529b0c76d48ff5567883c4` | 60 | Works in batch | Main exposed no Record Voice-over action in the marker menu. The combined UI honored range start and punch-out from Timeline and Markers menus, named the take by its marker, and did not start recording for a point marker. |
| [#5268](https://github.com/storytold/filmcraft/pull/5268) | `f1f051226b1de30cee65c601ec1361f931b642b7` | 60 | Works in batch | Main reported that view.prompter was unknown. The combined headless UI kept the prompter off initially, toggled it through the View command, and followed the playhead through points and sections. |

## Local merge notes

- **Batch 56.** Git merged #3956 automatically. After its new test blocked compilation, the other four PRs ran with the baseline clip dialog test file restored as a test-only overlay. All five PRs remained in the combined application code.
