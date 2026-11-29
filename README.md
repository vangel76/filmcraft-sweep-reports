# FilmCraft PR sweep reports

Targeted runtime comparisons of FilmCraft pull requests on Linux, from Batch 101 onward.
[First pass, batches 1–100, and test method](readme-first-pass.md)

- **Works in batch** means the paired checks confirmed the intended behavior.
- **Fails in batch** means the combined build failed to compile or failed a targeted runtime check.
- **Inconclusive** means the available evidence did not establish a verdict.

| Batches | PRs tested | Works in batch | Fails in batch | Inconclusive |
| --- | ---: | ---: | ---: | ---: |
| [101–105](batches-101-105.md) | 26 | 25 | 1 | 0 |
| [106–110](batches-106-110.md) | 13 | 6 | 6 | 1 |
| [111–115](batches-111-115.md) | 11 | 9 | 2 | 0 |
| [116–120](batches-116-120.md) | 5 | 4 | 1 | 0 |
| [121–125](batches-121-125.md) | 14 | 14 | 0 | 0 |
| [126–130](batches-126-130.md) | 9 | 8 | 1 | 0 |
| [131–135](batches-131-135.md) | 8 | 7 | 1 | 0 |
| [136–140](batches-136-140.md) | 11 | 9 | 1 | 1 |
| [141–145](batches-141-145.md) | 8 | 6 | 2 | 0 |
| [146–150](batches-146-150.md) | 6 | 6 | 0 | 0 |
| [151–155](batches-151-155.md) | 7 | 5 | 0 | 2 |
| [156–160](batches-156-160.md) | 5 | 4 | 1 | 0 |
| [161–165](batches-161-165.md) | 7 | 7 | 0 | 0 |
| [166–170](batches-166-170.md) | 5 | 4 | 0 | 1 |
| [171–175](batches-171-175.md) | 5 | 4 | 1 | 0 |
| [176–180](batches-176-180.md) | 5 | 5 | 0 | 0 |
| [181–185](batches-181-185.md) | 7 | 7 | 0 | 0 |
| [186–190](batches-186-190.md) | 5 | 4 | 1 | 0 |
| [191–195](batches-191-195.md) | 5 | 5 | 0 | 0 |
| [196–200](batches-196-200.md) | 5 | 5 | 0 | 0 |
| [201–205](batches-201-205.md) | 11 | 11 | 0 | 0 |
| [206–210](batches-206-210.md) | 7 | 6 | 1 | 0 |
| [211–215](batches-211-215.md) | 6 | 5 | 1 | 0 |
| [216–220](batches-216-220.md) | 5 | 5 | 0 | 0 |
| [221–225](batches-221-225.md) | 5 | 5 | 0 | 0 |

<!-- BEGIN GENERATED VERDICT LISTS -->

## Failed PRs

- [#4339](https://github.com/storytold/filmcraft/pull/4339) · Both CLI builds exported six DNxHR video frames, confirmed by ffprobe. Both replies named the encoder as software. The combined CLI reply still omitted the promised machine-readable encoder_id and matched the baseline on this field. [Batch 102](batches-101-105.md#pr-verdicts)
- [#4551](https://github.com/storytold/filmcraft/pull/4551) · The submitted Threshold test fixture failed to compile with E0063 because its FxCtx initializer lacks mask_scale. The diagnostic test-only fixture set mask_scale to 1.0. Main had no Threshold filter. The diagnostic combined CPU filter passed inclusive cutoff, alpha retention, encoded color weighting and fractional cutoff. [Batch 106](batches-106-110.md#pr-verdicts)
- [#4351](https://github.com/storytold/filmcraft/pull/4351) · At the exact PR head, a standalone clean merge into the pinned baseline fails Cargo --locked because filmcraft-link is still recorded at 0.20.1 instead of workspace 0.21.0. After a local lock-only correction, the headless Craft Link fixture passed open, reopen and undo with the fake EffectCraft peer. [Batch 107](batches-106-110.md#pr-verdicts)
- [#5332](https://github.com/storytold/filmcraft/pull/5332) · A standalone clean merge of the stacked head fails Cargo --locked because filmcraft-link and filmcraft-plugins are recorded at 0.20.1 instead of 0.21.0. After the local lock-only correction, a benign test plugin requested its grant, appeared in the list, enabled and disabled its command, and was removed through the control surface. [Batch 107](batches-106-110.md#pr-verdicts)
- [#5186](https://github.com/storytold/filmcraft/pull/5186) · The standalone local merge rejected both the locked Release CLI build and locked Release engine test build. Cargo metadata gives the new workspace crate filmcraft-insta360 version 0.21.0, while its contributed Cargo.lock entry is 0.20.1. The same locked targets built on pinned main for Batch 103. The submitted tree did not reach the planned native INSV import or LRV proxy playback scenario. [Batch 108](batches-106-110.md#pr-verdicts)
- [#1182](https://github.com/storytold/filmcraft/pull/1182) · The stock locked CLI build refused its stale lockfile. A diagnostic build with the local workspace package version corrected produced six 160 × 90 AV1 Main frames at 24 fps (level index 8) and one 1920 × 1080 AV1 Main frame at 60000/1001 fps (level index 9). FFmpeg decoded both MP4s without errors. Main rejected both exports because no encoder was registered and created neither file. [Batch 109](batches-106-110.md#pr-verdicts)
- [#4366](https://github.com/storytold/filmcraft/pull/4366) · The required locked Release UI build failed with E0023. The PR’s one-field Target::SequencePlan match conflicts with main’s two-field variant. A separate Git merge-tree containing only #4366 reproduced the exact source mismatch. [Batch 110](batches-106-110.md#pr-verdicts)
- [#5357](https://github.com/storytold/filmcraft/pull/5357) · The isolated PR failed to build the locked Release CLI. Both fonts.rs:281 and layout.rs:352 in filmcraft-text pass a skrifa FontRef from read-fonts 0.44.0 into harfrust APIs that expect read-fonts 0.43.3, producing E0308. Pinned main's CLI completed the planned MCP sequence roundtrip and decoded 28,800 non-silent samples from a generated MP3. The candidate could not reach either runtime probe. [Batch 114](batches-111-115.md#pr-verdicts)
- [#3018](https://github.com/storytold/filmcraft/pull/3018) · Main’s live Create Captions menu immediately created one track. The combined UI Release build failed with E0433 at crates/ui-egui/src/panels/caption_dialog.rs:107 because craft_ui::ComboBox is unavailable, so runtime dialog checks could not run. [Batch 115](batches-111-115.md#pr-verdicts)
- [#5367](https://github.com/storytold/filmcraft/pull/5367) · Main lacked the frame-size commands and exported 1920 × 1080. The combined draft listed five presets and rendered distinct Fit and Fill 1080 × 1920 frames. It rejected 4 × 4 without changing output, and Undo restored the original pixels. Both resize replies incorrectly reported scaled: 0 because the underlying command returns a clips array. The runtime assertion on the transformed clip count failed. [Batch 118](batches-116-120.md#pr-verdicts)
- [#4148](https://github.com/storytold/filmcraft/pull/4148) · The submitted scene-detection test failed the locked Release engine build with E0063. Its ClipScenes fixture lacks unanalysed, which main already requires. After adding unanalysed=false in a test-only overlay, the headless proxy attached and the scene result split the clip in two with one source marker. The pending job was cancelled after reopening, and proxy queue ordering passed. Main left completed jobs pending. [Batch 127](batches-126-130.md#pr-verdicts)
- [#2406](https://github.com/storytold/filmcraft/pull/2406) · The exact submitted Release integration test failed with E0425 because Value lacked an import. With only that test import added, the wheel case ran. Main kept video and audio heights at 60/60. Combined resized video alone with Option and both with Shift, scrolled audio vertically with Cmd, and preserved timeline zoom and sideways scroll in the clip region. [Batch 134](batches-131-135.md#pr-verdicts)
- [#1631](https://github.com/storytold/filmcraft/pull/1631) · The submitted TrackItem test initializer is missing maintain_pitch, which stopped the locked Release UI test build with E0063. With that test fixture adapted, the batch painted positive peaks above the center line and negative peaks below it. Main drew both upward from the bottom, which stayed available in the batch’s rectified mode. [Batch 136](batches-136-140.md#pr-verdicts)
- [#3766](https://github.com/storytold/filmcraft/pull/3766) · The required locked Release GUI target failed with E0425 in panels.rs. The exact PR adds a call to dragging(ctx), a helper main removed. The call is outside the resolved conflicts. Both CLIs still passed mixed placement, one Undo and incompatible-stream rejection. Main displayed both generated Project rows without order badges. [Batch 144](batches-141-145.md#pr-verdicts)
- [#4766](https://github.com/storytold/filmcraft/pull/4766) · The submitted tabbed-monitor test imported removed SplitAxis/SplitSize and private Layout/Node types, which blocked the locked Release UI integration target. With a test-only update, main lost Source transport when keyboard focus moved to Project. The batch kept Space on the visible Source at that step, but Source playback was still running after returning to the Timeline, bringing the Program tab forward and pressing Space. Existing export-preview transport passed in both roles. [Batch 145](batches-141-145.md#pr-verdicts)
- [#2525](https://github.com/storytold/filmcraft/pull/2525) · The submitted locked Release render test target failed to compile with four errors. After adapting only those fixtures, the batch used a transition step and passed both CPU pixel checks. At the midpoint, main's samples for the two scaled clips were [1.0, 0.0, 0.0, 1.0]/[0.0, 0.0, 0.5, 0.5]; the batch gave [0.5, 0.0, 0.0, 0.5]/[0.0, 0.0, 0.5, 0.5]. The translucent matte center changed from [0.7509804, 0.0, 0.24901961, 1.0] to [0.5, 0.0, 0.24901961, 0.7490196]. The first clip's red and alpha both reached 0.5, and the second clip kept the expected premultiplied blue. [Batch 159](batches-156-160.md#pr-verdicts)
- [#4814](https://github.com/storytold/filmcraft/pull/4814) · The tests dragged Source Monitor media and a Project item from their floating viewports onto the root Timeline. The main timeline had 0 and 0 clips after the two drops; the batch had 0 and 0. The existing root-Source-to-floating-Timeline control also passed on both Release builds. [Batch 174](batches-171-175.md#pr-verdicts)
- [#2453](https://github.com/storytold/filmcraft/pull/2453) · The batch created a new 1080 × 1920 sequence, kept the original untouched and removed the copy with one undo. The corner picture had 32400 orange pixels in the original CPU frame. After the vertical reframe at 28.125% scale and Vec2(Vec2 { x: 1393.3333333333333, y: 480.0 }), the same picture had 0 orange pixels in the candidate frame. [Batch 189](batches-186-190.md#pr-verdicts)
- [#3812](https://github.com/storytold/filmcraft/pull/3812) · The submitted Release test target failed to compile against the pinned main because two authored fixture calls omit current DeviceCaps and LayerFx turns arguments. With only those fixture arguments supplied, an actual Vulkan readback dispatched both effects where main dispatched neither and changed 9,030 Camera Shake and 5,850 RGB Split channel samples. The end-to-end authored export renderer passed 12 configurations, with maximum p99 pixel error 1 of 255 and maximum mean error 0.156. [Batch 206](batches-206-210.md#pr-verdicts)
- [#3832](https://github.com/storytold/filmcraft/pull/3832) · All nine paired luma, blue and hue-vs-saturation dispatch checks ran on Vulkan and passed, with maximum relative difference 7.87e-5 and zero threshold flips. The authored reel-grade comparison also passed. The authored all-curves test repeatedly failed its PQ extreme-curve case on the RTX 5090: maximum relative difference 1.93e-3 against its 1.0e-3 limit, with zero threshold flips. [Batch 214](batches-211-215.md#pr-verdicts)

## Inconclusive PRs

- [#2518](https://github.com/storytold/filmcraft/pull/2518) · Three paired 24-track, 3-insert runs each measured 10 s of stereo audio on the same pinned logical core. Main took 0.817, 1.204, 1.105 CPU s and the batch took 1.027, 0.803, 1.046 CPU s. Median CPU time changed by -7.1%. The candidate matched the reference reverb samples bit for bit and kept live automation holds after the final keyframe. [Batch 110](batches-106-110.md#pr-verdicts)
- [#4769](https://github.com/storytold/filmcraft/pull/4769) · Both independently rebuilt locked Release UIs moved the Out edges of two selected clips by the same amount and restored both in one Undo. The paired gesture did not separate the batch from pinned main. [Batch 136](batches-136-140.md#pr-verdicts)
- [#3593](https://github.com/storytold/filmcraft/pull/3593) · Both Release builds sent the generated local PNG to the mocked OS opener for Edit Original and Reveal. Both rejected the local notes.txt item before the opener. This use case preserved the existing behavior and showed no observable difference. [Batch 153](batches-151-155.md#pr-verdicts)
- [#2268](https://github.com/storytold/filmcraft/pull/2268) · Both builds wrote the queued and retried WAV bytes for the original project even after switching to a project with different audio and after closing it. Combined also passed its new reader-release and media-pool isolation checks. The paired output did not distinguish the two builds on this scenario. [Batch 154](batches-151-155.md#pr-verdicts)
- [#3825](https://github.com/storytold/filmcraft/pull/3825) · Main still indicated the stalled device clock after eight fixture steps. Combined had switched away from it but had advanced no farther than the test’s 0.5-second threshold. Neither run reached the Source reopen check. Combined passed both Program controls, preserving playback with an always-stalled device and keeping the hardware clock for a working one. [Batch 169](batches-166-170.md#pr-verdicts)

<!-- END GENERATED VERDICT LISTS -->
