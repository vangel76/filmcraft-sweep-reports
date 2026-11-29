# FilmCraft sweeps 166–170

- **Works in batch** means the paired checks confirmed the intended behavior.
- **Fails in batch** means the combined build failed to compile or failed a targeted runtime check.
- **Inconclusive** means the available evidence did not establish a verdict.

## Tested builds

| Batch | Area | Baseline commit | Combined commit | PRs tested | Works | Fails | Inconclusive |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 166 | Scoped relinking and offline siblings | `99073f6e407140f9da3850a7d376de7d44d14a18` | `8c78a501b3400db75c8bb1f7234a27ab4e90689e` | 1 | 1 | 0 | 0 |
| 167 | Localized Export settings layout | `99073f6e407140f9da3850a7d376de7d44d14a18` | `51cb07fa560fc1bfe213463dab396b2628fdd33d` | 1 | 1 | 0 | 0 |
| 168 | Monitor stop return origin | `99073f6e407140f9da3850a7d376de7d44d14a18` | `d56e86271ebb19bec4b7038b9f4ec33bfafe3be9` | 1 | 1 | 0 | 0 |
| 169 | Audio-output recovery during playback | `99073f6e407140f9da3850a7d376de7d44d14a18` | `13835a9954ca56fbd75675987401bb5e45b7d54e` | 1 | 0 | 0 | 1 |
| 170 | Neural Enhance Speech on CPU | `99073f6e407140f9da3850a7d376de7d44d14a18` | `457b12318827bc8105e1814b99cdb189eace073f` | 1 | 1 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations | Images |
| --- | --- | --- | --- | --- | --- |
| [#1661](https://github.com/storytold/filmcraft/pull/1661) | `e06109ba3dddbf27a316f366945f6b56c580faff` | 168 | Works in batch | Both monitors advanced from the frame nearest the requested 2-second starting point. Main kept the advanced position and did not recognize the alternate-stop command or the new preference. The batch kept the advanced position with the preference off and returned to the exact starting frame with it on. The alternate command inverted the outcome for both monitors. |  |
| [#2509](https://github.com/storytold/filmcraft/pull/2509) | `d549c55234da0f7c9da55889b6d927305ee41d9f` | 167 | Works in batch | After selecting Russian, main left Hardware Encoding in English and cut long text at the column edge. The batch displayed the Russian Hardware Encoding label, and the bitrate encoding label used 2 complete lines, the keyframe distance label used 2 complete lines, the sample rate label used 2 complete lines. | <a href="images/batch-167/2509/main.png" title="Pinned main export settings"><img src="images/batch-167/2509/main.png" alt="Pinned main export settings" width="110"></a> <a href="images/batch-167/2509/batch.png" title="Batch localized export settings"><img src="images/batch-167/2509/batch.png" alt="Batch localized export settings" width="110"></a><br>The same Russian export panel clips two long settings labels on main. The batch translates Hardware Encoding and fits both long labels on two lines. |
| [#3825](https://github.com/storytold/filmcraft/pull/3825) | `6ca1a80ae3cb07fde35385c1c6d34da0f62f89cb` | 169 | Inconclusive | Main still indicated the stalled device clock after eight fixture steps. Combined had switched away from it but had advanced no farther than the test’s 0.5-second threshold. Neither run reached the Source reopen check. Combined passed both Program controls, preserving playback with an always-stalled device and keeping the hardware clock for a working one. |  |
| [#4639](https://github.com/storytold/filmcraft/pull/4639) | `90cd1bcde73922cd31020d92e4838ad4136f9146` | 170 | Works in batch | Main did not have the model command or effect. The batch’s installed model reached the PCM silence floor at full strength and reduced tail noise by 12.1 dB with a 12 dB limit. The no-model render changed tail RMS by 0.00 dB and the zero-mix render changed it by 0.00 dB. The independent effect test passed at both sample rates. |  |
| [#5238](https://github.com/storytold/filmcraft/pull/5238) | `725cef750a245c11664d278b5ce5ffe543013798` | 166 | Works in batch | Main relinked two clips despite a one-item scope and relinked only one clip after making both Offline. Combined respected the one-item scope and relinked both Offline siblings by default. Explicit opt-out and the preferences opt-out worked, and a scoped-out Offline clip stayed Offline. |  |

## Local merge notes

- **Batch 166.** The local merge retained current Script-mark relink confirmation and added the submitted scoped filter and offline options at the current engine and dialog paths. The help schema and project-file documentation carry both behaviors.
- **Batch 166.** The baseline ran the identical two primary behaviors. The candidate-only preferences and startup prompt cases use fields and behaviors introduced by the PR.
- **Batch 167.** The local merge kept main’s split Export mode module and moved the PR’s row composition and Hardware Encoding labels into the current export_mode/settings.rs. It preserved main’s generated Media Browser widget ID and current localization policy.
- **Batch 167.** Both pinned Linux Release desktop harnesses selected Russian with the normal language menu, opened Export, then measured the painted labels. This scope covers Export row wrapping and the localized Hardware Encoding label.
- **Batch 168.** Playback merge conflicts retained main's Export preview bounds, looping policy and mode transition. The new preference applies to editing playback; Export preview retained its existing stop location. Four catalog entries were inserted beside the pinned translations without replacing earlier rows.
- **Batch 168.** The scripted headless control advanced the normal Program and Source monitor clocks, then invoked the actual playback commands with separate data profiles.
- **Batch 169.** #3825 conflicts in app/playback.rs and playback_clock_ui.rs retained current read-only Export preview, mixer and multicam boundaries and the shared demo fixture. They carry the submitted retry scheduler and new Program clock metrics.
- **Batch 169.** The Source fixture supplied by the PR tests the initial stall before replacing the output with a recovering device. Both runs stopped during that initial phase. A longer controlled Source clock fixture would be needed to compare reopen behavior.
- **Batch 170.** The local conflict was in Cargo.lock and crates/render/src/mixer.rs. The resolution keeps main’s mixer latency cap and calls the PR’s neural insert factory inside it. Cargo retained main’s dependency pins and merged the PR’s pinned inference stack. The final builds ran with --locked.
- **Batch 170.** Main used the pinned Linux Release CLI. The batch used the same CLI profile with the PR’s neural-enhance feature. It processed the same generated white-noise WAV with the confirmed public DeepFilterNet 3 package installed and absent. The effect’s own locked Release witness independently exercised 48 kHz and 44.1 kHz.
- **Batch 170.** The fixture covers the default DeepFilterNet 3 model and attenuation and bypass behavior. It does not measure intelligibility, background-job quality, the optional low-latency model, or the draft description’s Studio path.
