# FilmCraft sweeps 221–225

- **Works in batch** means the paired checks confirmed the intended behavior.
- **Fails in batch** means the combined build failed to compile or failed a targeted runtime check.
- **Inconclusive** means the available evidence did not establish a verdict.

## Tested builds

| Batch | Area | Baseline commit | Combined commit | PRs tested | Works | Fails | Inconclusive |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 221 | NVDEC pinned readback pixel parity | `99073f6e407140f9da3850a7d376de7d44d14a18` | `d04e6011336a5a35d3416c2593b5cd761d620e66` | 1 | 1 | 0 | 0 |
| 222 | GPU camera log and Input LUT | `99073f6e407140f9da3850a7d376de7d44d14a18` | `3b25474075443b692bd0256da2be776f83f06cc2` | 1 | 1 | 0 | 0 |
| 223 | Hardware decoder decline status and metrics | `99073f6e407140f9da3850a7d376de7d44d14a18` | `2467d3b72efbaf4b554a35f2f3f27d663830a0cb` | 1 | 1 | 0 | 0 |
| 224 | Vulkan export from HDR working space | `99073f6e407140f9da3850a7d376de7d44d14a18` | `c6ae6234b26f8f0afcc2031d73930dd3512c4feb` | 1 | 1 | 0 | 0 |
| 225 | Hardware Optical Flow Track and Vulkan overlay | `99073f6e407140f9da3850a7d376de7d44d14a18` | `7317456decb8612983cbedcd382d643c274b92e4` | 1 | 1 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations | Images |
| --- | --- | --- | --- | --- | --- |
| [#2754](https://github.com/storytold/filmcraft/pull/2754) | `7a1c9c0eec020d8c8556f22a6f080ff85085eb2e` | 223 | Works in batch | Both roles decoded actual changing H.264 pictures on NVDEC with no software fallback. Main counted three injected declines and showed no reason. The candidate waited for the existing Saved notice, then painted the two distinct reasons and listed the same two in perf.stats. A repeat decline increased the count without adding a duplicate reason, and the notice did not return after dismissal. | <a href="images/batch-223/2754/decoder-decline-status.png" title="Candidate decoder-decline status with controlled inputs"><img src="images/batch-223/2754/decoder-decline-status.png" alt="Candidate decoder-decline status with controlled inputs" width="110"></a><br>The bottom status bar shows two separately injected decoder-decline reasons. The ordinary H.264 control used real NVDEC without fallback in both builds. |
| [#3071](https://github.com/storytold/filmcraft/pull/3071) | `a02f089a97d1c0f76f808a7fc0d27422963a5081` | 221 | Works in batch | Main NVDEC matched software on 36 H.264, 36 HEVC Main and 36 HEVC Main 10 frames. The batch matched the same 108 pictures through the physical pinned asynchronous CUDA stream and again through forced ordinary host memory. Direct hardware decoder identity, every frame plane, metadata and presentation order were checked. Performance timing was outside this check. |  |
| [#3221](https://github.com/storytold/filmcraft/pull/3221) | `a93dc6b9a9c8e73c35b2901c5b8a149cc54c7c25` | 224 | Works in batch | Main used the GPU for all three SDR controls but sent all six PQ and HLG frames to the CPU. In the batch, PQ used 3 GPU frames with 0 fallbacks and a maximum 8-bit RGB difference of 0. HLG used 3 GPU frames with 0 fallbacks and a maximum 8-bit RGB difference of 0. The PNGs decode to the expected size and contain nonblank content. GPU Off recorded zero GPU work on both builds. |  |
| [#5064](https://github.com/storytold/filmcraft/pull/5064) | `d6c7d3f8288899cf9e7225ecda75881e794dc8e5` | 225 | Works in batch | Main reported an unknown command and kept the original clip. The batch estimated all 12 frames via NVIDIA NVOFA and drew all 12 overlays on GPU (NVIDIA GeForce RTX 5090) via Vulkan, with zero CPU fallbacks. FFmpeg decoded 12 ProRes 4444 frames. The center of each frame measured 5.93 pixels rightward against 6 pixels in the fixture, and at most 0.02 pixels vertically. The overlay aligned to the original on the next track, and one Undo restored the sequence. |  |
| [#5381](https://github.com/storytold/filmcraft/pull/5381) | `e9e80526f29630b4037e9232198713785522359f` | 222 | Works in batch | Main had no GPU transform for either tested F-Log2 range and kept the resolved Input LUT off the GPU. The batch exercised 12 log/range cases with worst linear difference 6.26e-4 and at most one output code. Two non-identity Input LUTs changed pixels, and the GPU result matched the CPU with maximum relative difference 5.31e-7. |  |

## Local merge notes

- **Batch 221.** The local CUVID merge preserved current separate chroma stride handling and integrated the PR's device readback callback.
- **Batch 221.** A temporary observation overlay only logs the chosen readback branch after it completes. It is outside the recorded merge. The test uses the direct Linux NVDEC decoder on NVIDIA GeForce RTX 5090 driver 620.73.04, with three normal FFmpeg-generated moving patterns.
- **Batch 222.** The exact PR merged cleanly. The test-only baseline overlay includes a working GPU Tint readback so the missing paths are observable with the same active device.
- **Batch 222.** The verdict is restricted to camera log decoding in the shader and the Color Grading Input LUT. Intel oneVPL 4:2:2 decoding, Windows DX12 and the reported playback throughput and memory figures were outside this Linux GPU check.
- **Batch 223.** Locally integrated exact #2754 on pinned main. Kept main's translations and status bar label, adding the exact new string key in the nine locale catalogs and relocating decline handling into the current app/frame.rs. A click clears the old message before a queued decline is shown.
- **Batch 223.** Locked Linux Release first decoded an ordinary generated H.264 clip using only the registered NVIDIA NVDEC backend. Then both roles ran the portable UI and perf.stats diagnostic flow. The test injects ordinary decline reasons on Linux because original Windows Media Foundation failure paths require Windows.
- **Batch 224.** The exact #3221 head carries #3213 at 9c093fd2f6f4be30116afa16cbb6f8be09c7476b and #3219 at 25fc87b4741cdbc4a2d16bee242b4974e67a4ba3 as transitive support. Their paired runs are recorded in Batch 210. The first build here hit two missing LayerFx.turns fields from those supporting revisions. The retry overlays neutral turns: 0 in both inherited test-only calls. No runtime code changed during the retry.
- **Batch 224.** The local merge preserved main's device caps, adjustment layer and transition planning, direct RGBA8 path for plain sequences, and raw-16 preview preparation. Managed sequences use the float readback and the PR's display transform for SDR output.
- **Batch 224.** The paired locked Release fixture required the real RTX 5090 Vulkan export renderer. It used FilmCraft’s actual export API, same generated project in SDR, PQ and HLG working spaces and the same PNG exporter with GPU Auto and Off. The comparisons cover SDR output from the HDR working spaces.
- **Batch 225.** Local conflicts retained the current Script commands, optional adapter features, macOS thread scheduling and both documentation additions. The candidate registers the added Optical Flow Track commands and uses the existing adapter-selection rules through its shared-device factory.
- **Batch 225.** Both locked Release CLI builds enable the Vulkan backend and use the same generated 12-frame, 320 × 192 translated texture. NVIDIA's capability is exercised through Optical Flow Track's real synchronous CLI command. FFmpeg and ffprobe are independent output oracles.
