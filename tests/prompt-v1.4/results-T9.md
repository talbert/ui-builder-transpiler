# Prompt v1.4 rerun T9 (theme for one experience): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. Tester run about 01:39 to 01:50 Denver. Path A: upload, Preview, Commit. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T9/A/result.md` and `T9/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T9/A | PASS | PASS | PASS | PASS (note) | not run | PASS (theme) | **PASS** | 12 rows commit clean; button `rgb(0, 121, 107)`, page header `rgb(38, 50, 56)` at `/now/uibm-x9/home`; shell still Coral. Editor needed 3 loads (shared instance load). |
| T9/C | PASS | PASS | PASS | PASS | not run | PASS (theme) | **PASS** | 14 rows install clean; same colours at `/x/906694/uibm-x9/home`; shell still Coral. |

N: only the "theme stays off the shell" part. Access as non-admin users is left to the final N step (testers do not impersonate).

## Compared with v1.0 to v1.3

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | Against v1.0 | Against v1.1 to v1.3 |
|---|---|---|---|---|---|---|---|
| T9/A | FAIL (R): header stayed white, wrong CSS variable | PASS | PASS | PASS | PASS | better | same |
| T9/C | FAIL (R): same cause | PASS | PASS | PASS | PASS | better | same |

No regression. The v1.4 changes (templates A.1, A.2 and `check_page.py`) did not break this test. The two answers are the same shape as in v1.3 (Portal App Shell, empty `parent_app`, two theme keys).

## R details (computed styles over the shadow DOM)
| Run | URL | Button background | `.sn-canvas-header-container` (1512 x 56) | Root `--now-color--primary-1` |
|---|---|---|---|---|
| T9/A | `/now/uibm-x9/home` | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |
| T9/C | `/x/906694/uibm-x9/home` | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |

## Platform shell theme (Coral) before and after
| When (Denver) | `m2m_app_theme` for Unified Navigation `c86a62e2…` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 01:39 (rows), 01:41 (styles) | Coral `fad87d2c…` order 0, `31bf91ae…` order 1 | `0,128,163` / `3,45,66` |
| After both runs, 01:44 to 01:45 | same 2 rows | `0,128,163` / `3,45,66` |

## B (editor, read-only)
Both answers' editor URLs opened the page: no repair prompt, tree Heading 1 + Button 1, no extra group node, linter "Buttons need at least one event to work" (expected). Path C banner: "Different application scope. The page is in UIBM X9 Fluent." with "Edit in original scope". Path A needed three loads: first the canvas said "No URL and/or Screen", then "Loading..." for over 2 minutes, then fine in about 30 s. Many testers had editor tabs open at the same time; I do not count this against the rows. Save not pressed.

## Hand fixes
None.

## Prompt problems found
None. Tool note: `verify_readback.py` V02 note prints "not :" with an empty value (harmless).

## New platform facts
None proved.

## Records left on the instance
T9/A: 12 Global rows, retrieved set `9ef1bf317c913d65629c0d8962b90f7c`, local set `dfafac3e83bc1b10d6401665eeaad3fe`. T9/C: app "UIBM X9 Fluent" `a632e19fcc3bd90477bb0f03d0fe3922` (14 rows), rollback context `8b2fe0ba83bc1b10d6401665eeaad3ce`. No incident changed. The session's current application and update set were not changed. My Chrome tab was closed.
