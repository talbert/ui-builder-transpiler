# T6 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked for T6.)

Tester run 2026-11-30, about 00:30 to 00:39 Denver. dev435256, UI Builder 30.1.12, admin, alias `pdi`. The answer was followed exactly. No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, `npx now-sdk build` (SDK 4.14.3): "Build completed successfully", `grep ERROR build.log` empty, no delete folder. `xml_to_records.py` + `check_page.py` on the build: 16 records, 0/0/0, RESULT clean. `npx now-sdk install -a pdi`: "Installation completed", rollback context `d27f1c3a83381b10d6401665eeaad3da`. |
| Q | PASS | `syslog` "Duplicate entry" in last 15 min: empty. `sys_metadata` in scope `fb1c5a872f9a880a034fe2c6ac646c36`: 16 rows (as expected). Role row `8b4707db6b5f4fd3b3eeb72f475a9c0d` binds `itil` `282bf1fac6112285017366cb5f867469`. `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02, the expected `Acl()` role-row id note), RESULT clean. |
| R | PASS | See below. 181 = live 181; the data call runs only after the Details click. |
| B | PASS | Both editor URLs open with no repair prompt. Banner: "Different application scope. The page is in UIBM W6 Fluent." with the button "Edit in original scope". |
| S | not run | No natural change. Banner text recorded above. |
| N | n/a | T6 has no negative case. |

## Pre-flight (all six queries, as the answer expects)
1. `sys_ux_page_registry` path `uibm-w6`: empty.
2. `itil`: one row, `282bf1fac6112285017366cb5f867469`, global.
3. `glide.appcreator.company.code` = `906694`.
4. `sys_app` scope `x_906694_uibm_w6`: empty.
5. `sys_ux_app_config` "UIBM W6 Tabs": empty.
6. UI Builder `30.1.12`.

## R (run time) in detail
- `/x/906694/uibm-w6/home`: tabs "Overview" and "Details"; Overview selected; "Overview text" shows (height 30).
- Before the click (8 s after load): 0 `/api/now/v1/batch` entries in the network list and in `performance` resource entries; no count heading in the DOM.
- Click on "Details": one `/api/now/v1/batch` call (status 200, duration about 156 ms, about 6.2 KB). The heading "Active incidents: 181" shows. Live count by `/api/now/stats/incident?sysparm_query=active=true&sysparm_count=true`: **181**. Equal.
- No console error.

**True count?** Yes, up to 1000 (`results.length`, `limit` "1000", `returnFields` "sys_id"). 181 is above 10 and above the default page size 100, and equals the live count.
**Load only when Details is clicked?** Yes. No batch call before the click, one after it.

## B (editor, read-only, no Save)
- Page: `/now/builder/ui/edit/experience/55f670148c634376afc100995eb7d415/a1139fe4d98744f9910b394debf4b972/c833e82fec9d4cadb18a1fb81786267d`. Opens, no repair prompt. Tree: Body > Tabs 1 > Container 1 > Heading 1, Container 2 > Viewport 1. No extra group node. Save greyed out.
- Sub-page with the `/params/is-headless-viewport/true/parent-screen-id/c833.../parent-element-id/viewport_1` suffix: opens as "Sub-page", tree Body > Heading 1, data resource Look Up Records 1, canvas "Active incidents: 187" (more incidents by other testers by then). No repair prompt.

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| `limit` "1000" and `returnFields` "sys_id" | Work: 181 counted; response about 6.2 KB. |
| `MACROPONENT_READY` load takes effect only when the tab is first selected | Confirmed (no batch call before the click). |
| UI Builder may show "Different application scope" or "Private application scope" | It shows "Different application scope. The page is in UIBM W6 Fluent." |
| Access by impersonation | Not run (final N step). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | Small: as in T6/A, "after about 0.25 s" is the mount time, not the time until the number shows. | 14.2 CHECKS_AFTER_APPLY, CMP-018 |

No path problem this time: the answer's tool paths (`../../../../../prompt/tools`) and `../readback` worked from `project/` as written (v1.2 problem 4 is fixed).

## Records left on the instance
App `fb1c5a872f9a880a034fe2c6ac646c36` "UIBM W6 Fluent" (16 rows), rollback context `d27f1c3a83381b10d6401665eeaad3da`. No incident was written. Added `readback/`, `project/install.log`, rebuilt `project/build.log` and `project/dist/built-records.json`.
