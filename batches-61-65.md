# FilmCraft sweeps 61–65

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
| 61 | Codec timeouts, color range and MP4 timing | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `b61016e7f8a6774cea2059a86ad99bb3f3e835fc` | 5 | 4 | 1 | 0 |
| 62 | Engine edits, tracking, import and export | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `62b0f82179edafde9f376c63160a1eaba05110e8` | 5 | 5 | 0 | 0 |
| 63 | CPU compositing, transforms and reframing | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `c551cc6dc5055c88463938ce0dc32a57b690bb13` | 5 | 3 | 1 | 1 |
| 64 | Headless UI controls and project layout | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `bea6b4669789ccdcc70dfa9426705c25b23596b3` | 5 | 3 | 2 | 0 |
| 65 | Playback, timeline and clip controls | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `7ee5ad9f1550b021bb878b5f9b346cbb31517213` | 5 | 5 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#1289](https://github.com/storytold/filmcraft/pull/1289) | `61ed89310e7a9c2bf3ac297905f27f732edf0672` | 61 | Works in batch | The MP4 picture picked by main for the edit-adjusted sequence time differed from the FFmpeg oracle. The combined codec picked the expected frame 50 for the generated MOV with a leading empty edit. |
| [#1640](https://github.com/storytold/filmcraft/pull/1640) | `f1dd94ce8dc0e95eb573e545dbf31bbe1365d8d1` | 62 | Works in batch | The PR's regression check imported all three generated MP4s in one file.import call and verified each asset name on both builds. This validates the engine coverage added by the PR. |
| [#1729](https://github.com/storytold/filmcraft/pull/1729) | `64bd237ab710c14384bff563710e415a2e099b1d` | 61 | Works in batch | Main rounded a 29.9 fps fixture to 30000/1001. The combined codec kept it at 29.9 and retained standard-rate snapping for the two fixtures inside the 0.1% window. |
| [#2271](https://github.com/storytold/filmcraft/pull/2271) | `f24d5ce7d6051ec22042af607b0aa039276355c3` | 63 | Fails in batch | The Release render test target could not compile. A new graphics planner test calls plan_frame with five arguments and omits DeviceCaps. The standalone merge contains the same stale call. |
| [#3532](https://github.com/storytold/filmcraft/pull/3532) | `c1c79754ee5ffba8b4f6bfa7aba0baa0fced38bd` | 62 | Works in batch | Main accepted audio export to the project's own WAV source path. The combined engine refused that same export request. |
| [#3686](https://github.com/storytold/filmcraft/pull/3686) | `f9233ca4db00d05377ef6b41946cfa79fd2918be` | 61 | Fails in batch | The Release test target could not compile because the merged synthetic ProRes tests reference filmcraft_prores, which is absent from this baseline. The standalone auto-merged test contains the same references. No frame-rate verdict was established for this PR. |
| [#3697](https://github.com/storytold/filmcraft/pull/3697) | `9040c14c45c8ee10221a50ff8b2b841abdc31f3c` | 65 | Works in batch | At 90 Hz and 1.5× speed, main kept 66.5% of the synthetic voice power on its harmonics. The combined shuttle exceeded 90% for all nine tested pitch and speed combinations. |
| [#3705](https://github.com/storytold/filmcraft/pull/3705) | `ea4696bc7c0663fab5dc2e64cf0d1f8de80cc84a` | 65 | Works in batch | With no frame ready, the controlled playback clock waited 0.500 seconds on main. The combined UI started playback within the tested 0.10–0.14 second window. |
| [#3800](https://github.com/storytold/filmcraft/pull/3800) | `a9bcf0da32b5afdbc6b0f922732cdaec6ccf6e80` | 65 | Works in batch | When the timeline was moved to 30 seconds during playback, main moved it back to about 9.47 seconds. The combined UI held 30 seconds across three frames. Playback follow resumed once the playhead was back in view. |
| [#3968](https://github.com/storytold/filmcraft/pull/3968) | `8b44a40ea5a2c74ca7e7e666a032fde14cc2da74` | 64 | Fails in batch | The PR’s own workspace-serialization check preserved the true value on round-trip, then failed when it tried to load an empty workspace object. The deserializer reported a missing pps field. The check did not establish a visible combined-lane layout. |
| [#3995](https://github.com/storytold/filmcraft/pull/3995) | `41385a5c8abd0400f0ffdd74de1d82de2ae1f149` | 62 | Works in batch | Main omitted the missing-handle details from the roll and transition responses. The combined engine named both affected clips and edges in each case, and reported the expected 12-frame shortages. |
| [#4027](https://github.com/storytold/filmcraft/pull/4027) | `24bbd3efcc5f57f155c1b57edfab116f92379ac5` | 62 | Works in batch | Main returned the new ducking envelope with no record of the replaced volume keyframes. The combined engine reported both replaced values at their expected source-media times. |
| [#4074](https://github.com/storytold/filmcraft/pull/4074) | `bf4ccfdaf9ab5eb0ed41cf62d53ea104361fe489` | 63 | Works in batch | Main left row 2 uncovered when Auto Reframe fit a widescreen input to a portrait sequence. The combined renderer covered every checked row. |
| [#4262](https://github.com/storytold/filmcraft/pull/4262) | `9bdbaaa5d122dff4eaaab3fd93539d747729614b` | 61 | Works in batch | The stall-after-answer regression passed on both builds. The PR’s test exercised the same timeout with a controlled test clock. |
| [#4265](https://github.com/storytold/filmcraft/pull/4265) | `277431e01b68b45143692d8c74b5da6f2c96e27f` | 63 | Inconclusive | The combined renderer and main produced matching output against the general compositor in the shortcut fixture. The check did not measure bottom-canvas reuse or allocation savings. |
| [#4267](https://github.com/storytold/filmcraft/pull/4267) | `05245f458bbfd70c0b1be03e89215f58f0d90f23` | 63 | Works in batch | The combined renderer’s new per-axis sampling matched the existing general path bit for bit across the resampling cases in the PR’s randomized check. |
| [#4294](https://github.com/storytold/filmcraft/pull/4294) | `b9f1110408cbc4ead8f0ddc2b763e7c3a1921ccc` | 63 | Works in batch | Main drew the white matte itself on the CPU path. The combined renderer revealed the underlying red clip and kept the matte invisible in the CPU and CPU-backed planner checks. |
| [#4333](https://github.com/storytold/filmcraft/pull/4333) | `c25ad6f6e6c9e376ea7b415ee60f7a5eef770387` | 65 | Works in batch | Main omitted the expected effect-drop preview on a recipient. The combined UI previewed and applied the effect to the intended selected group or single unselected target for each of the three tested drag sources. One undo reverted each drop. |
| [#4345](https://github.com/storytold/filmcraft/pull/4345) | `9aa2ef80db03efcc3395dfe2570fd9fd9ac59f3c` | 65 | Works in batch | Both builds preserved the invalid duration draft and the old speed. The combined dialog painted the format-specific diagnostic for abc and blocked applying it. Main did not paint that diagnostic. |
| [#4353](https://github.com/storytold/filmcraft/pull/4353) | `c0f05c1b7d97f2eefe35b3bf3536421a26e914ee` | 64 | Works in batch | Main painted no accent stroke on the hovered left timeline zoom handle. The combined UI drew the accent on that handle’s x=107 point, with no accent on the other handle. |
| [#4478](https://github.com/storytold/filmcraft/pull/4478) | `6017fb3bbc0751a7499ab58f59b1f6400016e401` | 61 | Works in batch | Main read a full-range bitstream as limited when the MP4 color box said limited. The combined codec reported full range for the tested H.264, HEVC and AV1 signals, and preserved the container’s other color fields. |
| [#4985](https://github.com/storytold/filmcraft/pull/4985) | `4f3a02154c55b2d6a1325238a2bf53478b3d329a` | 64 | Fails in batch | The five-PR Release UI target failed to compile because the ControlNotice match arms in app/frame.rs returned String and (). The same merged source file was present when the PR was merged alone. |
| [#5110](https://github.com/storytold/filmcraft/pull/5110) | `f0a890d0ab898555bf067bf76dbdd44e96299d11` | 64 | Works in batch | At the tested 1,582-point Project panel width and icon preference, main laid out 8 columns and the combined UI laid out 9. |
| [#5337](https://github.com/storytold/filmcraft/pull/5337) | `2fbcf594dee98814da1b0cf412e4e5d9cbd45aea` | 62 | Works in batch | After removing an earlier effect mid-track, main kept 2 of the 7 expected mask keyframes. The combined engine kept all 7, and canceled the pending job when the tracked effect itself was removed. Main left that job pending. |
| [#5344](https://github.com/storytold/filmcraft/pull/5344) | `d2d7b560c0a2b8a32e17098df11159f26a127132` | 64 | Works in batch | The test-only PR’s confirmed Quit handoff check passed on both builds. It exercised the host handoff in a headless UI on Linux. |

## Local merge notes

- **Batch 61.** Git merged #3686 automatically. Its new synthetic ProRes tests were left out of the local test harness to run the other four checks. The combined application code includes all five PRs.
- **Batch 62.** Git conflicted in docs/control-protocol.md when merging #3995. The local merge kept the existing documentation and added the PR’s trim limits and transition behavior sections.
- **Batch 63.** Git conflicted in crates/render/src/vfx/tests.rs when #4294 joined #4074. The local merge retained both test sections.
- **Batch 63.** The replay for four PRs omitted #2271’s stale planner test from the local harness and kept the application code from the five-PR merge.
- **Batch 64.** Git merged all five PRs automatically. After #4985 blocked the original build, the other four ran in a local replay build at 128d32f0a853ec88eef7fd41db64391709802eb4, with #4985 omitted.
