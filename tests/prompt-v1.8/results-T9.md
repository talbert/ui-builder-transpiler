# Prompt v1.8 rerun T9 (theme for one experience): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. Tester run about 14:25 to 14:35 Denver. Path A: upload, Preview, Commit in my own Chrome tab. Path C: `npm install`, `npm run new-scope-id`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T9/A/result.md` and `T9/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T9/A | PASS | PASS | PASS | PASS (note) | not run | PASS (theme) | **PASS** | 12 rows commit clean, 0 preview problems, log 14 Info; button "Themed button" `rgb(0, 121, 107)`, page header `rgb(38, 50, 56)` at `/now/uibm-j9/home`; shell still Coral. |
| T9/C | PASS | PASS | PASS | PASS (note) | not run (banner read) | PASS (theme) | **PASS** | 14 rows install clean; same colours at `/x/906694/uibm-j9/home` (button "Button"); shell still Coral. |

B notes: no repair prompt on either run; tree Body > Heading 1, Button 1. Both show 1 linter error "Buttons need at least one event to work" (the request names no action, so the button has no handler). T9/A opened at the first load (about 20 s). T9/C needed three loads (first stuck on "Loading..." for more than 75 s, second showed an empty canvas, third showed the page); many testers had UI Builder open at the same time, so this is likely shared load (v1.6 also needed a second load).
S on path C: banner "Different application scope. The page is in UIBM J9 Fluent." with "Edit in original scope"; Save disabled.
N: only the "theme stays off the shell" part. Access by impersonation is left to the final N step.

## R details (computed styles over the shadow DOM)
| Run | URL | Button | Button background | `.sn-canvas-header-container --tall` (1512 x 56) | Root `--now-color--primary-1` |
|---|---|---|---|---|---|
| T9/A | `/now/uibm-j9/home` | "Themed button" (138 x 32, `-primary`) | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |
| T9/C | `/x/906694/uibm-j9/home` | "Button" (80 x 32, `-primary`) | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |

No console error on either page (read after a reload). No Unified Navigation frame on either page.

## Platform shell theme (Coral) before and after
| When (Denver) | `m2m_app_theme` for Unified Navigation `c86a62e2…` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 14:25 to 14:26 | Coral `fad87d2c…` order 0, Polaris `31bf91ae…` order 1 | `0,128,163` / `3,45,66` |
| After A commit, 14:29 | (not read) | `0,128,163` / `3,45,66` |
| After C install, 14:31 to 14:32 | same 2 rows | `0,128,163` / `3,45,66` |

## Compared with v1.0 to v1.7

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | v1.8 | Against v1.0 | Against v1.1 to v1.7 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T9/A | FAIL (R): header stayed white, wrong CSS variable | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | better | same |
| T9/C | FAIL (R): same cause | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | better | same |

No regression. The answers have the same shape as v1.3 to v1.7 (Portal App Shell, empty `parent_app`, two theme keys, primary button, 12 rows / 14 on C). One gain over v1.7: `readback_urls.txt` (the path A default) now holds the real host `dev435256.service-now.com` in all 11 URLs, not `<instance>` (v1.8 question A10). A small difference: the v1.8 C answer labels the button "Button" (v1.7 C: "Themed button"); this is a free choice, because the request gives no label.

## Hand fixes
None.

## Saved command files and the alias
`T9/A/readback_commands.txt` (11 commands) and `T9/C/readback-commands.sh` (11 commands) hold `-a pdi`. `T9/A/readback_urls.txt` holds the real host. No placeholder and no invented alias. The C answer's build command has no `-a`; I added `-a pdi` as the rules say.

## Prompt problems found
None that made a letter fail. From the gen-notes, checked against the run:
1. `prompt/tools/README.md` line 39 (and line 218) still says `npm run deploy` runs `now-sdk install` with no `-a`; the v1.8 template has no `deploy` script (`fluent_template/README.md` line 21, tools README line 200). Contradiction confirmed (tools README, Section 6.1).
2. `verify_readback.py` still prints "use --urls <instance URL>" in the header of a saved command file; the v1.8 form is `--urls --instance <host>` (Section 14.1; tool text).
3. Still a guess, not a rule: the label and `variant` of a button with no action; `primary` is needed for the theme colour to show (15.1.3 P6, H.3, 4.9).
4. No full G1 record list on path A (Read Index "Themes" points to A.9 and A.10, but G1 rows are only in 4.9 prose). The 4.9 lines worked as written.

## New platform facts
None proved. (Confirmed again: `m2m_app_config_theme` and `sys_security_acl_role` rows count in `sys_metadata` for the app scope; 14 rows = 14 build files.)

## Records left on the instance
T9/A: 12 Global rows, retrieved set `6f35a45db44596338640c2e8d358d3b8`, local set `ddde5ffa83789b10d6401665eeaad310`. T9/C: app "UIBM J9 Fluent" `9e82084e10c8a91d615f488851e94fc4` (14 rows), rollback context `0a8f9fb283b89b10d6401665eeaad31a`. No incident changed. The session's current application and update set were not changed. Chrome: other testers rebuilt the shared tab group twice during my run; my tabs 1788569096 (last on `/now/nav/ui/home`) and 1788569104 (last on the T9/C editor URL, not saved) dropped out of the group, so I could not close them with the tool. My last two tabs (1788569128, 1788569129) were closed. `node_modules` under my runs deleted.
