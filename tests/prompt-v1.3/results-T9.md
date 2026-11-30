# Prompt v1.3 rerun T9 (theme for one experience): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. Tester run about 00:32 to 00:38 Denver. Path A: upload, Preview, Commit. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T9/A/result.md` and `T9/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T9/A | PASS | PASS | PASS | PASS | not run | PASS (theme) | **PASS** | 12 rows commit clean; button `rgb(0, 121, 107)`, page header `rgb(38, 50, 56)` at `/now/uibm-w9/home`; shell still Coral. |
| T9/C | PASS | PASS | PASS | PASS (note) | not run | PASS (theme) | **PASS** | 14 rows install clean; same colours at `/x/906694/uibm-w9/home`; shell still Coral. Editor first load blank for 20 s, fine after reload. |

N: only the "theme stays off the shell" part. Access as non-admin users is left to the final N step (testers do not impersonate).

## Compared with v1.0, v1.1 and v1.2

| Run | v1.0 | v1.1 | v1.2 | v1.3 | Against v1.0 | Against v1.1 | Against v1.2 |
|---|---|---|---|---|---|---|---|
| T9/A | FAIL (R): header stayed white, wrong CSS variable | PASS | PASS | PASS | better | same | same |
| T9/C | FAIL (R): same cause | PASS | PASS | PASS | better | same | same |

No regression. The v1.3 changes (template A.2, `to_fluent.py`) did not break this test.

## R details (computed styles over the shadow DOM)
| Run | URL | Button background | `.sn-canvas-header-container` (1512 x 56) | Root `--now-color--primary-1` |
|---|---|---|---|---|
| T9/A | `/now/uibm-w9/home` | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |
| T9/C | `/x/906694/uibm-w9/home` | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |

## Platform shell theme (Coral) before and after
| When (Denver) | `m2m_app_theme` for Unified Navigation `c86a62e2…` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 00:33 | Coral `fad87d2c…` order 0, `31bf91ae…` order 1 | `0,128,163` / `3,45,66` |
| After both runs, 00:36 to 00:37 | same 2 rows | `0,128,163` / `3,45,66` |

## B (editor, read-only)
Both answers' editor URLs opened the page directly: no repair prompt, tree Heading 1 + Button 1, no extra group node, linter badge "Buttons need at least one event to work" (expected, no handler). Path C banner: "Different application scope. The page is in UIBM W9 Fluent." with "Edit in original scope" (same as v1.2). Save not pressed.

## Hand fixes
None.

## Prompt problems found
None.

## New platform facts
None proved.

## Records left on the instance
T9/A: 12 Global rows, retrieved set `57865e7a6fa0d957786868a65c0d6a79`, local set `2230acb283f81b10d6401665eeaad31d`. T9/C: app "UIBM W9 Fluent" `3b3e35cfd3d9d9cd59a93438f0455c0f` (14 rows), rollback context `6b7060b683f81b10d6401665eeaad348`. No incident changed. The session's current application and update set were not changed. My Chrome tab was closed.
