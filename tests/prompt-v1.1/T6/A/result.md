# T6 path A result (UIBM Q6 Tabs, update set XML, prompt v1.1)

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS (with a note: the answer's editor URL does not open the page), S not run, N not asked for T6.
dev435256, UI Builder 30.1.12, admin, 2026-11-29 about 15:03 to 15:12 Denver. Tester for T6 (v1.1).

## Pre-flight (reads, all as the answer expects)
- Version: `sys_scope` `scope=sn_ui_builder` gives `version` 30.1.12 (`now-sdk query -a pdi` works on `sys_scope`; the v1.0 `sys_store_app` 403 problem is gone with this form).
- `itil`: `sys_user_role` `282bf1fac6112285017366cb5f867469` = the default in row 14. No change to `records.json` (APPLY_STEPS step 0 not needed).
- Path free: no `sys_ux_page_registry` row with path `uibm-q6` or `uibm-q6/...` before the import.
- Components: 5 rows (Tabs, Container, Heading, Workspace App Shell, Page Template). Event `f49aa75023071010b1e3c50947bf65de` = `MACROPONENT_VIEWPORT_LOAD_REQUESTED` (the field is `event_name`; `name` comes back empty).

## I
Upload of `uibm_q6_tabs.xml` on `upload.do`, then the retrieved set "UIBM Q6 Tabs" (`33c67a89f09ac602c9450b3fd96a4b55`, 14 Customer Updates). Preview: "Succeeded", Collisions 0, Total 14, 0 `sys_update_preview_problem` rows. Commit: "Succeeded in 1 Second". Local update set `cacedaae8338d710d6401665eeaad340` (state complete): 14 `sys_update_xml` rows; `sys_update_set_log` 16 rows, all status Info, none Error.

Tester note (not an answer problem): my first upload used `upload.do?sysparm_referring_url=sys_remote_update_set_list.do` **without** `&sysparm_target=sys_remote_update_set`. The page said "File uploaded" but no retrieved set, no `sys_update_xml` row and no attachment was made. With `sysparm_target=sys_remote_update_set` the upload worked (the retrieved set can be read with `now-sdk query sys_remote_update_set`; after the first upload that query found nothing, which proves the first upload made no row).

## Q
Ran the read-back commands that `prompt/tools/verify_readback.py` prints (alias `pdi`) into `readback/`, then `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean (14 rows).
ACL check 4: `sys_security_acl` `c083acb6a7ed40ef88ecc379cc0597ea` = `now.uibm-q6.*`, read, active, admin_overrides true, decision_type allow; one `sys_security_acl_role` row (`90f2ff5e366546588ba34ccd6cc7a65f`) with role `itil`.

## R (admin, `/now/uibm-q6/home`)
- Two tabs "Overview" and "Details", Overview selected. Overview shows "Overview text" (Heading, 1512 x 30 px, seen in a screenshot).
- Click "Details": "Active incidents: 145" shows under the tab bar (1512 x 30 px; screenshot). Live count read at the same moment (15:10:27): `/api/now/stats/incident?sysparm_count=true&sysparm_query=active=true` = 145. **Same number.**
- Click "Overview" again: "Overview text" shows; the count heading goes to 0 x 0 (hidden). Both tabs switch both ways.
- URL stays `/now/uibm-q6/home`. Browser console: no error. **R = PASS.**

## B (read-only, no Save)
- The answer's editor URL `/now/builder/ui/edit/experience/f1926461f480411dac8170a528014390/home/d19bce60f7754ee3b2ec58d4f3ef9abb` (route **name** `home` in the middle) does not open the page: UI Builder goes to the experience overview `/now/builder/ui/experience/f1926461...` (Roles: itil, URL path `/now/uibm-q6/`, one page "UIBM Q6 Tabs Home(1)").
- With the route **sys_id** in the middle, `/now/builder/ui/edit/experience/f1926461f480411dac8170a528014390/f12fa933926347b1ba5eba8efe1415be/d19bce60f7754ee3b2ec58d4f3ef9abb`: the editor opens, no repair prompt. Tree: Body > Tabs 1 > Container 1 > Heading 1; Container 2 > Viewport 1. **No extra group node.** Save disabled. Nothing saved.
- I count B as PASS (the page opens clean), but the answer's check URL is wrong (see prompt problems).

## S
Not run (no natural change).

## N
Not asked for T6. Access checks as an itil-only user and a canvas_user-only user (CHECKS 8) not run: no impersonation allowed.

## The answer's untested guesses
| Guess | Result |
|---|---|
| Container `overrides.layout` **with** `"version": "3.1.0"` (the v1.0 fix) | Works: both tab bodies show; no extra group node in the editor. |
| Viewport-load payload `{"viewportElementId":"viewport_1","route":"details","fields":{},"params":{}}` with `{}` (not `null`) | Works: the sub-page loads into the viewport. |
| Count = `results.length` of "Look up multiple records", limit 1000 | Works: 145 = 145. |
| "The count is already loaded when the Details tab opens" (load on page `MACROPONENT_READY`) | Not quite: before the click there is no `now-uxf-viewport` element and no "Active incidents" text in the DOM at all. The viewport and the count appear about 0.25 s after the click on Details. So in practice the sub-page shows when the tab opens. This fits the request ("loaded when the sub-page opens") even better. |
| Editor URL with the route name | Does not work (see B). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | The editor URL form `/now/builder/ui/edit/experience/<registry>/<route>/<screen>` does not say that `<route>` is the `sys_ux_app_route` **sys_id**. The model wrote the route name `home`; that URL drops to the experience overview. Say "route sys_id" and print one filled example. | CHECKS_AFTER_APPLY editor row (line ~1892), EXP-015 |
| 2 | The Tabs pattern says the sub-page is "already loaded when the tab opens". With a versioned Container `overrides.layout`, the viewport in the not-selected tab is not in the DOM until the tab is selected. Say: "shows when the tab is selected" (the v1.0 run saw the text in a hidden tab only because the broken layout rendered all slot children at 0 x 0). | Pattern table row "Tabs and a sub-page" (line ~245), P62/P63, OVL-011 |
| 3 | The answer's pre-flight 4 query of `sys_ux_event` names the field `name`; the event name is in `event_name`. Small. | 14.x pre-flight |

## sys_ids created
The 14 rows of the plan table in `answer.md` (ids as written), plus:
| Table | sys_id |
|---|---|
| `sys_remote_update_set` | `33c67a89f09ac602c9450b3fd96a4b55` |
| `sys_update_set` (local) | `cacedaae8338d710d6401665eeaad340` |

## Session state
The session's current application (Global) and update set (Default [Global]) were not changed. Added in this folder: `readback/`.
