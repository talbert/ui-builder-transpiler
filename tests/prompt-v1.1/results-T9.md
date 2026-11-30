# Prompt v1.1 rerun T9 (theme for one experience): results (2026-11-29)

dev435256, UI Builder 30.1.12, admin. Tester run about 15:02 to 15:20 Denver. Path A: upload (`upload.do?...&sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Q by the answers' read-back commands and `prompt/tools/verify_readback.py`. Details in `T9/A/result.md` and `T9/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T9/A | PASS | PASS | PASS | PASS (note) | not run | PASS | PASS | 12 rows commit clean; button `rgb(0, 121, 107)`, page header `rgb(38, 50, 56)`; shell still Coral. |
| T9/C | PASS | PASS | PASS | PASS (note) | not run | PASS | PASS | 14 rows install clean; same colours at `/x/906694/uibm-q9/home`; shell still Coral. |

The v1.0 failure of both runs (header stayed white because the theme set `--now-unified-nav_header--background-color`) is fixed: both v1.1 answers set `--now-canvas-header-container--background-color`, and the Portal App Shell header `.sn-canvas-header-container` reads it.

B note: the answers' editor URL `/now/builder/ui/edit/experience/<registry>/home/<screen>` did not open the page (path C: went to the experience overview page; path A: still "Loading..." after 20 s). With the `sys_ux_app_route` sys_id in the middle part, both pages open with no repair prompt, tree Heading 1 + Button 1, no extra group node.
S was not run (no natural change; path C would need a change of the current application).
N: access checks as a non-admin user were not run (no impersonation allowed).

## R details (computed styles, read with getBoundingClientRect over the shadow DOM)
| Run | URL | Button background | `.sn-canvas-header-container` background (1512 x 56 px) | Root `--now-color--primary-1` |
|---|---|---|---|---|
| T9/A | `/now/uibm-q9/home` | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |
| T9/C | `/x/906694/uibm-q9/home` | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |
Both pages are served alone (no Unified Navigation element), no console error after a reload.

## Platform shell theme (Coral) before and after
| When | `m2m_app_theme` for Unified Navigation `c86a62e2…` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before (15:04) | Coral `fad87d2c…` order 0, Polaris `31bf91ae…` order 1 | `0,128,163` / `3,45,66` |
| After both runs (about 15:12) | same 2 rows | `0,128,163` / `3,45,66` (dark navy Coral header in the screenshot) |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Prompt section | Runs |
|---|---|---|---|
| V11-T9-1 | The editor URL in CHECKS_AFTER_APPLY uses the route name (`…/<registry>/home/<screen>`). UI Builder 30.1.12 wants the `sys_ux_app_route` sys_id there (the editor itself opens `…/<registry>/<route sys_id>/<screen>`). Print that form. | CHECKS_AFTER_APPLY template (Editor row), EXP-015 | T9/A, T9/C |

## What the answers guessed and the instance confirmed
- `--now-canvas-header-container--background-color` colours the Portal App Shell header (was `[TEST PV1-T9]`).
- `--now-color--primary-1` alone colours a primary button.
- G1 rows on path A built from THM-001! plus the A.9 row shape: import clean, read back equal, work.
- Set A `chrome_header` / `chrome_footer` values on a Portal App Shell experience: no problem seen.
- Path C `parent_app: ''` with `to_fluent.py --keep-empty`: stays empty after install.
- `Acl()` role row under its own sys_id (V02 note only); 14 `sys_metadata` rows as said.
- Pre-flight version read on `sys_scope` (not `sys_store_app`) works through `now-sdk query`.

## Tester note
`/upload.do?sysparm_referring_url=sys_remote_update_set_list.do` without `&sysparm_target=sys_remote_update_set` takes the file ("File … uploaded, use … to access it") but makes no retrieved update set. The PLAN's URL should carry `sysparm_target`.

## Records left on the instance
T9/A: 12 Global rows, retrieved set `f53a5d2f4cde94ac9f660497d18b5205`, local set `5dce5aae8338d710d6401665eeaad36d`. T9/C: app "UIBM Q9 Fluent" `916bb2b8379e51c30924176c976a412e` (14 rows), rollback context `48ddda2a83f4d710d6401665eeaad37c`. No incident was changed. The session's current application and update set were not changed.
