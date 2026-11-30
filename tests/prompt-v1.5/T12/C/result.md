# T12 path C, Fluent ("UIBM Y12 Fluent"): result

**Status: PASS** (I, Q, R, B pass; S not run on path C; N later by the final step). No hand fix.

Tester run 2026-11-30, about 10:12 to 10:22 Denver. dev435256, UI Builder 30.1.12, SDK 4.14.3. The session's current application and update set were not changed.

## Alias
The answer wrote the alias `pdi-y12` in every command and in `verify_commands.txt` (10 lines), and says to replace it with your own alias. `pdi-y12` is not a configured alias here, so as a user I used `-a pdi`. Not a literal `<alias>`, but a made-up alias name: a user must change it before any command runs. Noted, not a FAIL.

## Pre-flight (as the answer says)
| # | Check | Result |
|---|---|---|
| 1 | UI Builder version | 30.1.12 |
| 2 | company code | 906694 |
| 3 | scope `x_906694_uibm_y12` and name "UIBM Y12 Fluent" free (required) | `sys_app` and `sys_scope` queries both empty: free |
| 4 | path `uibm-y12` free | yes |
| 5 | role `itil` exists | yes, `282bf1fac6112285017366cb5f867469` |

## Letters
| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, `npx now-sdk build`: "Build completed successfully", no ERROR, no `author_elective_update` folder; `xml_to_records.py` + `check_page.py` on the build: 13 records, clean. `npx now-sdk install -a pdi` (10:13): "Installation completed", app `4b335a2cddd63350b9a4e0f1f68869dd`, rollback context `03942e3683bc5b10d6401665eeaad350`. syslog "Duplicate entry" in the last 15 min: none |
| Q | PASS | `sys_metadata` in the app: 13 rows (11 + 2 `sys_module`), as predicted. `verify_readback.py`: 0 errors, 0 warnings, 1 note V02 (the `Acl()` role row is under `1cfd31f6ca2f46b983e3d09d9c714a35`, bound to `itil`), RESULT clean. ACL `47a2794e412e43a0baf4ef3f32dae1a0` `x.906694.uibm-y12.*`: active, read, admin_overrides, allow. Right application: app config, page and ACL have `sys_scope` = `sys_package` = `4b335a2cddd63350b9a4e0f1f68869dd` |
| R | PASS | `/x/906694/uibm-y12/home`: heading "Scope test Y12", button "Say Hello" (default secondary, outlined). Click: info banner "Hello"; second click: one banner. No console error |
| B | PASS | Opens with no repair prompt; tree Heading 1, Button 1, no extra group node. Editor banner: "Different application scope. The page is in UIBM Y12 Fluent." with "Edit in original scope"; Save disabled. Not saved |
| S | not run | Path C (answer says skip) |
| N | later | For the final N step |

Page URL for N: `https://dev435256.service-now.com/x/906694/uibm-y12/home`

## Answer's untested guesses and how they came out
- 13 rows with 2 `sys_module`: correct.
- `Acl()` role row under its own sys_id: the answer text says `1cfd31f6ca2f46b983e3d09d9c714a35`, and that is the row on the instance. Small slip: `ids.txt` lists `acl_role 93064c88c62745f8be29fb7cf36afd62` (the records.json id that `Acl()` does not use). No effect on the apply.
- Button variant left out gives `secondary`: confirmed (outlined button).
- One banner on a second click: confirmed.

## Hand fixes
None.

## Prompt problems found
- Alias: the answer invented `pdi-y12` instead of a neutral marker or a question. The prompt should say what alias text to write when the facts name none (Section 14, tools `verify_readback.py --alias`). Same kind of note as earlier runs.

## Records left
App `4b335a2cddd63350b9a4e0f1f68869dd` (`x_906694_uibm_y12`, 13 `sys_metadata` rows). No incident changed. Added `readback/`, `project/install.log`; `project/build.log` rewritten by the build.
