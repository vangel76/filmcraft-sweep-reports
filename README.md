# FilmCraft PR sweep reports

Targeted runtime comparisons of FilmCraft pull requests on Linux. Each report lists the exact tested PR commits, the baseline and combined Release builds, and what each check observed.

## How we test

A **batch** is one test build of FilmCraft with a group of pull requests merged locally into a fixed `main` commit. The **baseline** is that same `main` commit. Both builds use Cargo's Release profile with `--locked` on Linux. Each PR row names its exact tested commit and the batch that contains it.

Once the required test target builds, each PR gets a targeted runtime check for the behavior it changes. We run FilmCraft CLI commands against controlled projects and media, then check the resulting edits, output files or errors. Where needed, headless UI tests drive controls or focused Rust tests check behavior such as caption placement. Each batch report records both builds in the **Baseline and batch observations** column.

- **Works in batch** means the baseline showed the expected old behavior and the combined build showed the intended behavior in the listed checks. For a test-only PR, the row can record that the added regression check passed on both builds.
- **Fails in batch** means a required test target failed to build or a valid runtime check showed that the intended behavior failed in the combined build.
- **Inconclusive** means the check could not establish a reliable verdict.

The three verdict counts add up to **PRs tested**. Each tested PR counts once per batch. Use the verdicts to prioritize merge review for the tested commits. Their scope is the listed scenarios on Linux with those PRs combined. Standalone PR behavior, other platforms and release packaging require separate evidence.

We group PRs by related behavior or shared test setup and size each batch by how many PRs can share one Release build while still giving every PR its own targeted check. Starting with Batch 53, we aim for five to ten PRs that share a Release target.

| Batches | PRs tested | Works in batch | Fails in batch | Inconclusive |
| --- | ---: | ---: | ---: | ---: |
| [01–05](batches-01-05.md) | 21 | 21 | 0 | 0 |
| [06–10](batches-06-10.md) | 18 | 18 | 0 | 0 |
| [11–15](batches-11-15.md) | 15 | 15 | 0 | 0 |
| [16–20](batches-16-20.md) | 13 | 12 | 1 | 0 |
| [21–25](batches-21-25.md) | 13 | 11 | 1 | 1 |
| [26–30](batches-26-30.md) | 10 | 9 | 1 | 0 |
| [31–35](batches-31-35.md) | 10 | 9 | 1 | 0 |
| [36–40](batches-36-40.md) | 9 | 9 | 0 | 0 |
| [41–45](batches-41-45.md) | 9 | 9 | 0 | 0 |
| [46–50](batches-46-50.md) | 7 | 7 | 0 | 0 |
| [51–55](batches-51-55.md) | 19 | 18 | 1 | 0 |
| [56–60](batches-56-60.md) | 27 | 24 | 1 | 2 |
| [61–65](batches-61-65.md) | 25 | 20 | 4 | 1 |
| [66–70](batches-66-70.md) | 26 | 23 | 3 | 0 |
| [71–75](batches-71-75.md) | 30 | 25 | 2 | 3 |
| [76–80](batches-76-80.md) | 25 | 19 | 5 | 1 |
| [81–85](batches-81-85.md) | 25 | 21 | 4 | 0 |
| [86–90](batches-86-90.md) | 25 | 15 | 5 | 5 |
| [91–95](batches-91-95.md) | 25 | 19 | 3 | 3 |
| [96–100](batches-96-100.md) | 26 | 20 | 5 | 1 |
| [101–105](batches-101-105.md) | 26 | 25 | 1 | 0 |

Each linked report explains the method and verdicts and contains the evidence for every listed PR. Use the results to prioritize merge review for the tested commits and scenarios.

## Reproduce a check

The caption-gap example includes the executable CLI test from Batch 13, the expected observations on each build, and instructions to reproduce the two tested source trees. [Reproduce PR #4967](examples/caption-gap/README.md)

## Negative controls

We reran the four checks from Batch 13 with the baseline `main` executable in both roles. As expected, all four checks reported **Fails in batch** when evaluating `main` as the candidate. The actual combined Release build passed the same four checks.

<!-- BEGIN GENERATED VERDICT LISTS -->

## Failed PRs

- [#4959](https://github.com/storytold/filmcraft/pull/4959) · The required headless Release test target failed to compile after the local merge. The merged caption_razor_ui.rs uses Rect and pos2 without importing them. A standalone merge of this PR into the same main commit produces the identical test file. The Shift-Razor runtime cases remain untested. [Batch 18](batches-16-20.md#pr-verdicts)
- [#5011](https://github.com/storytold/filmcraft/pull/5011) · Headless curve editor test: dragging the white endpoint left the luma curve at [[0, 0], [1, 1]] on main and in the batch. The editor and effect parameter were available, but the expected endpoint movement failed in the combined build. [Batch 22](batches-21-25.md#pr-verdicts)
- [#4528](https://github.com/storytold/filmcraft/pull/4528) · The merged CLI Release build failed compiling filmcraft-automation. Twelve call sites use Tick::as_seconds_f64(), which is missing from the pinned main API. The baseline MCP executable started and inspected the demo. Its tool list had none of the six new tools. The new MCP runtime checks could not start. [Batch 27](batches-26-30.md#pr-verdicts)
- [#4445](https://github.com/storytold/filmcraft/pull/4445) · Both Release export checks passed their XML equality assertions. On main and in the combined build, the export returned zero warnings where the checks expected one for active multicam selection loss or a populated nested caption track. [Batch 31](batches-31-35.md#pr-verdicts)
- [#4830](https://github.com/storytold/filmcraft/pull/4830) · The headless Release target did not compile. The auto-merged multicam test lacks imports for TrackKind, Tick and TimeRange. A standalone merge into the same main commit produced the identical test file. The checkmark runtime test could not run. [Batch 53](batches-51-55.md#pr-verdicts)
- [#3956](https://github.com/storytold/filmcraft/pull/3956) · The headless Release target failed to compile because the new modal test calls Driver::new(), which the auto-merged driver lacks. The same test file resulted from a standalone merge. The modal runtime check could not run. [Batch 56](batches-56-60.md#pr-verdicts)
- [#3686](https://github.com/storytold/filmcraft/pull/3686) · The Release test target could not compile because the merged synthetic ProRes tests reference filmcraft_prores, which is absent from this baseline. The standalone auto-merged test contains the same references. No frame-rate verdict was established for this PR. [Batch 61](batches-61-65.md#pr-verdicts)
- [#2271](https://github.com/storytold/filmcraft/pull/2271) · The Release render test target could not compile. A new graphics planner test calls plan_frame with five arguments and omits DeviceCaps. The standalone merge contains the same stale call. [Batch 63](batches-61-65.md#pr-verdicts)
- [#3968](https://github.com/storytold/filmcraft/pull/3968) · The PR’s own workspace-serialization check preserved the true value on round-trip, then failed when it tried to load an empty workspace object. The deserializer reported a missing pps field. The check did not establish a visible combined-lane layout. [Batch 64](batches-61-65.md#pr-verdicts)
- [#4985](https://github.com/storytold/filmcraft/pull/4985) · The five-PR Release UI target failed to compile because the ControlNotice match arms in app/frame.rs returned String and (). The same merged source file was present when the PR was merged alone. [Batch 64](batches-61-65.md#pr-verdicts)
- [#4017](https://github.com/storytold/filmcraft/pull/4017) · The combined Release integration target failed to compile because five new clip dialog tests call Driver::new(), which is absent from the current harness. The standalone merge has the same test file. [Batch 66](batches-66-70.md#pr-verdicts)
- [#4809](https://github.com/storytold/filmcraft/pull/4809) · Both builds selected English for hu-HU. The combined tree contains the Hungarian catalog but does not register hu as a selectable interface language, so the proposed system-locale behavior failed. [Batch 68](batches-66-70.md#pr-verdicts)
- [#2802](https://github.com/storytold/filmcraft/pull/2802) · The PR’s FCP7 track-limit fixture still assigned link ID 1 to the remaining audio clip in both builds. The regression expected this clip’s link field to be empty. The production importer and test files match the standalone merge. [Batch 69](batches-66-70.md#pr-verdicts)
- [#4390](https://github.com/storytold/filmcraft/pull/4390) · The original Release integration target failed because three added project-prompt tests called the removed Driver::new constructor. The same test file is present in the standalone merge. With the harness constructor adapted locally, the combined UI prompted before opening the chosen project and exercised Cancel, Don’t Save and Save. Main opened the chosen project immediately. [Batch 74](batches-71-75.md#pr-verdicts)
- [#5038](https://github.com/storytold/filmcraft/pull/5038) · The original six-PR Release build failed because the new working-set match in render/src/working_set.rs omits ItemKind::Script. The same source file is present when the PR is merged alone. [Batch 75](batches-71-75.md#pr-verdicts)
- [#3727](https://github.com/storytold/filmcraft/pull/3727) · The four-PR Release integration target failed because the auto-merged test omitted the serde_json::Value import. The standalone merge omitted it too. With the test import restored locally, the combined UI moved every selected audio clip to the same volume and undid the edit in one step. On main, the other selected clip stayed at −8 dB after the drag moved the first clip to −15.5 dB. [Batch 78](batches-76-80.md#pr-verdicts)
- [#3928](https://github.com/storytold/filmcraft/pull/3928) · The original five-PR Release build failed to resolve filmcraft_dnx in the new export settings code. The standalone merge had the same settings source and no filmcraft-dnx dependency in the export crate. [Batch 78](batches-76-80.md#pr-verdicts)
- [#3278](https://github.com/storytold/filmcraft/pull/3278) · Both Release builds imported the portrait clip as a 1920 × 1080 sequence when the first video reference declared 1080 × 1920 through FilmCraft media metadata. The PR's separate image-bounds fixture also yielded 1920 × 1080 in the combined build. [Batch 79](batches-76-80.md#pr-verdicts)
- [#2123](https://github.com/storytold/filmcraft/pull/2123) · The original five-PR Release UI target could not compile because the Lao system-font fallback referenced an undefined LAO_SAMPLE. The standalone merge contains the same source file. The full batch also produced an invalid Lao/Thai expression in a theme test. [Batch 80](batches-76-80.md#pr-verdicts)
- [#2251](https://github.com/storytold/filmcraft/pull/2251) · The combined replay selected Dutch, Danish and Finnish and showed the expected File and Open Project labels. Hindi was advertised by the PR but hi-IN still selected English on both builds. The tested PR head has no Hindi catalog. [Batch 80](batches-76-80.md#pr-verdicts)
- [#4733](https://github.com/storytold/filmcraft/pull/4733) · The four-PR Release integration test initially failed to build because a new quit test constructed an export Report without encoder and warnings. With the test driver and fixture updated locally, the combined replay held the window open and offered cancel or confirm during a simulated running export. Main closed without that confirmation. [Batch 82](batches-81-85.md#pr-verdicts)
- [#4936](https://github.com/storytold/filmcraft/pull/4936) · The original Release UI library failed to compile because two implementations defined FilmcraftApp::set_mode. Both source files are identical in the standalone merge. [Batch 82](batches-81-85.md#pr-verdicts)
- [#3745](https://github.com/storytold/filmcraft/pull/3745) · The original Release engine target could not compile because the importer expected the old marker-color type and omitted three fields in the current Marker structure. The standalone merge produced the same importer source. [Batch 83](batches-81-85.md#pr-verdicts)
- [#4579](https://github.com/storytold/filmcraft/pull/4579) · The original Release integration test failed to compile because a merged automation helper used Value without importing it. After qualifying that type in the local fixture, the combined test showed a duration-sized preview during the drag. The paired baseline did not expose the preview element during the drag. [Batch 84](batches-81-85.md#pr-verdicts)
- [#1574](https://github.com/storytold/filmcraft/pull/1574) · The same Premiere-style nested XML landed at (0, 0) in both builds, rather than using the frame centre like the otherwise equivalent media clip. [Batch 87](batches-86-90.md#pr-verdicts)
- [#1848](https://github.com/storytold/filmcraft/pull/1848) · Both builds skipped four clips whose edges came from neighbouring dissolves. Both also dropped three of the expected dissolves in the six-take fixture. [Batch 87](batches-86-90.md#pr-verdicts)
- [#2429](https://github.com/storytold/filmcraft/pull/2429) · Both imports took a 50% clip from source frame 408 rather than 204. After the test helper was adapted to the current clip range API, the candidate export still wrote the wrong frame-based in/out range. [Batch 87](batches-86-90.md#pr-verdicts)
- [#2455](https://github.com/storytold/filmcraft/pull/2455) · The initial target failed to compile because the title importer called the old adjustments signature. The adapted replay compiled but neither main nor the replay produced the V2 connected title in the paired import fixture. [Batch 87](batches-86-90.md#pr-verdicts)
- [#3972](https://github.com/storytold/filmcraft/pull/3972) · Both builds rejected the advertised captions.copyStyle and captions.pasteStyle commands as unknown. The untouched track kept 54-point SemiBold after the attempted paste from a 70-point Bold track. The tested PR tree only adds a timeline snap test in the merged diff. [Batch 88](batches-86-90.md#pr-verdicts)
- [#1605](https://github.com/storytold/filmcraft/pull/1605) · The original five-PR Release build stopped at three E0061 errors in Effect Controls, Audio Mixer and Reference. The PR supplies nine arguments to the current ten-argument timecode widget. The three timecode controls could not be exercised. [Batch 91](batches-91-95.md#pr-verdicts)
- [#4215](https://github.com/storytold/filmcraft/pull/4215) · The combined Release build failed after merging the buffer reuse code because the current shared ProRes frame constructor returns a Result. The local compatibility replay passed exact pixel and alpha checks, confirmed plane allocations were reused, and verified held frames remained unchanged. Main lacks the reuse decoder API, so the same reuse fixture could not compile there. [Batch 93](batches-91-95.md#pr-verdicts)
- [#4271](https://github.com/storytold/filmcraft/pull/4271) · Pinned main reported only two channels for a six-channel AAC program configuration. The replay reported and read six channels, but channel-content verification still failed on the expected 500 Hz tone. The tested file was generated locally with a distinct tone per channel. [Batch 93](batches-91-95.md#pr-verdicts)
- [#1300](https://github.com/storytold/filmcraft/pull/1300) · The pinned CLI successfully imported a valid 2 × 2 YUV4MPEG2 clip. The original exclusion test failed because the merged browser still recognized .y4m. The local merge kept current YUV4MPEG2 support and the existing exclusion of .ale; adopting the full PR would hide a currently supported format. [Batch 96](batches-96-100.md#pr-verdicts)
- [#2972](https://github.com/storytold/filmcraft/pull/2972) · The PR adds two Russian rows for Media File and Send to Queue with no tab separating the context field from the source. The production parser accepted zero and reported two malformed rows. Both labels stayed as on main even when the raw submitted lines were appended unchanged. [Batch 97](batches-96-100.md#pr-verdicts)
- [#3848](https://github.com/storytold/filmcraft/pull/3848) · The submitted branch puts two command IDs joined by a pipe into one Turkish menu macro registration. The original Release build rejected the extra token. Main resolved ar-SA to English, and the submitted Arabic UI could not be exercised. [Batch 97](batches-96-100.md#pr-verdicts)
- [#2420](https://github.com/storytold/filmcraft/pull/2420) · The unmodified Release test target failed because the PR constructs MediaClip by value where ItemKind::Media now expects a box. After adapting that test fixture, the unchanged proxy code returned exact original samples and channel order for all eight channels. Main returned the two proxy channels instead. [Batch 100](batches-96-100.md#pr-verdicts)
- [#3759](https://github.com/storytold/filmcraft/pull/3759) · The original batch failed to compile because the silence-removal CommandSpec initializer lacks the required named field. Main rejected audio.removeSilence as unknown. The preview, cut and undo scenario could not run on the submitted PR. [Batch 100](batches-96-100.md#pr-verdicts)
- [#4339](https://github.com/storytold/filmcraft/pull/4339) · Both CLI builds exported six DNxHR video frames, confirmed by ffprobe. Both replies named the encoder as software. The combined CLI reply still omitted the promised machine-readable encoder_id and matched the baseline on this field. [Batch 102](batches-101-105.md#pr-verdicts)

## Inconclusive PRs

- [#4645](https://github.com/storytold/filmcraft/pull/4645) · Both builds decoded the empty-ID3v2 and stacked-ID3v2 fixtures and returned the expected gapless sample count and original file length. The targeted check did not reproduce the reported failure on main. [Batch 25](batches-21-25.md#pr-verdicts)
- [#4077](https://github.com/storytold/filmcraft/pull/4077) · Both builds kept the generated letterbox bars outside the checked portrait window. The fixture did not establish a behavior difference. [Batch 59](batches-56-60.md#pr-verdicts)
- [#4268](https://github.com/storytold/filmcraft/pull/4268) · Both builds passed the enlarged-camera layer and shortcut assertions. This check did not measure how much of the source frame each build converted. [Batch 59](batches-56-60.md#pr-verdicts)
- [#4265](https://github.com/storytold/filmcraft/pull/4265) · The combined renderer and main produced matching output against the general compositor in the shortcut fixture. The check did not measure bottom-canvas reuse or allocation savings. [Batch 63](batches-61-65.md#pr-verdicts)
- [#2030](https://github.com/storytold/filmcraft/pull/2030) · The binding registration check passed on both builds. Nest had no default key in the default and Premiere presets and retained Alt+G in the Final Cut preset. The test did not distinguish the user-visible change. [Batch 71](batches-71-75.md#pr-verdicts)
- [#4071](https://github.com/storytold/filmcraft/pull/4071) · Both CPU renderer builds mapped the two vertical wheel offsets to the expected colors. The paired check did not drive a pointer drag, so it did not establish the UI change. [Batch 72](batches-71-75.md#pr-verdicts)
- [#4604](https://github.com/storytold/filmcraft/pull/4604) · Both builds keyed all six hue samples at 360° and excluded cyan in the tested 180° mask. The result did not establish the change to the accepted control range. [Batch 75](batches-71-75.md#pr-verdicts)
- [#2497](https://github.com/storytold/filmcraft/pull/2497) · With audio output disabled, both builds started Source playback for the selected demo sequence. The standalone merge of this PR produced the same tree as main. [Batch 77](batches-76-80.md#pr-verdicts)
- [#3969](https://github.com/storytold/filmcraft/pull/3969) · Both builds set Bold Italic using captions.setStyle and returned the same style after Save As and reopen. The tested branch adds style round-trip assertions, and the paired runtime fixture could not establish a change to font-style selection. [Batch 88](batches-86-90.md#pr-verdicts)
- [#1607](https://github.com/storytold/filmcraft/pull/1607) · All eight JPEG EXIF orientations and the RGB TIFF orientation fixture passed on both Release builds. The local merge retained the pinned shared orientation path, and this fixture could not attribute additional behavior to the PR. [Batch 89](batches-86-90.md#pr-verdicts)
- [#4608](https://github.com/storytold/filmcraft/pull/4608) · The oriented YCbCr TIFF fixture produced the asserted dimensions and color samples on both Release builds. The local merge retained the shared TIFF adapter and these inputs showed no PR-specific change. [Batch 89](batches-86-90.md#pr-verdicts)
- [#1978](https://github.com/storytold/filmcraft/pull/1978) · Both builds matched the scalar reverb reference bit for bit across 1, 2, 3 and 6 channels, automation and the tail. This establishes the checked output parity. Mixer throughput was not measured. [Batch 90](batches-86-90.md#pr-verdicts)
- [#2187](https://github.com/storytold/filmcraft/pull/2187) · The same neutral beat-grid shortening reached the target within one beat and kept the complete closing phrase on both builds. The candidate also validated the resulting edit was playable. This fixture did not distinguish the newer phrase-aware scoring. [Batch 90](batches-86-90.md#pr-verdicts)
- [#1906](https://github.com/storytold/filmcraft/pull/1906) · Both builds kept the three copied members linked through repeated copying. This reproduces the requested behavior on the pinned main and cannot distinguish the PR's effect for that scenario. [Batch 91](batches-91-95.md#pr-verdicts)
- [#1859](https://github.com/storytold/filmcraft/pull/1859) · An MPEG audio stream remuxed into RIFF AVI opened through AviSource on both Release builds. The old MPEG-TS crate was already replaced by the shared adapter and this fixture did not distinguish the code paths. [Batch 92](batches-91-95.md#pr-verdicts)
- [#4297](https://github.com/storytold/filmcraft/pull/4297) · Both Release builds opened the generated 7.1 LATM transport stream and returned all eight non-silent channels. Both matched FFmpeg sample output to five decimal places. The current shared AAC parser already satisfies this fixture. [Batch 92](batches-91-95.md#pr-verdicts)
- [#3649](https://github.com/storytold/filmcraft/pull/3649) · Main and the combined build resolved ja-JP to Japanese and returned identical translated Check for Updates and FilmCraft Updates labels. The paired scenario did not establish an improvement over main. [Batch 97](batches-96-100.md#pr-verdicts)

<!-- END GENERATED VERDICT LISTS -->
