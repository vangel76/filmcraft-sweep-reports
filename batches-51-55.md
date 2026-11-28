# FilmCraft sweeps 51–55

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
| 51 | Audio grain continuity during backward scrubbing | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `fa2ddb9ba309d307e5976d2158add89a1cd869bb` | 1 | 1 | 0 | 0 |
| 52 | Golden image rejection and percentile arithmetic | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `6e460dca9c084f0415e8b560d073f078da7a6ffe` | 1 | 1 | 0 | 0 |
| 53 | Voice-over, dialogs, timeline and monitor controls | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `c1ec58b9096417c6e2a993ab28b61f33d0eb7417` | 7 | 6 | 1 | 0 |
| 54 | Preset labels, Help, status, Import and workspace layout | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `5070bd0a9e6a6da05dcff3dd7b3874f7c398edd8` | 5 | 5 | 0 | 0 |
| 55 | Graphics placement, captions, clip links and preferences | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `82187349bb5badc29d1922384bb1e028bfc063d0` | 5 | 5 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#4247](https://github.com/storytold/filmcraft/pull/4247) | `4205441dd2dd17245cfc84cadd89341adeadcef9` | 55 | Works in batch | Main assigned a link ID to the new piece when a Razor cut crossed only one half of a linked pair. The combined command left that new piece unlinked and kept the existing linked halves together. |
| [#4250](https://github.com/storytold/filmcraft/pull/4250) | `696a6b6e8721bd24866ddf9677d4553a184d997b` | 55 | Works in batch | Main created two captions with a three-second minimum and two-second maximum. The combined command rejected contradictory limits before adding a track and kept captions within two seconds when the bounds matched. |
| [#4252](https://github.com/storytold/filmcraft/pull/4252) | `87eed172cb17e7d884bd8fbc7c8f84abd1a4fd25` | 55 | Works in batch | Main left a link ID on a solo pasted half and on a pasted clip whose partner had no destination track. The combined engine cleared both orphan links. A copied pair pasted together kept one new link in both builds. |
| [#4259](https://github.com/storytold/filmcraft/pull/4259) | `a8d38f9994db2c1dafdcd0a9fbe907ecd870cb59` | 55 | Works in batch | A prefs.set batch switched the transition unit to seconds and set a duration of 0.5. Main produced 1.0. The combined engine preserved the requested 0.5 seconds. |
| [#4298](https://github.com/storytold/filmcraft/pull/4298) | `941ba95e6663643a4e9688b2064bef76410d0933` | 55 | Works in batch | Main placed graphics.newText on track 1 when asked for V3. The combined command used the named track, supported the existing numeric form and rejected invalid tracks. |
| [#4529](https://github.com/storytold/filmcraft/pull/4529) | `6e07b2b9f0dfec2aeeb1dd9fbf17d812695f2792` | 53 | Works in batch | With a simulated native dialog open, main accepted a file drop and ran a playback menu command. The combined headless app suppressed both and still allowed Quit to reach its confirmation. |
| [#4605](https://github.com/storytold/filmcraft/pull/4605) | `d6cb6473c08c03b6aeaffc9498ca941d7d4643d7` | 53 | Works in batch | The headless drag left the right endpoint at the identity position on main. The combined panel let the drag move the endpoint despite the adjacent scrollbar. |
| [#4627](https://github.com/storytold/filmcraft/pull/4627) | `c0e0e405b58868b556098902abba8f813743476b` | 53 | Works in batch | Main exposed neither the direct-manipulation toggle nor the Crop handle queried by the headless fixture. The combined UI switched between Transform and Crop and let the Crop handles move its edges. |
| [#4643](https://github.com/storytold/filmcraft/pull/4643) | `8a8d2eb40483b3c5b903716a53e3fa94a627ee6c` | 53 | Works in batch | Main requested a sequence thumbnail job immediately after an edit. The combined headless view delayed the request through the editing interval and displayed the updated frame after it became ready. |
| [#4826](https://github.com/storytold/filmcraft/pull/4826) | `70baf3b55178ccf62b6194f74011b283e6a191e4` | 52 | Works in batch | Main wrote an oversized golden image before returning an error, both overwriting an existing reference and creating a new file. The combined build preserved the existing bytes and left the new path absent. Valid images and a real p99 image comparison passed on both builds. The candidate arithmetic also matched the nearest-rank formula through u64::MAX. |
| [#4830](https://github.com/storytold/filmcraft/pull/4830) | `2e99ad1bd3014e6fdfb24a87fd872f6c72b46f62` | 53 | Fails in batch | The headless Release target did not compile. The auto-merged multicam test lacks imports for TrackKind, Tick and TimeRange. A standalone merge into the same main commit produced the identical test file. The checkmark runtime test could not run. |
| [#4839](https://github.com/storytold/filmcraft/pull/4839) | `ad552456ad0feaeef7a6954ddf87f63125c25d78` | 54 | Works in batch | Main labeled the simulated ingest job Exporting. The combined status bar used the job’s own Ingest label. |
| [#4943](https://github.com/storytold/filmcraft/pull/4943) | `d076a11aa77b20104cb63db4661ffd42ad02c2c1` | 51 | Works in batch | An actual scrub audio callback on main restarted its active grain when the playhead moved backward. The combined callback let the current grain finish, then played from the latest of two new positions. |
| [#4978](https://github.com/storytold/filmcraft/pull/4978) | `3d82dcbf969fea7139f6734699c3470486cda7c7` | 54 | Works in batch | The Editing workspace allocated 116 points to Audio Meters on main. The combined workspace allocated the intended 148 points. The check covered the actual built-in dock layout. |
| [#5037](https://github.com/storytold/filmcraft/pull/5037) | `519b3b0a4e54fa98bb939b7210a50d37f6601ba2` | 54 | Works in batch | The Discord URL tooltip on main overlapped the next Help menu item. In the combined headless view the tooltip stayed visible beside the menu and its bounding box cleared that item. |
| [#5053](https://github.com/storytold/filmcraft/pull/5053) | `7723797de826c60eaf60e3ad2729bcbdbf60684f` | 53 | Works in batch | The two new coverage cases ran on both builds. Dragging with the Hand tool moved only the audio half of the timeline. Cancelling the drag restored its prior scroll position. |
| [#5107](https://github.com/storytold/filmcraft/pull/5107) | `342f6bb62ba5af2a31eebb0e32b8247edfff4ebe` | 54 | Works in batch | On main, the four source cards stayed in one row and the last card extended beyond 1,100 points in a 540-point panel. The combined Import view wrapped the cards and kept them all inside the available width. |
| [#5129](https://github.com/storytold/filmcraft/pull/5129) | `ebe557d5956b0c2a52117800098159b0361596cd` | 54 | Works in batch | The nested effect preset row on main lacked the standalone Bounce label. The combined headless painter drew Bounce and omitted the repeated parent path in that row. |
| [#5269](https://github.com/storytold/filmcraft/pull/5269) | `ac25c3adcba5190be8ec68f66393f9cb6f38f12a` | 53 | Works in batch | Main did not enter the full-screen Program view for an opted-in take. The combined headless UI entered it, restored the layout after stop or discard, and kept the layout unchanged by default. |

## Local merge notes

- **Batch 53.** Git merged #4830 automatically. After its new test blocked compilation, the six other PRs ran with the baseline multicam test file restored as a test-only overlay. All seven PRs remained in the combined application code.
