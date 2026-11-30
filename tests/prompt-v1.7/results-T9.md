# Prompt v1.7 rerun T9 (theme for one experience): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. Tester run about 13:20 to 13:27 Denver. Path A: upload, Preview, Commit in my own Chrome tab. Path C: `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T9/A/result.md` and `T9/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T9/A | PASS | PASS | PASS | PASS (note) | not run | PASS (theme) | **PASS** | 12 rows commit clean, 0 preview problems, log 14 Info; button `rgb(0, 121, 107)`, page header `rgb(38, 50, 56)` at `/now/uibm-n9/home`; shell still Coral. |
| T9/C | PASS | PASS | PASS | PASS (note) | not run (banner read) | PASS (theme) | **PASS** | 14 rows install clean; same colours at `/x/906694/uibm-n9/home`; shell still Coral. |

B notes: both editors opened at the first load (about 20 s each), no repair prompt, tree Body > Heading 1, Button 1. Both show 1 linter error "Buttons need at least one event to work": the answers chose a button with no handler, because the request does not say what it does.
S on path C: the editor banner says "Different application scope. The page is in UIBM N9 Fluent." with a button "Edit in original scope"; Save is disabled.
N: only the "theme stays off the shell" part. Access as non-admin users is left to the final N step (testers do not impersonate).

## R details (computed styles over the shadow DOM)
| Run | URL | Button | Button background | `.sn-canvas-header-container` (1512 x 56) | Root `--now-color--primary-1` |
|---|---|---|---|---|---|
| T9/A | `/now/uibm-n9/home` | "Themed button" (138 x 32, `-primary`) | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |
| T9/C | `/x/906694/uibm-n9/home` | "Themed button" (138 x 32, `-primary`) | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |

No console error on either page.

## Platform shell theme (Coral) before and after
| When (Denver) | `m2m_app_theme` for Unified Navigation `c86a62e2…` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 13:21 | Coral `fad87d2c…` order 0, Polaris `31bf91ae…` order 1 | `0,128,163` / `3,45,66` |
| After A commit, 13:22 | (not read) | `0,128,163` / `3,45,66` |
| After C install, 13:24 | same 2 rows | `0,128,163` / `3,45,66` |

## Compared with v1.0 to v1.6

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | Against v1.0 | Against v1.1 to v1.6 |
|---|---|---|---|---|---|---|---|---|---|---|
| T9/A | FAIL (R): header stayed white, wrong CSS variable | PASS | PASS | PASS | PASS | PASS | PASS | PASS | better | same |
| T9/C | FAIL (R): same cause | PASS | PASS | PASS | PASS | PASS | PASS | PASS | better | same |

No regression. The answers have the same shape as v1.3 to v1.6 (Portal App Shell, empty `parent_app`, two theme keys, primary button, 12 rows / 14 on C). Small gains over v1.6: the editor opened at the first load (v1.6 needed a second load on both; this is likely shared load, not the rows); the A answer now gives the label "Themed button" and asks about the missing frame as its first question. New in v1.7: path A reads are list URLs by default (with a now-sdk `-a pdi` file as the alternative); I used the now-sdk file because a global `now-sdk` is on this Mac.

## Hand fixes
None.

## Prompt problems found
None that made a letter fail. Saved command files: `T9/A/readback_global_commands.txt` (11 commands) and `T9/C/verify_commands.txt` (11, made by the tool) hold `-a pdi`; no placeholder alias and no invented alias. The C answer's build command has no `-a`; I added `-a pdi` as the rules say.

One point to fix (seen in the run, and gen-notes A note 1 says the same): `T9/A/readback_urls.txt`, the v1.7 path A default, holds `https://<instance>.service-now.com` in all 11 URLs. It is not an alias placeholder, but a user on the URL path must edit 11 lines by hand. The prompt has no ask-first question for the instance name, and `verify_readback.py --urls` accepts `<instance>` with exit 0 (Sections 14.1, 15.1; tool `verify_readback.py`).

Read after the results were recorded (gen-notes), and what the runs show:
- A note 4 / C note 2 (set A `chrome_header` on the Portal App Shell; does a header show?): yes, `.sn-canvas-header-container` (1512 x 56) is drawn and takes the colour.
- C note 4 (14.3 names "app config" for `m2m_app_theme`): the answer's query by `ux_app=c86a62e2…` is right; it returns the 2 shell rows.
- C note 1 (`new-scope-id` before step 0): works; the scopeId installed clean after a free step 0.
- A note 3 / C note 3 (no Unified Navigation frame is a trade-off): both answers say it; the prompt should make it a rule (15.1.2 E2, 15.1.5 T1).
- A note 5 / C note 6 (no default label or `variant` for a button with no action; `primary` is needed for the colour to show): both chose `primary`; still a guess, not a rule (15.1.3 P6, 13.2 P96, H.3).

## New platform facts
None proved.

## Records left on the instance
T9/A: 12 Global rows, retrieved set `66d763c9128c9aa05a67896d27611d24`, local set `4fcf0bb283b49b10d6401665eeaad38e`. T9/C: app "UIBM N9 Fluent" `56df88e21ac0c5c9926d96ede530ff90` (14 rows), rollback context `ff109f7683b49b10d6401665eeaad376`. No incident changed. The session's current application and update set were not changed. Chrome: the shared tab group was rebuilt twice by other testers during my run; my tabs 1788569046 and 1788569051 dropped out of the group, so I could not close them with the tool (they may still be open on `/x/906694/uibm-n9/home` and on the T9/A editor; the editor was not saved). My last tab (1788569056) was closed. `node_modules` under my runs deleted.
