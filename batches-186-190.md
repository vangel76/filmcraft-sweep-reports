# FilmCraft sweeps 186–190

- **Works in batch** means the paired checks confirmed the intended behavior.
- **Fails in batch** means the combined build failed to compile or failed a targeted runtime check.
- **Inconclusive** means the available evidence did not establish a verdict.

## Tested builds

| Batch | Area | Baseline commit | Combined commit | PRs tested | Works | Fails | Inconclusive |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 186 | Source Monitor shuttle audio | `99073f6e407140f9da3850a7d376de7d44d14a18` | `172422624960e2d8ba7e4fee06befb299d42cec7` | 1 | 1 | 0 | 0 |
| 187 | Caption offsets and frame bounds | `99073f6e407140f9da3850a7d376de7d44d14a18` | `14a30a03f71abf9219545c52e87ad6fce9916684` | 1 | 1 | 0 | 0 |
| 188 | Matroska playback from the loaded file prefix | `99073f6e407140f9da3850a7d376de7d44d14a18` | `afa0d725632851360d768132be20c760a5005193` | 1 | 1 | 0 | 0 |
| 189 | Vertical reframe and corner picture | `99073f6e407140f9da3850a7d376de7d44d14a18` | `01a897bcc57776ed085bbdfb00e63684ceb76aa6` | 1 | 0 | 1 | 0 |
| 190 | Selecting caption ranges and tracks | `99073f6e407140f9da3850a7d376de7d44d14a18` | `36c7d4d3119b071ac5ab468861e6958205e82762` | 1 | 1 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations | Images |
| --- | --- | --- | --- | --- | --- |
| [#2399](https://github.com/storytold/filmcraft/pull/2399) | `3a9bf0c3c05c962f3d0f673f9ba184e259208347` | 186 | Works in batch | The Source Monitor’s 2× pitch-maintained and 4× shifted playback sent audio samples at neither tested speed and used the device clock at neither tested speed on main and sent audio samples at 2×, 4× and used the device clock at 2×, 4× in the batch. The generated 440 Hz pitch comparison returned 24,000 maintained and 24,000 shifted samples with a shifted-to-maintained zero-crossing ratio of 1.9977272727272726 in the batch. Normal-rate media and sequence audio controls passed in both roles. |  |
| [#2453](https://github.com/storytold/filmcraft/pull/2453) | `54dae8b6b37741f5587aed47558c8cc025284e48` | 189 | Fails in batch | The batch created a new 1080 × 1920 sequence, kept the original untouched and removed the copy with one undo. The corner picture had 32400 orange pixels in the original CPU frame. After the vertical reframe at 28.125% scale and Vec2(Vec2 { x: 1393.3333333333333, y: 480.0 }), the same picture had 0 orange pixels in the candidate frame. | <a href="images/batch-189/2453/main.png" title="Original horizontal corner image"><img src="images/batch-189/2453/main.png" alt="Original horizontal corner image" width="110"></a> <a href="images/batch-189/2453/batch.png" title="Batch vertical reframe"><img src="images/batch-189/2453/batch.png" alt="Batch vertical reframe" width="110"></a><br>The CPU render contains 32,400 visible orange pixels in the original horizontal frame. All of them move outside the visible area in the batch&#x27;s vertical reframe. |
| [#2526](https://github.com/storytold/filmcraft/pull/2526) | `81c70852487d33011ed5b62729762bb3910b6f43` | 187 | Works in batch | Main returned success for a style request containing X and Y offsets, but its style had no offset fields. Combined stored a horizontal offset of 0.25, clamped the large vertical offset to −1.0 and returned it in the style. The CPU burn-in test moved the caption block in both axes while keeping it inside the frame. |  |
| [#3543](https://github.com/storytold/filmcraft/pull/3543) | `06d0363d6a88227ea0dc5f885fa8048c19e0ab01` | 190 | Works in batch | A request to select a range from captions 1 through 4 left only caption 4 selected on main; combined selected all four. Main rejected captions.selectTrack and ignored caption IDs on timeline.select. Combined selected all five for the track, accepted two caption IDs in the timeline request and converted all five selected captions into graphics. |  |
| [#3643](https://github.com/storytold/filmcraft/pull/3643) | `35931e8ebc1b02fe1589ff6414cd170733ae24da` | 188 | Works in batch | With only 99,887 of 398,631 bytes available, main reported that the media was still loading and could not open the source. The local merge opened it, decoded the first frame and matching PCM, and reported a late seek pending until the rest arrived. The late frame matched whole-file decoding (pixel level 120). Both roles produced the same coarse-timestamp sample levels [10, 10, 10, 15], including unturned access, and matched PCM cache accounting on repeated queries (two packets, 38,400 bytes before index growth). |  |

## Local merge notes

- **Batch 186.** The source audio merge kept main's separate sequence and media paths. The PR's fast source media rate and optional pitch correction use the current host callback; main's normal sequence audio and former sequence playback speed policy were retained.
- **Batch 186.** A test output device recorded CPU sample buffers. Linux device-driver latency and the physical speakers were outside the runtime check.
- **Batch 187.** #2526 kept current font style and wrapping behavior in project/src/caption.rs, engine/src/captions.rs and the Text panel. The local resolution adapted the submitted drag helper to the current Escape handling and inserted its X/Y controls alongside existing style controls. Translation conflicts kept both sets of entries.
- **Batch 187.** The verdict covers stored style and rendered offsets. The Text panel pointer test and screenshot were outside the run.
- **Batch 188.** Draft PR #3643 was checked on its exact head. The locally integrated checkout uses main's already-pinned Matroska index API and its existing timestamp rounding and audio-cache accounting. Reconciled conflicts in crates/codecs/src/mkv.rs and crates/codecs/src/mkv/index.rs by retaining those controls in the progressive table snapshot and routing both frame request variants through it. Updated the byte-size query to use the same pinned table as packet reads.
- **Batch 188.** Both roles drove the ordinary native MkvSource open, video-frame and audio-source interfaces in a locked Linux Release test using a generated four-second MJPEG/PCM Matroska. The source fixture models whole-byte prefix availability. Browser transfer, UI startup and browser latency were outside this check.
- **Batch 189.** Catalog conflicts were additive. The local merge kept main's menu-only dialog rule for both the existing media dialogs and the new Auto Reframe Sequence route. The first candidate build also found that the PR’s command initializer predated main’s required named-keys field. The local merge adds main’s standard empty value and retains the PR’s position and scale calculation.
- **Batch 189.** Both Linux Release fixtures use the production session command and CPU Program renderer. Main has no Auto Reframe Sequence command, so the PNGs compare the original horizontal frame and the candidate’s vertical result for the same orange corner image.
- **Batch 190.** #3543’s conflicts preserved whole-group clip toggle behavior and deduplication in engine commands, existing Track Select gestures and the current menu preflight. Caption range/track commands and the mixed-selection field were integrated without changing the current clip grouping behavior.
- **Batch 190.** These assertions cover caption selection commands and conversion, with the PR’s range/add controls. Box selection rendering and shortcuts were outside this targeted run.
