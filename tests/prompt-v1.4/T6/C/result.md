# T6 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked for T6.)

Tester run 2026-11-30, about 01:38 to 01:47 Denver. dev435256, UI Builder 30.1.12, admin, alias `pdi`. The answer was followed exactly. No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`; `npx now-sdk build` (SDK 4.14.3): "Build completed successfully"; `grep -n ERROR build.log` empty; no `author_elective_update` folder. `xml_to_records.py` + `check_page.py` on the build: 16 records, 0/0/0, RESULT clean. `npx now-sdk install -a pdi` at 01:39: "Installation completed", rollback context `86fe643a83bc1b10d6401665eeaad32f`, app `615a83617e5dcb2c4e97e3cd330bd8a1`. |
| Q | PASS | `syslog` "Duplicate entry" in last 15 min: empty. `sys_metadata` in scope `615a83617e5dcb2c4e97e3cd330bd8a1`: 16 rows (as the answer says). ACL `x.906694.uibm-x6.*` `fc6211e314da45a38fe49915220741c7`: active, read, `admin_overrides` true, allow. Role row `e22862623b8046a1b04e2d360670cb5e` = `itil` `282bf1fac6112285017366cb5f867469`. `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02, the expected `Acl()` role-row id note), RESULT clean. |
| R | PASS | Works on the first open. Tabs switch both ways; "Overview text"; "Active incidents: 196" = live 196; one batch call, only after the Details click. |
| B | PASS | Both editor URLs open with no repair prompt. Banner: "Different application scope. The page is in UIBM X6 Fluent." with the button "Edit in original scope". Save greyed out. |
| S | not run | No natural change. Banner text recorded above. |
| N | n/a | T6 has no negative case. |

## Pre-flight (all five queries, as the answer says)
1. `sys_app` scope `x_906694_uibm_x6` or name "UIBM X6 Fluent": empty. `sys_scope` `x_906694_uibm_x6`: empty.
2. `glide.appcreator.company.code` = `906694`.
3. `sys_ux_page_registry` path `uibm-x6`: empty.
4. `itil`: one row, `282bf1fac6112285017366cb5f867469`, global.
5. UI Builder `30.1.12`.

## R (run time) in detail
- `/x/906694/uibm-x6/home` (first open, 01:44 Denver): tabs "Overview" and "Details"; Overview is selected; "Overview text" shows (1512 x 16).
- 8 s after load: 0 `/api/now/v1/batch` entries (network list and `performance` resource entries); no count heading in the DOM.
- Click on "Details": one `/api/now/v1/batch` POST (status 200, about 177 ms, about 6.6 KB). Heading "Active incidents: 196" (1512 x 30). Live count by `/api/now/stats/incident?sysparm_query=active=true&sysparm_count=true` at 01:44:12: **196**. Equal.
- Back to Overview: "Overview text" shows. No console error.

**True count?** Yes, up to 1000 (`results.length`, `limit` "1000", `returnFields` "sys_id"). 196 is above 10 and above the default page size 100, and equals the live count. Above 1000 it would show 1000 (the answer says so).
**Load only when Details is clicked?** Yes. No batch call before the click, one after it.

## B (editor, read-only, no Save)
- Page: `/now/builder/ui/edit/experience/c53620a1dadc4220b990aa3c5d6c9823/9c10f6be7d3946aebda5c5600a124bcc/6676675bcf8143b2849f7d7b0f47f1bd`. Opens, no repair prompt. Tree: Body > Tabs 1 > Container 1 > Stylized text 1, Container 2 > Viewport 1. No extra group node. "Add content" and "Add data resource" greyed out.
- Sub-page with the `/params/is-headless-viewport/true/parent-screen-id/6676.../parent-element-id/viewport_1` suffix: opens as "Sub-page", tree Body > Heading 1, data resource Look Up Records 1, canvas "Active incidents: 197". No repair prompt. Same banner.

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| `limit` "1000" and `returnFields` "sys_id" | Work: 196 counted; response about 6.6 KB. |
| `MACROPONENT_READY` load takes effect only when the Details tab first opens | Confirmed (no batch call before the click). |
| Row count 16 (12 `Record()`, ACL, ACL role, 2 `sys_module`) | Confirmed: 16. |
| Access by impersonation | Not run (final N step). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | Still open from v1.3 (T6v3-1): "after about 0.25 s" is the call time, not the time until the number shows. Say "wait until the number shows" and what to do if it does not (path A saw one first-open miss). | 14.2 CHECKS_AFTER_APPLY, CMP-018 |

Tool paths (`../../../../../prompt/tools`) and `../readback` worked from `project/` as written.

## Session and tabs
The session's current application (Global) and update set (Default [Global]) were not changed. My Chrome tab was closed.

## Records left on the instance
App `615a83617e5dcb2c4e97e3cd330bd8a1` "UIBM X6 Fluent" (16 rows), rollback context `86fe643a83bc1b10d6401665eeaad32f`. No incident was written. Added `readback/`, `project/install.log`, `project/node_modules/`; rebuilt `project/build.log`, `project/dist/` and `project/dist/built-records.json`.
