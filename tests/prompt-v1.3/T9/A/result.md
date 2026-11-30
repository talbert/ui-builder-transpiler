# T9 path A (update set XML), prompt v1.3: result

**Status: PASS.** No hand fix.

Tester run 2026-11-30, about 00:32 to 00:38 Denver. dev435256, UI Builder 30.1.12, admin.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Preview "Succeeded", Collisions 0, Total 12 (Inserted 12), 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 0 Seconds". Local set complete, 12 `sys_update_xml` rows, `sys_update_set_log` 14 rows, all Info. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean (12 rows). ACL `now.uibm-w9.*`: active, admin_overrides, allow, read; one role row `itil` `282bf1fa…`. |
| R | PASS | `/now/uibm-w9/home`: H1 "Themed page", one button "Button" (80 x 32) with background `rgb(0, 121, 107)` (#00796B). Page header `.sn-canvas-header-container --tall` (1512 x 56) background `rgb(38, 50, 56)` (#263238). Root `--now-color--primary-1` = `0, 121, 107`. No Unified Navigation element on the page. No console error. |
| B | PASS | Editor URL from the answer opened the page straight away. No repair prompt. Tree: Body > Heading 1, Button 1; no extra group node. Canvas shows the teal button. Linter badge 1: "Buttons need at least one event to work" (expected: the button has no handler by design). Save not pressed. |
| S | not run | No natural change. |
| N | PASS (theme part) | Platform shell kept Coral (see below). Access as non-admin users (answer check 8) not run: testers do not impersonate; the final N step does that. |

## Pre-flight (all read-only, `now-sdk query -a pdi`)
1. Path `uibm-w9`: no registry row. Free.
2. `itil` = `282bf1fac6112285017366cb5f867469` (same as in the answer). No rebuild.
3. Names "UIBM W9 Themed" (app config) and "UIBM W9 Themed Theme": no rows.
4. Portal App Shell `1e3d29d9…` and Default theme `a309795273230010fd843c78caf6a724` exist.
5. Shell baseline `m2m_app_theme` for `c86a62e2…`: Coral `fad87d2c…` order 0, `31bf91ae…` order 1.

All pre-flight steps were easy and clear.

## Platform shell theme (Coral), before and after
| When (Denver) | `m2m_app_theme` rows | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 00:33 | Coral order 0, `31bf91ae…` order 1 | `0,128,163` / `3,45,66` |
| After A and C, 00:37 | same 2 rows | `0,128,163` / `3,45,66` |

## The answer's guesses and how they came out
- Button with no handler, label "Button", variant primary: shows the theme primary colour. Confirmed.
- `--now-canvas-header-container--background-color` colours the Portal App Shell header. Confirmed.
- `bundles` and screen `event_mappings` as `[]`: import clean, runtime and editor fine.
- `sys_uib_screen_test_values` row left out: no effect seen.
- Theme only on this experience (Portal App Shell, empty `parent_app`): confirmed, shell unchanged.

## Hand fixes
None.

## Prompt problems found
None.

## Records left on the instance
12 Global rows (ids as in `records.json`), retrieved set `57865e7a6fa0d957786868a65c0d6a79`, local set `2230acb283f81b10d6401665eeaad31d`. No incident changed. Session current application and update set not changed. Added `readback/` in this folder.
