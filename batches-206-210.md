# FilmCraft sweeps 206–210

- **Works in batch** means the paired checks confirmed the intended behavior.
- **Fails in batch** means the combined build failed to compile or failed a targeted runtime check.
- **Inconclusive** means the available evidence did not establish a verdict.

## Tested builds

| Batch | Area | Baseline commit | Combined commit | PRs tested | Works | Fails | Inconclusive |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 206 | Vulkan Camera Shake and RGB Split | `99073f6e407140f9da3850a7d376de7d44d14a18` | `2b668fa83046ccffc47e03805867ae1da9d4e7ea` | 1 | 0 | 1 | 0 |
| 207 | GPU Rounded Crop and Drop Shadow | `99073f6e407140f9da3850a7d376de7d44d14a18` | `2a1ffaf1160200beb769519bf3f0d93b0a7b7adb` | 1 | 1 | 0 | 0 |
| 208 | Advanced SDR Color Grading and stabilizer framing on Vulkan | `99073f6e407140f9da3850a7d376de7d44d14a18` | `a096d6c76504afdd228debe7dcba9c6e08480e55` | 1 | 1 | 0 | 0 |
| 209 | Vulkan deep compositor stack | `99073f6e407140f9da3850a7d376de7d44d14a18` | `65f33dc02fc762327a1a5787a1bc4f9b5e1178f4` | 1 | 1 | 0 | 0 |
| 210 | GPU HDR compositing, log decoding, and Lumetri | `99073f6e407140f9da3850a7d376de7d44d14a18` | `8a513a857b8fdddb355cfc1c6167ddeeaf3f8642` | 3 | 3 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations | Images |
| --- | --- | --- | --- | --- | --- |
| [#3213](https://github.com/storytold/filmcraft/pull/3213) | `9c093fd2f6f4be30116afa16cbb6f8be09c7476b` | 210 | Works in batch | Main composed the three HDR fixtures on the CPU and displayed the finished images. The batch composed fractional-alpha PQ and HLG fixtures and a PQ-to-SDR cross-dissolve as GPU layers, with p99 1 and mean RGB error at most 0.169. The separate unsupported wipe control preserved the CPU frame without a second tone map. |  |
| [#3219](https://github.com/storytold/filmcraft/pull/3219) | `25fc87b4741cdbc4a2d16bee242b4974e67a4ba3` | 210 | Works in batch | Main had no GPU input shader parameters for S-Log3. The batch uploaded its actual decode lookup table, read back three chroma ramps into HLG with p99 1 and mean at most 0.11, and matched the CPU through an additional active effect stage at the same p99. |  |
| [#3220](https://github.com/storytold/filmcraft/pull/3220) | `307d733f0fff68240dabba34514270025b60b323` | 210 | Works in batch | Main did not admit the HDR Lumetri operation in either PQ or HLG. The batch dispatched four grades in each HDR space. The GPU matched the CPU at maximum relative difference 6.52e-5 with no flips. Dedicated fixtures verified that HDR Specular changed bright pixels before comparing them. |  |
| [#3812](https://github.com/storytold/filmcraft/pull/3812) | `519be5ec0e9e18f2918f4577eec709ff993ad774` | 206 | Fails in batch | The submitted Release test target failed to compile against the pinned main because two authored fixture calls omit current DeviceCaps and LayerFx turns arguments. With only those fixture arguments supplied, an actual Vulkan readback dispatched both effects where main dispatched neither and changed 9,030 Camera Shake and 5,850 RGB Split channel samples. The end-to-end authored export renderer passed 12 configurations, with maximum p99 pixel error 1 of 255 and maximum mean error 0.156. |  |
| [#4182](https://github.com/storytold/filmcraft/pull/4182) | `c0fb416eea10413c2dadc5c020035998dbe38471` | 207 | Works in batch | Main produced a supported GPU Tint control but did not admit Rounded Crop or Drop Shadow to the GPU effect stage. The batch ran 48 effect-chain fixture variants through Vulkan with no threshold flips and maximum relative difference 1.56e-04. The composited layer check read back both playhead positions with p99 1 and mean at most 0.281 over 8-bit RGB. |  |
| [#4835](https://github.com/storytold/filmcraft/pull/4835) | `7b35cb20d58088662f7980a750d094976a71930a` | 209 | Works in batch | Real Vulkan readback drew 24 of 40 layers on main, dropping the first 16 columns. The batch drew all 40 columns. Both Release builds also drew all 16 control layers before and after the deep frame. The PR-authored deep-stack test passed on the same adapter. |  |
| [#5311](https://github.com/storytold/filmcraft/pull/5311) | `c68ca2795929db1a271a338e437939045fc3228b` | 208 | Works in batch | Main's advanced SDR grade used zero GPU effect layers. The candidate kept the full grade on one GPU layer and read back 59.97 dB PSNR against the CPU reference (8-bit p99 1, maximum difference 2). All 44 authored SDR section and scale cases passed, including LUTs, curves, wheels, HSL Secondary and Sharpen. Separate Vulkan parity checks passed for shaped LUTs and crop/synthesize-edges framing, and the LUT cache test verified reuse and release. | <a href="images/batch-208/5311/advanced-sdr-vulkan.png" title="Candidate · advanced SDR grading on Vulkan"><img src="images/batch-208/5311/advanced-sdr-vulkan.png" alt="Candidate · advanced SDR grading on Vulkan" width="110"></a><br>The synthetic SDR fixture rendered on the candidate’s single Vulkan layer with advanced grading enabled. Pixel comparison against the independent CPU reference yielded 59.97 dB PSNR. |

## Local merge notes

- **Batch 206.** The local documentation merge retains the current names and includes the two new accelerated effects.
- **Batch 206.** The probe required the physical discrete NVIDIA GeForce RTX 5090 with Vulkan, driver 620.73.04. The compatibility overlay changed only the two stale authored fixture calls to supply current renderer capabilities and neutral quarter-turns. It also logged the adapter selection in the authored export case.
- **Batch 207.** The local documentation resolution in docs/hardware-parity.md kept the current Color Grading display name and counted the actual combined effect list, including Rounded Crop and Drop Shadow.
- **Batch 207.** Three existing candidate test literals now specify zero source rotation to match the original fixture with the current LayerFx fields. The first compile diagnostic is retained. The baseline overlay adds a supported Tint control and queries the two previous effect routes.
- **Batch 208.** Draft #5311 merged without conflict into the pinned main. Paired locked Linux Release drove the normal Color Grading plan and Vulkan compositor on generated footage. The basic SDR grade was a positive GPU control for both builds.
- **Batch 208.** The candidate also ran its authored unit tests on the RTX 5090 Vulkan adapter. They exercise SDR grading, shaped LUTs, table retention and Warp Stabilizer framing operations with synthetic corrections. Clip analysis, HDR grading and platform decoder probing are outside this scope.
- **Batch 209.** The probe used the real discrete NVIDIA GeForce RTX 5090 Vulkan compositor, driver 620.73.04. A CPU render of the same generated one-pixel layers provided an independent all-white oracle.
- **Batch 209.** The local merge preserved the current upload conversions and adopted the PR's eviction after all layers are uploaded. The control renders the 16-layer frame before and after the 40-layer frame with the same compositor.
- **Batch 210.** #3213 preserved main’s device-capability gating in crates/render/src/plan.rs, retained 16-bit plane preparation alongside preview provenance in crates/ui-egui/src/frames.rs, and adapted the shared golden test helper to current planner capabilities.
- **Batch 210.** #3219 and #3220 shared the same planner conflict. The local resolution kept the input log shader table, current transition and adjustment capabilities and #3220’s supported display-transform gate. A test literal sets zero source rotation to retain the fixture after LayerFx changed.
- **Batch 210.** The baseline test overlay pins the three CPU image plans and confirms that the S-Log3 and HDR Lumetri routes are absent while supported GPU Tint executes. The first local compile diagnostic and final runtime logs are retained.
