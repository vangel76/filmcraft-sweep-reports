# FilmCraft sweeps 126–130

- **Works in batch** means the paired checks confirmed the intended behavior.
- **Fails in batch** means the combined build failed to compile or failed a targeted runtime check.
- **Inconclusive** means the available evidence did not establish a verdict.

## Tested builds

| Batch | Area | Baseline commit | Combined commit | PRs tested | Works | Fails | Inconclusive |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 126 | Timeline tool cursors | `99073f6e407140f9da3850a7d376de7d44d14a18` | `3e83e73fe0ee089a2ee485c877d51f602d119688` | 1 | 1 | 0 | 0 |
| 127 | Headless jobs and media paths | `99073f6e407140f9da3850a7d376de7d44d14a18` | `b98e2a023864243396f5369255c0c744e61a9c0e` | 3 | 2 | 1 | 0 |
| 128 | Export bounds and filenames | `99073f6e407140f9da3850a7d376de7d44d14a18` | `df01880ad681598a09adcdfb6b4cb319eb714f92` | 2 | 2 | 0 | 0 |
| 129 | Kokoro voice-pack reader parity | `99073f6e407140f9da3850a7d376de7d44d14a18` | `86100c62ed7573c76d744ce5c5f1bcbe3a7ab92a` | 1 | 1 | 0 | 0 |
| 130 | Allocator startup and transcript files | `99073f6e407140f9da3850a7d376de7d44d14a18` | `512cb3b7bfaac8c59644019afd391bfb5c7bc9df` | 2 | 2 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations | Images |
| --- | --- | --- | --- | --- | --- |
| [#1173](https://github.com/storytold/filmcraft/pull/1173) | `db2788bfdad9081dcbb84dae52c71711d2141fb8` | 128 | Works in batch | Main wrote a six-frame H.264 MP4 with a colon in the basename. The batch rejected that basename and wrote no file. Both wrote six valid frames with a Unicode basename. |  |
| [#1557](https://github.com/storytold/filmcraft/pull/1557) | `e49b8fd9c9da731519a1b5db5fc81d33209229db` | 128 | Works in batch | Both resolved 12 frames before the caption tail. Main resolved and exported 30 frames after the tail, while the batch still exported 12. Both wrote six frames on a caption-only sequence. |  |
| [#4148](https://github.com/storytold/filmcraft/pull/4148) | `137d466b2c07bb4fd2fc65d1d188174ecccf3cda` | 127 | Fails in batch | The submitted scene-detection test failed the locked Release engine build with E0063. Its ClipScenes fixture lacks unanalysed, which main already requires. After adding unanalysed=false in a test-only overlay, the headless proxy attached and the scene result split the clip in two with one source marker. The pending job was cancelled after reopening, and proxy queue ordering passed. Main left completed jobs pending. |  |
| [#4787](https://github.com/storytold/filmcraft/pull/4787) | `9ece8fd8e5b21a68e904ed20c317591eafa16cf1` | 127 | Works in batch | Main rejected media.trustedShares as unknown. The batch stored and read back the preference, installed the declared share into MediaPool, and retained the same local-path and untrusted-share policy on Linux. A nested folder entry was refused as a share root. |  |
| [#4996](https://github.com/storytold/filmcraft/pull/4996) | `e03d75847aa032753a5e1369613b9d2251182ddb` | 126 | Works in batch | At the same point in the body of a demo Timeline clip, main requested the crosshair for Razor. The combined build painted the Razor glyph and hid the system cursor. The Selection arrow and Hand grab controls stayed the same on both builds. | <a href="images/batch-126/4996/razor-main.png" title="Pinned main Razor cursor"><img src="images/batch-126/4996/razor-main.png" alt="Pinned main Razor cursor" width="110"></a> <a href="images/batch-126/4996/razor-batch.png" title="Batch Razor cursor"><img src="images/batch-126/4996/razor-batch.png" alt="Batch Razor cursor" width="110"></a><br>On the same timeline hover, main uses a crosshair for Razor and the batch paints a Razor glyph. Selection and Hand retain their expected cursors. |
| [#5039](https://github.com/storytold/filmcraft/pull/5039) | `c9902d9b154195e252b84bf098be40265ce67357` | 130 | Works in batch | After normal CLI MCP startup on glibc 2.44, the default MALLOC_ARENA_MAX was absent on main and 2 in the batch. Both retained the explicit cap of 8 and accepted a GLIBC_TUNABLES arena maximum of 6 without adding a competing cap. |  |
| [#5212](https://github.com/storytold/filmcraft/pull/5212) | `6546012936a7d21776cfde1fe45df75fcbf510c0` | 129 | Works in batch | Both locked Release Kokoro readers loaded independently generated stored ZIP packs with and without byte-order metadata. Every one of 130,560 float samples matched exactly in both roles. At five input phonemes both chose row four as a 1 × 256 CPU tensor, starting with 7.0. |  |
| [#5255](https://github.com/storytold/filmcraft/pull/5255) | `01891bd7113ec7a8b4d2761367dc2337c9a1661b` | 127 | Works in batch | Relinking a.mov alone on main left b.mov missing. The batch found the nested sibling under the new parent and under an explicit separate Search-in tree. The existing Script mark confirmation and identity checks still passed. |  |
| [#5372](https://github.com/storytold/filmcraft/pull/5372) | `e56e492a3ca70baeb486f5dc3a782eafa31cee24` | 130 | Works in batch | Main rejected transcript.export for all three formats. The batch exported UTF-8 TXT, DOCX and HWPX from the same generated English and Korean transcript. Independent ZIP CRC and XML readers confirmed both speaker paragraphs, their timestamps and the literal ampersand and angle brackets. |  |

## Local merge notes

- **Batch 126.** The local merge keeps both attribution rows and main’s notice-window handling in app.rs. The PR’s pending-cursor painter runs afterward at the end of the frame.
- **Batch 126.** A real FilmcraftApp headless integration case moves the pointer over the same Timeline clip and reads the final platform cursor output. The PNGs capture the same timeline state. The painted Razor pixels appear near (1029, 744) in the combined image.
- **Batch 127.** The local merges preserved main’s proxy source-duration tracking and queue order, and passed the folder-tree lookup through the existing Script mark review before relinking media.
- **Batch 127.** The exact #4148 head already contains the incomplete ClipScenes initializer. The standalone local merge and final batch have identical scene-detection sources, and the initial batch overlay touched only the separate #4787 preference test. Its E0063 therefore applies to the submitted test, not the probe. A follow-up test-only overlay supplied unanalysed=false to the completed synthetic fixture in both roles and recorded the behavior separately.
- **Batch 127.** Trusted Network Folders was exercised through Linux preferences and path-policy controls. Mounting and reading a Windows network share was outside this run. #5255 is a draft.
- **Batch 128.** #1557’s conflict resolution carried its narrow range logic into current export/src/run.rs and project/src/sequence.rs and preserved the crate layout and hardware-reporting fields.
- **Batch 128.** #1173’s preview conflict kept main’s transport imports and added the filename validator. The UI test file retains both sets of tests.
- **Batch 128.** This Linux Release CLI run checked export to files and verified streams and frame counts with FFprobe. The same original baseline executable was checked by SHA-256.
- **Batch 129.** The local manifest merge retains main’s craft-psd revision and the PR’s declared craft-zip entry. Cargo.lock retains both main’s cookie-factory record and the PR’s constant_time_eq record. The combined manifest resolves with Cargo --locked.
- **Batch 129.** The same Python-generated ordinary voice pack files and exact Rust test-only overlay are used on both roles. This measures valid-input decoding and style-vector parity.
- **Batch 130.** Both locked Release CLI probes used isolated local project and application data. The allocator probe inspected the newly launched CLI process environment after its MCP handshake.
- **Batch 130.** The local desktop main.rs conflict preserved Nightly launcher parsing and put the allocator call before it. The existing native launcher control passed on both locked Release app executables.
- **Batch 130.** The allocator check verifies the requested runtime configuration and that explicit overrides survive. It does not benchmark peak memory.
