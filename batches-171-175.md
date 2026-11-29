# FilmCraft sweeps 171–175

- **Works in batch** means the paired checks confirmed the intended behavior.
- **Fails in batch** means the combined build failed to compile or failed a targeted runtime check.
- **Inconclusive** means the available evidence did not establish a verdict.

## Tested builds

| Batch | Area | Baseline commit | Combined commit | PRs tested | Works | Fails | Inconclusive |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 171 | Decoded still cache eviction | `99073f6e407140f9da3850a7d376de7d44d14a18` | `e5794a4bc78f9c58ab6d87c71d6db018eba83dff` | 1 | 1 | 0 | 0 |
| 172 | Graphic-layer clipboard and pins | `99073f6e407140f9da3850a7d376de7d44d14a18` | `5bce500e5641d9fe925ee7df079279b4b1f420bb` | 1 | 1 | 0 | 0 |
| 173 | Individual Timeline track heights | `99073f6e407140f9da3850a7d376de7d44d14a18` | `30a51af3043f4d1040159cd32e2479af8cf972c5` | 1 | 1 | 0 | 0 |
| 174 | Native Source and Project drags | `99073f6e407140f9da3850a7d376de7d44d14a18` | `778daf4470c32a16f808246afa05b306dd13b291` | 1 | 0 | 1 | 0 |
| 175 | Apple Lossless audio export | `99073f6e407140f9da3850a7d376de7d44d14a18` | `cd57303b72d97e5adc0e76fec5dbef7d941dabce` | 1 | 1 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations | Images |
| --- | --- | --- | --- | --- | --- |
| [#1495](https://github.com/storytold/filmcraft/pull/1495) | `9f343cb85e95b501baeae2b05bb65bc70fdd4a5f` | 173 | Works in batch | Starting from 24-point rows, main’s V1 and A1 drags grew all video and audio tracks to 39. The batch grew only V1 and A1. Expand and Minimize temporarily made each row the common height, their second keypress restored the individual heights, and a new app session reopened the same measurements from the saved project. | <a href="images/batch-173/1495/main.png" title="Pinned main track heights"><img src="images/batch-173/1495/main.png" alt="Pinned main track heights" width="110"></a> <a href="images/batch-173/1495/batch.png" title="Batch individual track heights"><img src="images/batch-173/1495/batch.png" alt="Batch individual track heights" width="110"></a><br>After the same V1 and A1 divider drags, main resizes all tracks. The batch changes only those two tracks from 24 to 39 pixels. |
| [#2460](https://github.com/storytold/filmcraft/pull/2460) | `552f68eabaa94b236d711c591fa710e4decccc6e` | 172 | Works in batch | Main created and listed the rectangle and ellipse but reported all three layer clipboard commands as unknown. Combined copied and pasted in order, preserved the style, undid a paste in one step and duplicated selected layers in place. Both copied pins moved to the copied target, while an unmatched pin was cleared when pasted into a different graphic even if its layer IDs coincided. |  |
| [#2564](https://github.com/storytold/filmcraft/pull/2564) | `a33aa7420d1186e427334fbd992ba633ea40a5d5` | 171 | Works in batch | Both builds reused the first still's decoded frame for a warm repeat. After opening and drawing two more stills, main retained that first allocation. The batch returned a newly decoded frame with exactly the first still's original pixels. Both builds passed opened-still and image-sequence orientation controls. |  |
| [#4422](https://github.com/storytold/filmcraft/pull/4422) | `068e69df3ec28b87a94230e4993b496d312eb15b` | 175 | Works in batch | Main reported unknown ALAC format and wrote the WAV control. Combined produced 16- and 24-bit stereo M4A with 72,000 samples per channel, exactly matching WAV in both decoders. FFprobe reported ALAC, 48 kHz and 18 packets. ALAC in MP4 and MOV, 5.1 channel placement and unsupported sample-format refusal also passed. |  |
| [#4814](https://github.com/storytold/filmcraft/pull/4814) | `0d1f0064fd6bd492f76cc7a79a9f0bcb8bdd98a2` | 174 | Fails in batch | The tests dragged Source Monitor media and a Project item from their floating viewports onto the root Timeline. The main timeline had 0 and 0 clips after the two drops; the batch had 0 and 0. The existing root-Source-to-floating-Timeline control also passed on both Release builds. |  |

## Local merge notes

- **Batch 171.** The local merge retained main's EXIF orientation and decompression paths, forwarded decoded orientation through the PR's cache structure, and kept main's animated-cache telemetry alongside the new still-cache counters.
- **Batch 171.** The probe used three 4 × 4 PNGs and reduced the candidate cache ceiling from 1 GiB to 160 bytes in the temporary test overlay. This reaches the same production eviction path with three 64-byte decoded frames. The original ceiling was preserved in the candidate commit.
- **Batch 172.** #2460 conflicts preserved the clip Transition clipboard and existing menu toggle logic in engine/src/lib.rs and ui-egui/src/menus.rs. The graphic context-menu addition was moved to the current graphics/properties.rs, preserving the main graphics module and input-method handling.
- **Batch 172.** Main reused the checksum-verified Release CLI from the exact pinned commit. The current sweep relies on command behavior and project state for the verdict.
- **Batch 173.** Local conflicts kept main’s split app and Timeline modules. The PR’s view fields moved to project/src/view.rs, its view synchronization to app/prefs.rs, its row calculation to timeline/layout.rs, and its drag and bulk actions to timeline/{headers,ruler}.rs. The original headless tests moved into the current integration-test module beside main’s shape checks.
- **Batch 173.** Both pinned Linux Release desktop tests ran the same primary-button drag and key input through the control channel, measured actual row geometry, and used the normal Save As and Open commands.
- **Batch 174.** The dock merge moved the added native drag-ghost call into main's current floating panel body hook. The drop state retained main's framework Escape handling and the PR's originating-viewport ownership.
- **Batch 174.** The production UI ran separate root and floating viewport frames under the native-window stand-in. Both roles used the same pointer sequence and a normal built-in demo media fixture. The test did not open physical native desktop windows.
- **Batch 175.** #4422 conflicts kept the current Cargo.toml craft-libs revision and feature set, adding the submitted alac-encode feature already available there. Both documentation changes were kept in docs/gaps.md.
- **Batch 175.** FFmpeg and FFprobe ran on Linux alongside the application’s own decoder. The test runner required one executed case per command and checked for fixture skips.
