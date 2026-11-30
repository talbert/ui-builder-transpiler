# Prompt v1.2 rerun T9 (theme for one experience): results (2026-11-29)

dev435256, UI Builder 30.1.12, admin. Tester run about 19:22 to 19:30 Denver. Path A: upload (`upload.do?...&sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T9/A/result.md` and `T9/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T9/A | PASS | PASS | PASS | PASS | not run | PASS (theme) | **PASS** | 12 rows commit clean; button `rgb(0, 121, 107)`, page header `rgb(38, 50, 56)` at `/now/uibm-v9/home`; shell still Coral. |
| T9/C | PASS | PASS | PASS | PASS (note) | not run | PASS (theme) | **PASS** | 14 rows install clean; same colours at `/x/906694/uibm-v9/home`; shell still Coral. |

N: only the "theme stays off the shell" part. Access checks as non-admin users were not run (testers do not impersonate).
S: not run (no natural change; on path C it would need "Edit in original scope").

## Compared with v1.0 and v1.1

| Run | v1.0 | v1.1 | v1.2 | Against v1.0 | Against v1.1 |
|---|---|---|---|---|---|
| T9/A | FAIL (R): header stayed white, wrong CSS variable | PASS | PASS | better | same (and the editor URL now works as printed: better on B) |
| T9/C | FAIL (R): same cause | PASS | PASS | better | same (editor URL now works as printed: better on B) |

No regression.

## R details (computed styles over the shadow DOM)
| Run | URL | Button background | `.sn-canvas-header-container` (1512 x 56 px) | Root `--now-color--primary-1` |
|---|---|---|---|---|
| T9/A | `/now/uibm-v9/home` | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |
| T9/C | `/x/906694/uibm-v9/home` | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |
Both pages are served alone (no Unified Navigation element), no console error.

## Platform shell theme (Coral) before and after
| When | `m2m_app_theme` for Unified Navigation `c86a62e2…` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before (19:22) | Coral `fad87d2c…` order 0, Polaris `31bf91ae…` order 1 | `0,128,163` / `3,45,66` |
| After both runs (19:28) | same 2 rows | `0,128,163` / `3,45,66` (dark navy Coral header in the screenshot) |

## B (editor, read-only)
Both answers now print `/now/builder/ui/edit/experience/<registry>/<route sys_id>/<screen>`, and both URLs opened the page directly: no repair prompt, tree Heading 1 + Button 1, no extra group node, linter badge "Buttons need at least one event to work" (expected). Path C banner: "Different application scope. The page is in UIBM V9 Fluent." with an "Edit in original scope" button. In v1.1 T9/C and v1.2 T4/C2 the banner said "Private application scope ... can't be edited", although the `sys_scope` fields of all three apps are the same. Cause not known; not a proved fact.

## Hand fixes
None.

## Prompt problems found
None new. V11-T9-1 (editor URL with the route name, EXP-015) is fixed in both v1.2 answers.

## What the answers guessed and the instance confirmed
- `--now-canvas-header-container--background-color` colours the Portal App Shell header; `--now-color--primary-1` alone colours a primary button.
- G1 rows (`sys_ux_theme` + `m2m_app_config_theme`, Portal App Shell, empty `parent_app`) work on both paths and never touch the shell.
- Path C: `parent_app: ''` stays empty after install; `Acl()` role row under its own id; 14 `sys_metadata` rows.
- The `itil` base-system id is right on this instance.

## New platform facts
None proved. (Observation only: the editor's scope banner text for a Fluent app varied between runs with the same `sys_scope` values.)

## Records left on the instance
T9/A: 12 Global rows, retrieved set `f21d6407887f9e625aab2d0646cd96c7`, local set `7e89976283701b10d6401665eeaad3b6`. T9/C: app "UIBM V9 Fluent" `e7b236f970d54d9745776fce0290bfbf` (14 rows), rollback context `bc3993ee83301b10d6401665eeaad303`. No incident was changed. The session's current application and update set were not changed.
