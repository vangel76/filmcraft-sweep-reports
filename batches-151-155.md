# FilmCraft sweeps 151–155

- **Works in batch** means the paired checks confirmed the intended behavior.
- **Fails in batch** means the combined build failed to compile or failed a targeted runtime check.
- **Inconclusive** means the available evidence did not establish a verdict.

## Tested builds

| Batch | Area | Baseline commit | Combined commit | PRs tested | Works | Fails | Inconclusive |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 151 | Motion through transitions | `99073f6e407140f9da3850a7d376de7d44d14a18` | `f3ae4f1b322edebcf34a6b638cfc32b1287f0454` | 1 | 1 | 0 | 0 |
| 152 | Release idle decoder cache | `99073f6e407140f9da3850a7d376de7d44d14a18` | `6790554ab20e5fb75ac8d871709cc038a3de9335` | 1 | 1 | 0 | 0 |
| 153 | Italian and Thai text with local media menus | `99073f6e407140f9da3850a7d376de7d44d14a18` | `0b7bf03ea2d59d1ff2bbc160e17f13176dd2cda0` | 3 | 2 | 0 | 1 |
| 154 | Queued export across a project switch | `99073f6e407140f9da3850a7d376de7d44d14a18` | `cc8e77d257da9e8da51305152380fda8c040feec` | 1 | 0 | 0 | 1 |
| 155 | Long recording transcription | `99073f6e407140f9da3850a7d376de7d44d14a18` | `7aa5cc65c8adea791282be5f4250c0c71d828608` | 1 | 1 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#2268](https://github.com/storytold/filmcraft/pull/2268) | `3c200f2f7027c1e04cb93004795fd1edb655353e` | 154 | Inconclusive | Both builds wrote the queued and retried WAV bytes for the original project even after switching to a project with different audio and after closing it. Combined also passed its new reader-release and media-pool isolation checks. The paired output did not distinguish the two builds on this scenario. |
| [#3593](https://github.com/storytold/filmcraft/pull/3593) | `2104a430a0cebe2cdf0c65ec35cd0dba36509e4a` | 153 | Inconclusive | Both Release builds sent the generated local PNG to the mocked OS opener for Edit Original and Reveal. Both rejected the local notes.txt item before the opener. This use case preserved the existing behavior and showed no observable difference. |
| [#5370](https://github.com/storytold/filmcraft/pull/5370) | `ec00d543e6e52b2232609391beebddc769e687bb` | 153 | Works in batch | The software caption renderer's wrap routine left the space-free Thai subtitle on one line on main. It returned 4 lines in the batch without starting a line at a combining mark or dropping characters. The Latin control wrapped into the same two lines in both builds. |
| [#5373](https://github.com/storytold/filmcraft/pull/5373) | `fbc4bf797778024ceff134af6048af03f3aa329b` | 155 | Works in batch | The one-second control sent 16,000 mono samples to the recognizer in both builds. Main rejected the 75-minute recording with “none of the clips has audio to transcribe”. The batch delivered all 72,000,000 mono samples at 16 kHz to the recognizer and returned its word in the transcript. |
| [#5375](https://github.com/storytold/filmcraft/pull/5375) | `9d027aca1d30d58e9dd44adf14121f0e0b36ec1b` | 153 | Works in batch | Selecting Italian from the FilmCraft Language menu left five sampled strings in English on main. The batch returned the specified Italian labels for Add Script Mark, Cancel relink, Caption Export Settings, Choose a script and Clear History. |
| [#5376](https://github.com/storytold/filmcraft/pull/5376) | `a7f6af54b4d3548192fbdb067d1f9cb7b5c24ef6` | 151 | Works in batch | Main froze the outgoing zoom after the cut, reused a stale preview identity after the transition was resized, and kept the adjustment picture at the sampled left pixel. Combined continued outgoing zoom and incoming motion across the cut in both CPU render paths, changed cache identities only in the affected clips, and moved the adjustment picture off that pixel. |
| [#5377](https://github.com/storytold/filmcraft/pull/5377) | `40e45dffdd045573b22b40e83a2b76ce5ccaa696` | 152 | Works in batch | Main rejected perf.releaseIdle and retained 8.2944 MB after close. The batch command released 8.64 MB and one idle software decoder, leaving zero in both counters. The sequence stayed unchanged. A new render warmed the cache to 9.6768 MB, and closing the project cleared both counters again. |

## Local merge notes

- **Batch 151.** #5376 merged cleanly. Three exact submitted tests were added to the pinned main checkout as a test-only overlay. Inputs were generated mattes and the standard synthetic editing fixtures.
- **Batch 152.** The exact PR head merged into the pinned main without conflicts.
- **Batch 152.** Both locked Linux Release CLIs opened independently generated copies of the same 640 × 360 H.264 fixture over real MCP stdio. Hardware decoding was disabled and the decoder counters confirmed software frames. The cache counters measure decoder state, not process memory.
- **Batch 153.** The media-menu merge retained the pinned baseline's private log-directory fallback, menu-command binding coverage and save location status. The PR's local opener guard and tests were kept in separate functions.
- **Batch 153.** The runtime used paired locked Linux Release UI and captions targets. The media check intercepted both OS opener calls through the test host; it used a generated PNG and a plain local text file. The pinned baseline log-reveal and save-status controls both passed in both roles.
- **Batch 154.** #2268 resolved engine/src/commands.rs by preserving current absolute path resolution and legacy still migration, then installing the submitted fresh media pool in the same command.
- **Batch 154.** The reference overlay omits private queue fields introduced by the PR. The old-project WAV comparison and project-switch and close requests are identical. A first baseline harness build caught an extra private field buried in a retry assertion; the corrected overlay and original build log are retained.
- **Batch 154.** Candidate-only assertions measured release of retained readers on completion or a failed start. The paired run did not measure offline-slate cache bounds or reader memory.
- **Batch 155.** The exact PR head merged into the pinned main without conflicts.
- **Batch 155.** Both locked Linux Release engine builds executed transcript.generate against built-in Bars and Tone. A deterministic recognizer used the normal Transcriber interface and recorded the PCM sample count. This checks audio preparation and the returned transcript. Speech-model recognition accuracy was outside the fixture.
