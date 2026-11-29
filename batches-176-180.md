# FilmCraft sweeps 176–180

- **Works in batch** means the paired checks confirmed the intended behavior.
- **Fails in batch** means the combined build failed to compile or failed a targeted runtime check.
- **Inconclusive** means the available evidence did not establish a verdict.

## Tested builds

| Batch | Area | Baseline commit | Combined commit | PRs tested | Works | Fails | Inconclusive |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 176 | Graphics text caret and Delete | `99073f6e407140f9da3850a7d376de7d44d14a18` | `dd1ae87f77e6c4dc2f3e3ecec1f3a6ba6fa21e29` | 1 | 1 | 0 | 0 |
| 177 | AVI header parameter sets | `99073f6e407140f9da3850a7d376de7d44d14a18` | `32a46b093911d2ff345f3d4034851aeb749bd503` | 1 | 1 | 0 | 0 |
| 178 | Video scopes during a color-wheel drag | `99073f6e407140f9da3850a7d376de7d44d14a18` | `29cdc139cc5ff46ec76ebeccef2fc8b42ce770e6` | 1 | 1 | 0 | 0 |
| 179 | Preview worker default and job records | `99073f6e407140f9da3850a7d376de7d44d14a18` | `068a25e93a6e1131a1dd27c013d32708bf8b7ca9` | 1 | 1 | 0 | 0 |
| 180 | Stacked engine notifications | `99073f6e407140f9da3850a7d376de7d44d14a18` | `0d180dbbc64a51579ea39a70d29aaca33e0af87e` | 1 | 1 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations | Images |
| --- | --- | --- | --- | --- | --- |
| [#2303](https://github.com/storytold/filmcraft/pull/2303) | `5f06df0a11490c1b7179e0beb497cc264f4f9a65` | 177 | Works in batch | The batch matched 11 out-of-order seeked frames per generated AVI across H.264 global headers, H.264 avcC and HEVC global headers. Main matched 0/11 for H.264 global header, 0/11 for H.264 avcC, 0/11 for HEVC global header. The in-band H.264 and MP3 control passed for both builds. |  |
| [#2468](https://github.com/storytold/filmcraft/pull/2468) | `dbf3d899e40455e7ab63f08a0387e7b383bf866a` | 180 | Works in batch | The paired UI runtime showed no individual toast elements on main. The batch showed the scrub message and mask error at the same time, retained the error text in the status bar and dismissed only the first message. All four submitted Release toast unit tests passed, including deduplication, stack size and expiry. | <a href="images/batch-180/2468/batch.png" title="Batch stacked notifications"><img src="images/batch-180/2468/batch.png" alt="Batch stacked notifications" width="110"></a><br>The batch displays the scrub notice and mask-tracking error together above the status bar. |
| [#4827](https://github.com/storytold/filmcraft/pull/4827) | `2d87cf1334e1808952b7b81598156681aa37503b` | 178 | Works in batch | Both committed multiple color corrections during the held-pointer gesture. Main retained the pre-drag scopes signal through the 120-second observation window. Combined measured a changed signal while the wheel was still held and persisted the Midtones setting after release. |  |
| [#5379](https://github.com/storytold/filmcraft/pull/5379) | `edf361363e35486f254a4a69e9b06baaedfd2371` | 176 | Works in batch | In the live text layer, main’s first two Right steps stopped at UTF-8 bytes 3 and 6 inside the first Thai letter cluster. The batch stepped directly to byte 9, then 15, 16 and 27, and Left returned through whole grapheme boundaries. Forward Delete removed the whole Thai cluster or joined emoji. Backspace still removed only the preceding tone mark. |  |
| [#5380](https://github.com/storytold/filmcraft/pull/5380) | `606e47af4cab1e5c3e006f3256a523cac2e65432` | 179 | Works in batch | Main used six workers with and without the environment override and rejected ui.jobRecords. The batch used one worker by default and three with FILMCRAFT_FRAME_WORKERS=3. Profiling started off, recorded 3 sequence job(s) from normal preview seeks when enabled with queue, source, render, wall and CPU timings, and returned an empty recording after disabling. |  |

## Local merge notes

- **Batch 176.** The exact PR head merged into the pinned main without conflicts.
- **Batch 176.** Both locked Linux Release desktop harnesses used the same normal Type tool, text input, arrow-key, Delete and Backspace actions. The witness used Thai combining marks and a joined emoji instead of asserting only an internal helper.
- **Batch 177.** The AVI merge kept main's iterator that reads one packet head at a time and added the PR's header setup to the first head. The decoder adapters use main's craft-video types. The updated AVI display-order note moved to the surviving codec docs.
- **Batch 177.** The paired Release CPU cases used generated 160 × 120, 25 fps clips. Every tested frame is compared byte for byte in planar YUV against the same FFmpeg oracle. The input SHA-256 values matched across roles.
- **Batch 178.** #4827’s scopes.rs resolution preserved the current asynchronously scheduled SDR and HDR signal workers. The batch fed the SDR worker the submitted best available cached frame and kept the HDR throttling.
- **Batch 178.** The baseline instrumentation adds the submitted wheel automation rectangle and test. It changes no drag or scopes logic. An earlier attempt had no rectangle, and the first compiled instrumented run was interrupted. Both are recorded with the standalone rerun.
- **Batch 179.** The exact PR head merged into the pinned main without conflicts.
- **Batch 179.** Both locked Linux Release desktop harnesses used the same real UI control channel and normal timeline seeks with hardware decoding disabled. A second launch of each test binary checked the environment override. The fixture measured the worker count and the telemetry contract without comparing playback throughput.
- **Batch 180.** The local merge moved the new hooks to main's split app logic, refresh and paint methods. It retained current status-bar updates while also routing the same messages to the stack.
- **Batch 180.** The paired Release UI fixture emitted the existing Audio Scrub notification, queued a synthetic error through the engine event API, read the live automation elements, then clicked the first message.
