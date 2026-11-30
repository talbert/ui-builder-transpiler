# Prompt v1.9 rerun T9 (theme for one experience): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. Tester run about 15:36 to 15:43 Denver. Path A: upload, Preview, Commit in my own Chrome tab. Path C: `npm install`, step 0, `npm run new-scope-id`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T9/A/result.md` and `T9/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T9/A | PASS | PASS | PASS | PASS (note) | not run | PASS (theme) | **PASS** | 12 rows commit clean, 0 preview problems, log 14 Info; button "Themed button" `rgb(0, 121, 107)`, page header `rgb(38, 50, 56)` at `/now/uibm-h9/home`; shell still Coral. |
| T9/C | PASS | PASS | PASS | PASS (note) | not run (banner read) | PASS (theme) | **PASS** | 14 rows install clean; same colours at `/x/906694/uibm-h9/home` (button "Primary button"); shell still Coral. |

B notes: no repair prompt on either run; both opened at the first load (about 20 s); tree Body > Heading 1, Button 1. Both show 1 linter error "Buttons need at least one event to work" (the request names no action, so the button has no handler).
S on path C: banner "Different application scope. The page is in UIBM H9 Fluent." with "Edit in original scope"; Save disabled.
N: only the "theme stays off the shell" part. Access by impersonation is left to the final N step.

## R details (computed styles over the shadow DOM)
| Run | URL | Button | Button background | `.sn-canvas-header-container --tall` (1512 x 56) | Root `--now-color--primary-1` |
|---|---|---|---|---|---|
| T9/A | `/now/uibm-h9/home` | "Themed button" (138 x 32, `-primary`) | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |
| T9/C | `/x/906694/uibm-h9/home` | "Primary button" (136 x 32, `-primary`) | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |

No console error on either page. No Unified Navigation frame on either page.

## Platform shell theme (Coral) before and after
| When (Denver) | `m2m_app_theme` for Unified Navigation `c86a62e2…` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 15:36 to 15:37 | Coral `fad87d2c…` order 0, Polaris `31bf91ae…` order 1 | `0,128,163` / `3,45,66` |
| After A commit, 15:39 | (not read) | `0,128,163` / `3,45,66` |
| After C install, 15:41 to 15:42 | same 2 rows | `0,128,163` / `3,45,66` |

## Compared with v1.0 to v1.8

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | v1.8 | v1.9 | Against v1.0 | Against v1.1 to v1.8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T9/A | FAIL (R): header stayed white, wrong CSS variable | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | better | same |
| T9/C | FAIL (R): same cause | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | better | same |

No regression. The answers have the same shape as v1.3 to v1.8 (Portal App Shell, empty `parent_app`, two theme keys, primary button, 12 rows / 14 on C). Small differences from v1.8: the A answer names its command file `readback_global.txt` (v1.8: `readback_commands.txt`); the C answer labels the button "Primary button" (v1.8: "Button"); a free choice, the request gives no label. The C answer did not save the read-back commands (the generator's tool call was refused in its sandbox); it gives the tool line instead, and that line worked.

## Hand fixes
None.

## Saved command files and the alias
`T9/A/readback_global.txt` (11 commands) holds `-a pdi` in all of them. `T9/A/readback_urls.txt` holds the real host. `T9/C/project/readback-commands.sh` (11 commands, made by the tool from the answer's line) holds `-a pdi`. No placeholder and no invented alias. The C answer's build line has no `-a` ("offline"); I ran it as written once and then with `-a pdi`, as the rules say; the same 14 files.

## Prompt problems found
None that made a letter fail. From the gen-notes (read after the results were recorded), checked against the run:
1. Section 14.4 (path C checks) does not name the G1 theme check; the C answer added it by hand, and it worked. Section 14.3 row "Theme (G1)" gives no way to read the computed variable and no header check on `.sn-canvas-header-container`. (Same as v1.8 note 5.)
2. Still a guess, not a rule: the label and `variant` of a button with no action; `primary` is needed for the theme colour to show (15.1.3 P6, H.3). Both answers chose `primary`.
3. Path A G1 rows are only in Section 4.9 prose, not in Appendix A (READ INDEX "Themes" points to A.9 / A.10). The 4.9 lines worked as written. (Same as v1.8 note 4.)
4. Question T2 (Section 15.1.5) has no meaning for G1; the table does not say "G2/G3 only". Both answers marked it "does not apply".
5. Path A pre-flight reads are hand-written URLs (Section 15.3); no tool prints them, and the prompt says nothing on URL encoding. The answer used `%20`; I ran the `now-sdk` form.
6. The A answer's access check (check 8) on a Portal App Shell page served alone is not backed by a test in the prompt (gen-note 8). Left to the final N step.

## New platform facts
None proved. (Confirmed again: a G1 theme on a Portal App Shell experience with empty `parent_app` colours the button and the page header and leaves the Coral shell as it was; `m2m_app_config_theme` and `sys_security_acl_role` rows count in `sys_metadata` for the app scope, 14 rows = 14 build files.)

## Records left on the instance
T9/A: 12 Global rows, retrieved set `af9b3411aaaa4434d681aee5ac1f791d`, local set `d40f27f6837c9b10d6401665eeaad3e9`. T9/C: app "UIBM H9 Fluent" `9dba7e8e7476dfcf7b3669aa84f2f648` (14 rows), rollback context `a5afa73e837c9b10d6401665eeaad316`. No incident changed. The session's current application and update set were not changed. Chrome: my one tab (1788569178) was closed. `node_modules` under my runs deleted.
