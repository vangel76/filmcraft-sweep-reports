# FilmCraft sweeps 111–115

- **Works in batch** means the paired checks confirmed the intended behavior.
- **Fails in batch** means the combined build failed to compile or failed a targeted runtime check.
- **Inconclusive** means the available evidence did not establish a verdict.

## Tested builds

| Batch | Area | Baseline commit | Combined commit | PRs tested | Works | Fails | Inconclusive |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 111 | Relink, undo and font fallback | `99073f6e407140f9da3850a7d376de7d44d14a18` | `fa1da8d493e406141238fdb3098911aabaff00b8` | 3 | 3 | 0 | 0 |
| 112 | Audio placement, multicamera, HSL mask, and export settings | `99073f6e407140f9da3850a7d376de7d44d14a18` | `bde1cbb2f57ef97e5c5aeb57cde9051211dd1ddc` | 4 | 4 | 0 | 0 |
| 113 | Linux file-manager reveal for bare project names | `99073f6e407140f9da3850a7d376de7d44d14a18` | `4646d6ba8795458c6a6975f3bd9c7ada8dd86452` | 1 | 1 | 0 | 0 |
| 114 | Cargo dependency update | `99073f6e407140f9da3850a7d376de7d44d14a18` | `2c5d55310c2cc27a82d3b42ee812a3041e6c1656` | 1 | 0 | 1 | 0 |
| 115 | Caption creation and word timing | `99073f6e407140f9da3850a7d376de7d44d14a18` | `2695bcf225e151c7111bd2e9302e53c78527ffa7` | 2 | 1 | 1 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#1155](https://github.com/storytold/filmcraft/pull/1155) | `f956a529610f8c8e7c191425d260bc4699e4fa4f` | 112 | Works in batch | Both builds exported six software VBR H.264 frames. Main did not recognize CQP. The candidate reported the hardware requirement and wrote no CQP output. Its HEVC settings test with a stub capability retained QP, multipass, spatial AQ and lookahead. |
| [#2057](https://github.com/storytold/filmcraft/pull/2057) | `a38f17d5ce3a4d62477b0774589308afc698f6b2` | 111 | Works in batch | With system Korean and Chinese fonts installed, the Language menu selected Korean and then Chinese. Main continued to rank system-chinese above system-korean after the Korean selection. The batch moved Korean above Chinese on the first selection and restored Chinese precedence on the second. |
| [#2364](https://github.com/storytold/filmcraft/pull/2364) | `a62ef9b636c581f5b8e32761d85a6f8d4e44fc16` | 112 | Works in batch | Main accepted camera grouping with audio sync and left the ungrouped subclip camera without audio. Candidate required timecode grouping, placed two takes six seconds apart on one camera, separated an overlapping take, and preserved the subclip audio. |
| [#2688](https://github.com/storytold/filmcraft/pull/2688) | `58522f7751d3d3eccde8f52f85112c008d11c4f3` | 112 | Works in batch | Main did not recognize lumetri.hslKey. Candidate Set picked a solid orange source patch, Remove cleared its rendered mask and Add brought it back. The CPU Invert Mask check reversed red and gray eligibility. |
| [#2823](https://github.com/storytold/filmcraft/pull/2823) | `0f48d5a324127d5ca365e8f4857b9a8dac1b3c06` | 112 | Works in batch | Main accepted APAC-only media onto the timeline and placed streams 0 and 1 in a mixed APAC/PCM MOV. The candidate refused APAC-only with a codec reason, placed only audible PCM stream 1 on A1 from the mixed MOV, and reported stream 0 skipped. |
| [#3008](https://github.com/storytold/filmcraft/pull/3008) | `15c7eb2b25cffb34d08a9219eab37fdc7e379a4d` | 115 | Works in batch | Both Release CLIs loaded the same generated seven-word timed transcript. Main returned one caption with wordsPerCaption:1. The combined CLI returned seven captions with the expected words and non-overlapping positive spans. The verdict covers the CPU caption command, with recognition outside scope. |
| [#3018](https://github.com/storytold/filmcraft/pull/3018) | `0d3b57f526c937da041d39fd12fa45be476e5cd1` | 115 | Fails in batch | Main’s live Create Captions menu immediately created one track. The combined UI Release build failed with E0433 at crates/ui-egui/src/panels/caption_dialog.rs:107 because craft_ui::ComboBox is unavailable, so runtime dialog checks could not run. |
| [#4319](https://github.com/storytold/filmcraft/pull/4319) | `c929ce78b608ca94c8b124e2e72b693345165e68` | 111 | Works in batch | Opened a moved two-file project and began Find Media for the first offline row. On main, selecting row two kept the first result (Harbour.mov) until another search. The batch found Night.mov for row two in the same background walk and cancelled a new walk when the dialog closed. |
| [#4739](https://github.com/storytold/filmcraft/pull/4739) | `e5f37209bcce2a82b1be8549517d0124eb4eb044` | 111 | Works in batch | The real Effect Controls pointer handler processed 40 Motion Scale drag events. Main recorded 37 undo steps with Program floating. The batch recorded one undo step with Program floating and with Properties floating, and one Undo restored Scale from the scrubbed value to 100 in both cases. |
| [#5143](https://github.com/storytold/filmcraft/pull/5143) | `ff09d303f2c198842ca145fe81adfa904ceb7c79` | 113 | Works in batch | The same locked Release desktop test intercepted Linux file-manager launches. Main passed an empty argument to xdg-open when revealing Example.fcproj, while the combined build passed the working directory (.). Both preserved the expected arguments for nested projects, the filesystem root and ordinary file opening. |
| [#5357](https://github.com/storytold/filmcraft/pull/5357) | `7e98b71bd34db7a26b3bf85e749d3dca940656f6` | 114 | Fails in batch | The isolated PR failed to build the locked Release CLI. Both fonts.rs:281 and layout.rs:352 in filmcraft-text pass a skrifa FontRef from read-fonts 0.44.0 into harfrust APIs that expect read-fonts 0.43.3, producing E0308. Pinned main's CLI completed the planned MCP sequence roundtrip and decoded 28,800 non-silent samples from a generated MP3. The candidate could not reach either runtime probe. |

## Local merge notes

- **Batch 111.** The three local merges combined contributor metadata and additive regression-test changes with the existing harness. No production-code conflict was resolved. Test-only overlays on pinned main exercised the same user-visible behavior through its available interfaces.
- **Batch 111.** The locked Linux Release build ran the selected UI integration and library tests with isolated app data. The floating-window harness simulates the native window state, and the language check observes font fallback order through the active egui context.
- **Batch 112.** The #2823, #2688 and #2364 catalog conflicts were additive unique translation keys. The local merge retained every key.
- **Batch 112.** For #2364 the local merge kept the main audio test and the candidate timecode and subclip tests, plus the superset of test imports. No production conflict resolution was needed.
- **Batch 112.** The baseline and combined tree ran independent Release command and renderer tests. Both used generated media and separate fixture directories.
- **Batch 113.** The only local merge conflict was in the desktop app’s test module. Both main’s independent Nightly launch-profile test and #5143’s reveal-parent test were retained. The production changes merged without local edits.
- **Batch 113.** The existing Nightly launcher control passed on both compiled executables. The PR’s reveal-parent unit test passed in the combined executable.
- **Batch 113.** Both locked Release desktop test targets have the same test-only overlay. It calls the production open_path callback and intercepts xdg-open using an isolated shell fixture on PATH. The fixture records its only argument and opens no desktop files. An optimized probe built from the exact open_path function provides a second measurement.
- **Batch 114.** The dependency update was tested in a standalone local merge to keep its lockfile changes isolated. The exact PR lockfile was preserved.
- **Batch 114.** A locked dependency fetch succeeded before the build. The failure is a compiler type mismatch after resolution, and cannot be attributed to an unavailable package.
- **Batch 115.** #3018 includes the exact #3008 head. The local merge preserved the distinct keys from both sides in six translation catalogs.
- **Batch 115.** Baseline and combined locked Release UI build commands matched. The combined UI build failed at the submitted caption dialog. Its unchanged engine still built into the Release CLI for the independent #3008 caption command case.
- **Batch 115.** The main CLI checksum and baseline source commit match batch 103. The word test used an existing synthetic timed transcript, without downloading or exercising Parakeet recognition.
