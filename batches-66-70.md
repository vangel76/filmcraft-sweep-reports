# FilmCraft sweeps 66–70

## How we test

A **batch** is one test build of FilmCraft with a group of pull requests merged locally into a fixed `main` commit. The **baseline** is that same `main` commit. Both builds use Cargo's Release profile with `--locked` on Linux. Each PR row names its exact tested commit and the batch that contains it.

Once the required test target builds, each PR gets a targeted runtime check for the behavior it changes. We run FilmCraft CLI commands against controlled projects and media, then check the resulting edits, output files or errors. Where needed, headless UI tests drive controls or focused Rust tests check behavior such as caption placement. The last column shows what happened on each build.

- **Works in batch** means the baseline showed the expected old behavior and the combined build showed the intended behavior in the listed checks. For a test-only PR, the row can record that the added regression check passed on both builds.
- **Fails in batch** means a required test target failed to build or a valid runtime check showed that the intended behavior failed in the combined build.
- **Inconclusive** means the check could not establish a reliable verdict.

The three verdict counts add up to **PRs tested**. Each tested PR counts once per batch. Use the verdicts to prioritize merge review for the tested commits. Their scope is the listed scenarios on Linux with those PRs combined. Standalone PR behavior, other platforms and release packaging require separate evidence.

## Tested builds

| Batch | Area | Baseline commit | Combined commit | PRs tested | Works | Fails | Inconclusive |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 66 | Desktop interactions and localization | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `1c364098594ada92ecdffb327aa33339bac4a483` | 5 | 4 | 1 | 0 |
| 67 | CLI parsing, media workflows and shortcuts | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `0bcc55f248da712677775387464bc27288bb8bba` | 5 | 5 | 0 | 0 |
| 68 | Interface localization and theme contrast | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `9f63517e340589ff850923fedeaf4756e1042be9` | 6 | 5 | 1 | 0 |
| 69 | Clip export, reframing, captions and interchange | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `0a8f5e9c0fa74db9d3aded98ad549c1417d0071a` | 5 | 4 | 1 | 0 |
| 70 | Render controls, caption layout and random access | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `6da39c183e31f95570062916ebefef4ac3351b1f` | 5 | 5 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#2802](https://github.com/storytold/filmcraft/pull/2802) | `7cefcab08a2471d4c3b05c3367bbc286b9dc459a` | 69 | Fails in batch | The PR’s FCP7 track-limit fixture still assigned link ID 1 to the remaining audio clip in both builds. The regression expected this clip’s link field to be empty. The production importer and test files match the standalone merge. |
| [#3390](https://github.com/storytold/filmcraft/pull/3390) | `a2a4790aa94ff9125b3f9e8006852c745345c21b` | 70 | Works in batch | Main’s captions.list output omitted the requested wrap width. The combined engine reported 0.52 and clamped the two out-of-range values. The combined raster check also verified line wrapping at the three tested widths. |
| [#3698](https://github.com/storytold/filmcraft/pull/3698) | `13932f16c97126d7fff411982cfddd700c0a17dc` | 67 | Works in batch | The combined CLI rejected all eleven invalid argument combinations with exit status 2, an error on stderr and no export file. Main failed the same usage contract on the first misspelled flag. |
| [#3826](https://github.com/storytold/filmcraft/pull/3826) | `68c97fb078d3bb5b09a5d0887d70ae0f47ded301` | 66 | Works in batch | At −1× playback, the main transport never started the stand-in audio device. The combined transport started it once and kept it as the playback clock. |
| [#3976](https://github.com/storytold/filmcraft/pull/3976) | `1ebdc3d51c2d7b07d5baf9d916e47cedf5d24f34` | 70 | Works in batch | Main snapped the test caption to the nearer audio-only edge at 5.01 seconds. The combined timeline snapped to the video edge at 5.04 seconds. |
| [#4017](https://github.com/storytold/filmcraft/pull/4017) | `b34d6a72fe1753446304f77e0af7c2dd55c866b4` | 66 | Fails in batch | The combined Release integration target failed to compile because five new clip dialog tests call Driver::new(), which is absent from the current harness. The standalone merge has the same test file. |
| [#4031](https://github.com/storytold/filmcraft/pull/4031) | `35b80117cdff61df1291c18e9915443648869d2e` | 69 | Works in batch | Main retained an FCPXML clip outside the supported sequence time range. The combined importer omitted the out-of-range clips, preserved the valid clip, removed the associated transitions, and reported the import warning. |
| [#4357](https://github.com/storytold/filmcraft/pull/4357) | `6a72a79a1efd050a3aa84fe5d38ce6ac5cf5ddc8` | 69 | Works in batch | Main returned UnknownCommand for clip.export. The combined engine exported the selected six-frame clip with linked audio at its source’s 64×36 and 24 fps, leaving the project, undo history and selection intact. |
| [#4767](https://github.com/storytold/filmcraft/pull/4767) | `022c70d52c81ca1c29732760009f17c9471d91e5` | 66 | Works in batch | Main rejected window.moveToNextDisplay as unknown. With a simulated fullscreen window on a 1,920-point monitor, the combined UI requested exit from fullscreen and moved the viewport to (1952, 41). |
| [#4809](https://github.com/storytold/filmcraft/pull/4809) | `b267ea0e086e7ff1d78f90cbdcdcd97c606b2e0e` | 68 | Fails in batch | Both builds selected English for hu-HU. The combined tree contains the Hungarian catalog but does not register hu as a selectable interface language, so the proposed system-locale behavior failed. |
| [#4822](https://github.com/storytold/filmcraft/pull/4822) | `e3b513a4476c95663a8a80bcde6ede8adbcdb291` | 68 | Works in batch | Main had no Traditional Chinese catalog file. The combined tree’s file loaded through the FilmCraft catalog parser with no malformed entries, and Open Project and File resolved to the expected strings. The check covers the catalog asset. |
| [#4940](https://github.com/storytold/filmcraft/pull/4940) | `abe393464b00844f1d76f1367ba6d468809c1a44` | 70 | Works in batch | Main returned the sequence name for the first new burn-in source. The combined renderer returned distinct 10-second media and 2-second clip durations, showed Description and Scene metadata, and left an empty Comment blank. |
| [#4950](https://github.com/storytold/filmcraft/pull/4950) | `96d420d4861b049d10c24257f061542a5d62008b` | 69 | Works in batch | Main returned UnknownCommand for sequence.autoReframe. The combined engine created and opened a 1080×1920 copy, applied Auto Reframe once per picture clip, preserved the original, and removed the copy with one undo. |
| [#4958](https://github.com/storytold/filmcraft/pull/4958) | `cdadc29ce7abb133abbb5dfea4d179e120e865c3` | 67 | Works in batch | Main rejected the DaVinci Resolve Compatible preset. The combined CLI loaded it and reported F9 for Insert, F10 for Overwrite, Backspace for Ripple Delete, and F for Match Frame. |
| [#4983](https://github.com/storytold/filmcraft/pull/4983) | `05820aae1be940275ac8c8e990307b601704e2ac` | 69 | Works in batch | Main omitted the requested caption highlight from captions.list. The combined engine reported and cleared the color as requested. The combined raster check also verified that the highlighted word changes as the caption plays. |
| [#4988](https://github.com/storytold/filmcraft/pull/4988) | `f2cf838848e40ee8701684ddf408a4bcb665e921` | 68 | Works in batch | Main’s faint text rendered at 3.31:1 on a dark panel. The combined theme passed the PR’s 4.5:1 checks across all tested colors, backgrounds and appearance modes. The new French labels and numeric template also resolved. |
| [#5016](https://github.com/storytold/filmcraft/pull/5016) | `1cd4d356147c9b5459c257e173264646dd8b8e21` | 70 | Works in batch | With MP4 sync tables removed from the H.264 and HEVC fixtures, main’s direct seeks at 4.4 seconds produced different pixels from sequential decoding. Both combined decoders matched their sequential output byte for byte. |
| [#5026](https://github.com/storytold/filmcraft/pull/5026) | `55cf40cb7c02f3f479a61c57abdaf963a17e448d` | 67 | Works in batch | The new CLI regression passed on both builds. Extracting 25 frames from a VP8/Opus recording produced 50 export frames, with the decoded white flash and 880 Hz tone within one frame of each other. |
| [#5028](https://github.com/storytold/filmcraft/pull/5028) | `05e3c2ac9bf45a07e16bf9c9170c97f71aec8402` | 67 | Works in batch | The new CLI regression passed on both builds. A truncated MP4 produced one import error while the healthy clip was edited and exported to 89 H.264 frames with AAC. The decoded flash and beep stayed within one frame. |
| [#5062](https://github.com/storytold/filmcraft/pull/5062) | `28db3094c41ae67b152806b32ace3b71e799b535` | 68 | Works in batch | Main picked English for the he-IL locale. The combined UI selected Hebrew for he-IL and legacy iw-IL and translated Open Project. The PR’s separate RTL style-switch check passed with Hebrew fonts available. |
| [#5172](https://github.com/storytold/filmcraft/pull/5172) | `9b729af8b7a4ce2a64be87718c4eb35b152dd795` | 66 | Works in batch | Main returned the English source for the first tested preset command. The combined Russian catalog returned the expected translations for opening and scanning the presets folder and reporting an up-to-date library. |
| [#5205](https://github.com/storytold/filmcraft/pull/5205) | `b201bcf9b7ccb9fd71e8c0eeac62f2aec1baead3` | 70 | Works in batch | Main excluded black and every tested grey with zero saturation from the low-luminance key. The combined CPU renderer included the intended black and dark samples, included white at the upper end, and preserved the interior threshold exclusions. |
| [#5282](https://github.com/storytold/filmcraft/pull/5282) | `c4ef15d545d9fb98dcbadf6868940f2686360f3c` | 68 | Works in batch | Main fell back to English for Clip Mismatch Warning. The combined Korean catalog translated that label, the update progress label, and the one-frame template with the supplied seconds. |
| [#5284](https://github.com/storytold/filmcraft/pull/5284) | `20aa639f5e0fe0975186fbcb4586df4d69c21478` | 66 | Works in batch | With the same German catalog fixture in both builds, main painted Check for Updates in English. The combined dialog painted Nach Updates suchen. The check isolates the wiring using a test-only catalog entry. |
| [#5336](https://github.com/storytold/filmcraft/pull/5336) | `43b47c83cfcafdec86d4a8cf6a658eaa6146e03f` | 68 | Works in batch | Main fell back to English for Center at Cut. The combined Turkish catalog resolved that label, Replace File, and the Previous template with its name substituted. |
| [#5347](https://github.com/storytold/filmcraft/pull/5347) | `f430353b2a297d6895134a6b07d1b20305aed3f5` | 67 | Works in batch | Main rejected a checked relink and saved a forced relink as a 5-second still. The combined CLI saved both relocated image sequences as three frames at their original 25 fps, using the selected replacement start file. |

## Visual evidence

- **Batch 67, #5026.** These frames were decoded from the WebM edit exported during a replay with the original Release executables. Both builds produced the same two PNGs and passed the audio and picture checks. [Frame 24](images/batch-67/5026/before-flash.png) · [Flash at frame 25](images/batch-67/5026/flash.png)
- **Batch 67, #5028.** These frames were decoded from the edit of the healthy MP4 exported during a replay with the original Release executables. Both builds produced the same two PNGs and passed the audio and picture checks. [Frame 58](images/batch-67/5028/before-flash.png) · [Flash at frame 59](images/batch-67/5028/flash.png)

## Local merge notes

- **Batch 66.** Git merged all five PRs automatically. The #4017 error affected the integration target. The Release library target built successfully with all five PRs and ran the other four checks.
- **Batch 67.** Git conflicted in CLI workflow tests and docs/gaps.md when #5026 joined #5028. Both workflow cases were retained. The WebM check converts the shared onset detector’s sample index to seconds.
- **Batch 67.** Both roles ran the same compiled workflow checks. The baseline role used the archived main CLI executable.
- **Batch 68.** Git conflicted in docs/localization-parity.md when the Hebrew PR joined the Korean catalog update. The local merge retained both change-log entries.
- **Batch 69.** Git conflicted in crates/ui-egui/src/i18n/fr.tsv when #4983 joined #4950. The local merge retained both sets of translations.
