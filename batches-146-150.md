# FilmCraft sweeps 146–150

- **Works in batch** means the paired checks confirmed the intended behavior.
- **Fails in batch** means the combined build failed to compile or failed a targeted runtime check.
- **Inconclusive** means the available evidence did not establish a verdict.

## Tested builds

| Batch | Area | Baseline commit | Combined commit | PRs tested | Works | Fails | Inconclusive |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 146 | Copy and paste a standalone transition | `99073f6e407140f9da3850a7d376de7d44d14a18` | `bd068ee02a2835243bbc7f43d5ed3e49f70414fc` | 1 | 1 | 0 | 0 |
| 147 | Graphic font substitution status | `99073f6e407140f9da3850a7d376de7d44d14a18` | `ac9e970e9354ea46dd7834cfbef6fb729f584605` | 1 | 1 | 0 | 0 |
| 148 | Explicit MCP roots for opening and saving projects | `99073f6e407140f9da3850a7d376de7d44d14a18` | `ea89fb26d65db153962bd4c525c7613c4fc181fb` | 1 | 1 | 0 | 0 |
| 149 | Halation and VHS effects on the CPU | `99073f6e407140f9da3850a7d376de7d44d14a18` | `82457790daec94612f291a856ff4d2f5efff013b` | 2 | 2 | 0 | 0 |
| 150 | Compact MCP command list | `99073f6e407140f9da3850a7d376de7d44d14a18` | `89b1fdb346f7b0b7eb0ddba04ff6c51cf9a81511` | 1 | 1 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#1588](https://github.com/storytold/filmcraft/pull/1588) | `9ecd1dbe6c5070b8ecdf134cf3ebf3795fe98a07` | 150 | Works in batch | Main returned MCP -32602 for the compact argument. The combined CLI returned all 748 commands as id/label pairs. The JSON text shrank from 205,771 to 56,555 bytes. Explicit false kept the default reply, enabled/filter combinations matched the projected full results, the Razor filter returned timeline.razor, and a no-match filter returned an empty array. |
| [#2397](https://github.com/storytold/filmcraft/pull/2397) | `bd071f747e73fe911bba27727d8f310c37751b8a` | 146 | Works in batch | Both selected the seven-frame reversed Dip to Color transition. Main disabled Copy for the transition selection and reported an empty clipboard on Paste. Combined pasted a single matching transition at the chosen clip edge, including duration, color, hold and reverse settings. One Undo restored the exact timeline state. Ordinary clip Copy and Paste grew the track from six to seven clips on both. |
| [#2592](https://github.com/storytold/filmcraft/pull/2592) | `af8104dc3a9100050a3ffac5214cb8d02576344e` | 149 | Works in batch | Main had no Halation effect in the CPU effect registry. Combined rendered the generated highlights with red gain greater than three times blue around the edges, preserved distant dark pixels, changed spatial spread at half resolution and reduced the glow on white and colored cores with Core Suppression. |
| [#2613](https://github.com/storytold/filmcraft/pull/2613) | `6ea935d0b71dd03651cc15a073c1c20b9a4fda5a` | 149 | Works in batch | Main had no VHS Look effect in the CPU effect registry. Combined rendered a chroma edge more than four times wider than luma and measured ±6 px chroma shifts within one pixel. Low-frequency detail and high-frequency roll-off passed at 256 and 512 px, and the noise-grain bandwidth control passed. |
| [#3700](https://github.com/storytold/filmcraft/pull/3700) | `c9d99124da1cdd98ffd30fab992847331b0a26d3` | 147 | Works in batch | The same ordinary graphics.fonts.used command reported both requests for the installed Bold-only family as present on main. The batch marked the Light request present and substituted, the Bold request present with its exact style, and the absent family missing. |
| [#4289](https://github.com/storytold/filmcraft/pull/4289) | `421ed545c6f5c8468427b5c76177e591c35f7802` | 148 | Works in batch | Main rejected the explicit MCP root options. Combined opened the synthetic project under its configured read root and saved a second project under its configured write root. The saved project contained the expected sequence. With only a read root, the same open succeeded and Save returned the write-root error without creating a file. Both CLIs rejected the desktop Launcher flag with exit 2. |

## Local merge notes

- **Batch 146.** The commands.rs, lib.rs and captions.rs conflicts preserve copied clips and their attached transitions, and add the submitted transition clipboard. Copying captions clears the transition clipboard consistently with the current clipboard type handling.
- **Batch 146.** The local transitions_ui.rs resolution preserves both sets of editor tests. The shipped CLI uses the same selection and Edit handlers for these paired checks.
- **Batch 147.** The local merge preserves main’s current graphics dropdown/search paths and adds the PR’s family and style warning labels to them. The graphics engine test retains both sides’ independent appended test functions.
- **Batch 147.** The focused locked Release engine integration test registers one bundled Bold face under a synthetic family, creates graphics with the requested styles and reads graphics.fonts.used using the normal Session command API.
- **Batch 148.** The local merge resolved apps/filmcraft-cli/src/main.rs by retaining the current desktop Launcher flag rejection and the submitted OsString argument handling and root configuration.
- **Batch 148.** Tests used fresh local directories and a synthetic 128×96 sequence. The same-launcher control used both exact Release CLI builds. The scope covers ordinary project open/save and root option validation.
- **Batch 149.** #2592's conflict in project/src/vtransition.rs kept the stable Color Grading folder key and added the FilmCraft Effects folder. Both sets of effect registry tests were preserved in project/src/effect/vfx.rs.
- **Batch 149.** #2613 preserved existing renderer tests while appending the submitted VHS cases. Additive translations and roadmap/gap entries were kept.
- **Batch 150.** The conflict was confined to the inline test module removed after the PR branched. The local merge keeps main’s external server/tests.rs layout and adds the draft’s compact-list fixture there. Production changes merge without edits.
- **Batch 150.** Both exact locked Release CLIs received the same real MCP stdio JSON-RPC exchange in independent demo sessions. The original default, explicit false, compact projection, both filters and empty results were compared.
