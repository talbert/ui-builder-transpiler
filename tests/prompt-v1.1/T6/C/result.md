# T6 path C result (UIBM Q6 Tabs, Fluent, prompt v1.1)

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS (with a note: the answer's editor URL does not open the page), S not run (Section 14.3 says skip on path C), N not asked for T6.
dev435256, UI Builder 30.1.12, admin, 2026-11-29 about 15:03 to 15:12 Denver. Tester for T6 (v1.1).

## Pre-flight (reads, all as the answer expects)
- `sys_scope` `scope=sn_ui_builder`: version 30.1.12.
- `glide.appcreator.company.code` = `906694`.
- `sys_app` `scope=x_906694_uibm_q6`: no row (new scope).
- `sys_ux_page_registry` `path=uibm-q6^ORpathSTARTSWITHuibm-q6/`: no row.
- `itil` = `282bf1fac6112285017366cb5f867469` (Global).
- Components: 5 rows. Event `f49aa75023071010b1e3c50947bf65de` = `MACROPONENT_VIEWPORT_LOAD_REQUESTED` (field `event_name`; the answer's table does not name a field). Broker `b997a84053021010cbc2ddeeff7b1228` = "Look up multiple records".

## I
In `T6/C/project`: `npm install` (only the usual install-scripts warning), `npx now-sdk build -a pdi` ("Build completed successfully", `grep ERROR build.log` empty, no `dist/app/author_elective_update/`, 16 files in `dist/app/update/`). `xml_to_records.py dist/app/update` + `check_page.py built.json`: RESULT clean. `npx now-sdk install -a pdi` (15:04:27 to 15:04:35): "Installation completed", app `5c75668d16f25fa7278a7c12ece31347`, rollback context `3ebdde2a83f4d710d6401665eeaad3d5`.
After: `syslog` "Duplicate entry" in the last 15 minutes: none. `sys_metadata` in the app: 16 rows (2 `sys_ux_app_route`, 2 `sys_ux_macroponent`, 2 `sys_ux_screen`, 2 `sys_ux_screen_type`, 2 `sys_ux_page_property`, 1 each of app config, registry, ACL, ACL role, 2 `sys_module`) = the answer's 16.

## Q
Read-back commands from `verify_readback.py` (alias `pdi`) into `../readback/`, then the tool again: 0 errors, 0 warnings, 1 note (V02: the ACL role row is on the instance as `8fa7903e13214264aaf67729e6566ab6`, bound to `itil` `282bf1fac6112285017366cb5f867469`; the answer said this would happen). RESULT clean.
Role binding check: `sys_security_acl_role` for ACL `420194f2886d457a831ca3e77a9d3e91` = one row, role `itil`.

Tester note: my first read-back run wrote a shell file into the shared scratchpad, and another tester wrote a file of the same name at the same time; the read-back files got T3 rows. I removed `readback/` and ran the commands again from a private file. The result above is from the clean second run.

## R (admin, `/x/906694/uibm-q6/home`)
- Two tabs "Overview" and "Details". Overview shows "Overview text" (1512 x 30 px, screenshot).
- Click "Details": "Active incidents: 144" shows (screenshot). Live count at the same time: `/api/now/stats/incident?sysparm_count=true&sysparm_query=active=true` = 144. **Same number.**
- Click "Overview": "Overview text" shows again, the count heading goes to 0 x 0. Both tabs switch.
- Load timing (checked twice after a reload): before the click there is no `now-uxf-viewport` element and no count text in the DOM. 0 to 250 ms after the click, the heading exists with "Active incidents:" and no number yet; at 250 ms it reads "Active incidents: 144". No new `graphql` request was seen at the click.
- Console: no error. **R = PASS.**

## B (read-only, no Save)
- The answer's URL `/now/builder/ui/edit/experience/ab3bf045d7d4410abc9a64dbda0f3b32/home/0e6e7eaa304046d48d3316b52338ad85` (route name `home`) goes to the experience overview `/now/builder/ui/experience/ab3bf045...` (Application scope "UIBM Q6 Fluent", Roles "No roles found", which the answer predicted with ACC-014!).
- With the route sys_id: `/now/builder/ui/edit/experience/ab3bf045d7d4410abc9a64dbda0f3b32/f9af146ad1c74699b794984b3af564ed/0e6e7eaa304046d48d3316b52338ad85`: editor opens with the banner "Different application scope. The page is in UIBM Q6 Fluent." and "Edit in original scope" (as EXP-015 says). No repair prompt. Tree: Body > Tabs 1 > Container 1 > Heading 1; Container 2 > Viewport 1. **No extra group node.** Save disabled. Nothing saved.
- The answer's sub-page editor URL (`.../details/7bd3d...`) has the same route-name problem; not opened.

## S
Not run (path C; Section 14.3).

## N
Not asked. Access checks as non-admin users not run (no impersonation).

## The answer's untested guesses
| Guess | Result |
|---|---|
| `JSON_LITERAL` viewport-load payload with `fields`/`params` `{}` | Works. |
| Count capped at limit 1000 | Not reached (144). Count = live count. |
| Container `overrides.layout.version` 3.1.0 | Works: content shows, no extra group node. |
| UI Builder shows "Roles: No roles found" for a Fluent experience | Yes, seen on the experience overview. The ACL row has role `itil`. |
| Non-admin access with `itil` | Not tested (no impersonation). |
| Count loads at page load, before Details is clicked | No: the viewport appears only when Details is selected (see R). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | Editor URL: `<route>` must be the route **sys_id**, not the route name. Both editor URLs in the answer use names (`home`, `details`) and land on the experience overview. | CHECKS_AFTER_APPLY editor row (line ~1892), EXP-015 |
| 2 | "Already loaded when the tab opens" in the Tabs pattern is not what happens with a correct layout: the viewport is mounted only when its tab is selected. | Pattern table "Tabs and a sub-page" (line ~245), P62/P63 |
| 3 | `sys_ux_event` pre-flight: the event name is in `event_name`. Small. | 14.x pre-flight |

## A/C path note
`path` `uibm-q6` is on two registry rows (`ab3bf045...` in the app, `f1926461...` Global from T6/A). Both URLs work. The answer's pre-flight already says a `/now/` row is no clash (ID-006!), so the v1.0 finding T-3 is handled.

## sys_ids created
The 14 rows of the plan table in `answer.md` (ACL role row under `8fa7903e13214264aaf67729e6566ab6`), 2 `sys_module` rows, app `5c75668d16f25fa7278a7c12ece31347`, rollback context `3ebdde2a83f4d710d6401665eeaad3d5`.

## Files added in this folder
`readback/`, `project/build.log` (rewritten), `project/install.log`, `built.json` (rewritten by the answer's own step).
