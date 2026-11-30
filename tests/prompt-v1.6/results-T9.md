# Prompt v1.6 rerun T9 (theme for one experience): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. Tester run about 11:41 to 11:50 Denver. Path A: upload, Preview, Commit. Path C: `npm install`, `to_fluent.py`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T9/A/result.md` and `T9/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T9/A | PASS | PASS | PASS | PASS (note) | not run | PASS (theme) | **PASS** | 12 rows commit clean, 0 preview problems; button `rgb(0, 121, 107)`, page header `rgb(38, 50, 56)` at `/now/uibm-m9/home`; shell still Coral. |
| T9/C | PASS | PASS | PASS | PASS (note) | not run (banner read) | PASS (theme) | **PASS** | 14 rows install clean; same colours at `/x/906694/uibm-m9/home`; shell still Coral. |

B notes: both editors needed a second load (A: first load showed the tree but the canvas said "No URL and/or Screen"; C: first load stayed on "Loading..." for about 90 s). Other testers had 4 editor tabs open at the same time; the second load of each was normal, with no repair prompt. Both show the linter error "Buttons need at least one event to work": the answers chose a button with no handler, because the request does not say what it does.
S on path C: the editor banner says "Different application scope. The page is in UIBM M9 Fluent." with a button "Edit in original scope"; Save is disabled.
N: only the "theme stays off the shell" part. Access as non-admin users is left to the final N step (testers do not impersonate).

## R details (computed styles over the shadow DOM)
| Run | URL | Button | Button background | `.sn-canvas-header-container` (1512 x 56) | Root `--now-color--primary-1` |
|---|---|---|---|---|---|
| T9/A | `/now/uibm-m9/home` | "Button" (80 x 32) | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |
| T9/C | `/x/906694/uibm-m9/home` | "Primary action" (132 x 32) | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |

## Platform shell theme (Coral) before and after
| When (Denver) | `m2m_app_theme` for Unified Navigation `c86a62e2…` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 11:42 | Coral `fad87d2c…` order 0, Polaris `31bf91ae…` order 1 | `0,128,163` / `3,45,66` |
| After A commit, 11:44 | same 2 rows (read 11:45) | `0,128,163` / `3,45,66` |
| After C install, 11:47 | same 2 rows | `0,128,163` / `3,45,66` |

## Compared with v1.0 to v1.5

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | Against v1.0 | Against v1.1 to v1.5 |
|---|---|---|---|---|---|---|---|---|---|
| T9/A | FAIL (R): header stayed white, wrong CSS variable | PASS | PASS | PASS | PASS | PASS | PASS | better | same |
| T9/C | FAIL (R): same cause | PASS | PASS | PASS | PASS | PASS | PASS | better | same |

No regression. The answers have the same shape as in v1.3 to v1.5 (Portal App Shell, empty `parent_app`, two theme keys, primary button, 12 rows / 14 on C). New in v1.6: every command in both answers carries `-a pdi`, including the pre-flight; the A answer also adds a step 0 to save the shell theme baseline before the commit.

## Hand fixes
None.

## Prompt problems found
None hit in these runs. Saved command files (`verify_commands.txt` in both folders, 11 commands each) hold `-a pdi`; no placeholder and no invented alias. `T9/C/project/README.md` is the unchanged template; its `<alias>` / `YOUR_ALIAS` text is only inside the warning not to type them.

Read after the results were recorded: the gen-notes point at gaps that the tests did not hit, but that a weaker answer could:
- No rule that a theme request needs a `primary` button for the colour to show (4.9, 13.2 P96, H.3; H.3 default is `secondary`). (C note 1)
- No method for the G1 shell check (14.3 row "Theme (G1)"); `getComputedStyle(document.documentElement)` on `/now/nav/ui/home` works (tested here). (A note 4, C note 4)
- Section 14.1 has no step that saves the shell theme before the apply. (A note 9)
- No path A G1 template in Appendix A (Section 4 table, 4.9, A.9, A.10). (A note 1)
- Hex to "R, G, B" conversion and which shades to write are not stated (3.13, 4.9, THM-015, A.10). (C note 2)
- Both generators could not run `verify_readback.py` (session permission check), so the read-back command list was not in the answers; the tool ran clean here.

## New platform facts
None proved. (Seen once, not proved: a reload of the A page logged one "Uncaught" exception in platform code `ui-core-bundle.jsdbx` at `handshake`; the page has no script and still rendered right.)

## Records left on the instance
T9/A: 12 Global rows, retrieved set `f023e8bdefdf408972aaf47628de572a`, local set `f94936fa83709b10d6401665eeaad3f3`. T9/C: app "UIBM M9 Fluent" `7bb06751a8344e14957b5992a73351af` (14 rows), rollback context `ceb9ba3283b09b10d6401665eeaad34e`. No incident changed. The session's current application and update set were not changed. My Chrome tab was closed. `node_modules` under my runs deleted.
