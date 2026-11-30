# T9 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run; N: theme part only).

Tester run 2026-11-30, about 10:10 to 10:16 Denver. dev435256, UI Builder 30.1.12, admin. In `project/`: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi` (10:14:16 to 10:14:24 Denver).

| Letter | Status | Note |
|---|---|---|
| I | PASS | Build "completed successfully", `grep ERROR build.log` empty, no `author_elective_update` folder (install deletes nothing), 14 files in `dist/app/update`. `xml_to_records.py` + `check_page.py` on the built files: RESULT clean. Install "Installation completed", app `0a35ed6b5ffacc368e36902616e5a37a`, rollback context `71e4e6f683bc5b10d6401665eeaad3aa`. `syslog` "Duplicate entry" in the last 15 min: none. `sys_metadata` in the scope: 14 rows (2 `sys_module` + the 12). |
| Q | PASS | `verify_commands.txt` (alias `pdi`), then `verify_readback.py ../records.json ../readback --alias pdi`: 0 errors, 0 warnings, 1 note V02 (ACL role row under sys_id `537081039ab343e2861dfb235f00e705`, role `itil` by name; the answer says this note is expected), RESULT clean. ACL `de3a714def5142a693eb4e9a357f6659` `x.906694.uibm-y9.*`: active, read, allow, admin_overrides true, type ux_route. Registry: path `uibm-y9`, Portal App Shell, `parent_app` empty. `itil` stays one Global role. |
| R | PASS | `/x/906694/uibm-y9/home`, title "UIBM Y9 Themed Home \| UIBM Y9 Themed \| ServiceNow". Heading "Themed page"; button background `rgb(0, 121, 107)` (80 x 32); `.sn-canvas-header-container` (1512 x 56) `rgb(38, 50, 56)`; root `--now-color--primary-1` = `0, 121, 107`. No console error. |
| B | PASS | Answer's editor URL opened: no repair prompt, tree Heading 1 + Button 1, no extra group node, teal button on the canvas. Banner (path C): "Different application scope. The page is in UIBM Y9 Fluent." with the button "Edit in original scope". Save disabled. Linter "Buttons need at least one event to work" (expected, no handler). Save not pressed. |
| S | not run | No natural change. |
| N | PASS (theme part) | Shell unchanged after the install (below). Access by impersonation is left to the final N step. |

## Platform shell theme (Coral) before and after
| When (Denver) | `m2m_app_theme` for `c86a62e2c7022010099a308dc7c26022` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 10:10 | Coral `fad87d2c…` order 0, Polaris `31bf91ae…` order 1 | `0,128,163` / `3,45,66` |
| After the install, 10:15 to 10:16 | same 2 rows | `0,128,163` / `3,45,66` |

## Pre-flight (all as expected)
UI Builder 30.1.12; company code 906694; `sys_app` and `sys_scope` for `x_906694_uibm_y9` / "UIBM Y9 Fluent": empty; no registry with path `uibm-y9`; `itil` Global `282bf1fa…`; Portal App Shell and Default theme present. Easy.

## Other observations
- `syslog` has one error row at 10:14:21 Denver from `com.glide.ui.ServletErrorListener`: "Could not find sys_plugins record for x_906694_uibm_y9: no thrown error". It comes from the install of a new scope; nothing failed. Not counted.
- The answer's step `npx now-sdk auth --add https://<instance>... --alias pdi` is a placeholder for the user; skipped because the alias exists. Saved command files hold the real alias `pdi` (no `<alias>` literal).

## The answer's untested guesses and how they came out
- G1 on the Portal App Shell with empty `parent_app` in an `x_` scope: works; the theme does not reach the shell.
- `--now-unified-nav_header--background-color` not used: right, the page header takes the canvas header variable.
- `variant` `primary` shows the theme primary colour: yes.

## Hand fixes
None.

## Prompt problems found
None.

## Records left on the instance
App "UIBM Y9 Fluent" `0a35ed6b5ffacc368e36902616e5a37a` with 14 rows, rollback context `71e4e6f683bc5b10d6401665eeaad3aa`. No incident changed. Session's current application and update set not changed. Added `readback/`, `project/build.log`, `project/install.log`, `project/dist/built-records.json` (rewritten).
