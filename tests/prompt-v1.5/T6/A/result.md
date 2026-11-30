# T6 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; R with a note; S not run; N not asked for T6.)

Tester run 2026-11-30, about 10:04 to 10:13 Denver. dev435256, UI Builder 30.1.12, admin. The answer was followed exactly. No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload by `upload.do` (with `sysparm_target=sys_remote_update_set`): retrieved set "UIBM Y6 Tabs" `d375f9c832f97b1a4fe149016952e0a3`. Preview: "Succeeded in 1 Second", Collisions 0, Total 14; 0 rows in `sys_update_preview_problem`. Commit: "Update set committed - Succeeded in 1 Second". |
| Q | PASS | Local set `6f43aa7a837c5b10d6401665eeaad3b4` (state complete). `sys_update_set_log`: 16 rows, all Info, 0 Error. `sys_update_xml`: 14 rows (the number `to_update_set.py` printed). `verify_readback.py --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-y6.*` `becf0f9979464f93a30dab4274af8885`: active, read, `ux_route`, `admin_overrides` true, allow; role row `1e876090962146f78c667991ff113fe3` = `itil` `282bf1fac6112285017366cb5f867469`. |
| R | PASS (note) | Both tabs switch; Overview shows "Overview text" (a heading); Details shows "Active incidents: 206"; live count 206. One batch call after the Details click; no new call on a second click. Note: on the very first load (before any click) one `/api/now/v1/batch` call was seen; two later loads had none. See below. |
| B | PASS | Both editor URLs open with no repair prompt; trees as the answer says. No Save pressed (Save is greyed out). |
| S | not run | No natural change. |
| N | n/a | T6 has no negative case. Access by impersonation is the final N step of the plan (testers do not impersonate). |

## Pre-flight (all four checks of step 0)
1. `sn_ui_builder` version `30.1.12`.
2. `sys_ux_page_registry` `path=uibm-y6^ORpathSTARTSWITHuibm-y6/`: empty.
3. `sys_ux_app_config` "UIBM Y6 Tabs" in Global: empty.
4. `itil` = `282bf1fac6112285017366cb5f867469` (global). Same as in the file, so no rebuild.

All clear and easy to run.

## R (run time) in detail
- `/now/uibm-y6/home`: tabs "Overview" and "Details"; Overview is selected; "Overview text" shows as a heading (larger bold text, as the answer chose: Heading, level 2).
- **First load (about 10:08 Denver, about 1 minute after the commit).** Before any click, the `performance` resource list held one `/api/now/v1/batch` entry at 1.9 s after page start (plus the usual `graphql` calls). I had not started the network tool yet, so I could not read its body. I did not click Details on this load.
- **Second load (10:08).** Network tool on from the start. Before the click: 0 `/api/now/v1/batch` calls (only `uxf/databroker/exec`, about 670 bytes, and the shell calls). Click on "Details": one `/api/now/v1/batch` call (about 5.1 KB, about 1 s); the heading shows "Active incidents: 206". Live count at 10:09 by `/api/now/stats/incident?sysparm_query=active=true&sysparm_count=true`: **206**. Equal. Back to Overview: "Overview text" shows again. Details again: no new batch call. No console error.
- **Third load (10:09).** 8 s with no click: 0 batch calls.

**True count?** Yes, up to 1000. The page counts `results.length` of "Look up multiple records" with `limit` "1000" and `returnFields` "number". 206 is above 10 and above the default page size (100), and it equals the live count. Above 1000 active incidents it would show 1000 (the answer says so and asks the user).

**Load only when Details is clicked?** Yes on the second and third loads: no batch call before the click, one after it, none on a second click. On the first load one batch call came before any click. I could not see what it read. In v1.4 the first open was also odd (no call at all after the click). Cause not proved; I do not call it a platform fact.

## B (editor, read-only, no Save)
- Page: `/now/builder/ui/edit/experience/a47e180c188a42f4ad61fe273aa89ad3/455b6c83fbf44c6a88dc31932b319ca3/3519008c56734f09b532ea9a5895a921`. In a tab that Chrome kept in the background it stayed on "Loading..." for more than 90 s; in a new front tab it opened in about 6 s. No repair prompt. Tree: Body > Tabs 1 > Container 1 > Heading 1, Container 2 > Viewport 1. No extra group node. Save greyed out.
- Sub-page (URL with `/params/is-headless-viewport/true/parent-screen-id/3519.../parent-element-id/viewport_1`): opens in about 8 s as "Sub-page" with "Back to UIBM Y6 Tabs". Tree: Body > Heading 1; data resource Look Up Records 1; canvas "Active incidents: 206". No repair prompt.

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| Count = rows the look-up returns, `limit` "1000", `returnFields` "number" | Works: 206 counted, equal to the live count. |
| Sub-page screen copies `macroponent_config` and `disable_auto_reflow` true from the A.1 screen | Works: imports clean, renders, opens in the editor. |
| The Details content mounts only on the first Details click (CMP-018); the load request sits on `MACROPONENT_READY` | Confirmed on loads 2 and 3. One unexplained batch call before any click on load 1. |
| `/now/uibm-y6/details` also opens as a full page | Not tested. |
| "Overview text" as a Heading (level 2) | Shows as a heading. The request says "text"; the C answer chose body text. Both are allowed by the prompt. |
| Access for `itil` and denial for `canvas_user` | Not run here (final N step; testers do not impersonate). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | Still open from v1.3 and v1.4: the run-time check says the number shows "after about 0.25 s". Say "wait until the number shows; if it does not show within 10 s, reload once". | 14.1 / 14.2 CHECKS_AFTER_APPLY, CMP-018 |
| 2 | Still open from v1.4 (T6v4-2): P30 true count with Aggregation Query vs Section 0.3 "still open". This answer again took the capped `results.length` form and asked the user. | 13.2 group C (P30), 0.3 |
| 3 | Small: the answer's check 3 leaves `<your now-sdk alias>` in the command. No command file was saved, so no placeholder was written to disk. | 14.4 |
| 4 | Small (tester note): the uploaded `sys_remote_update_set` gets the `sys_created_on` written in the XML by `to_update_set.py` (16:56:19 UTC, the generation time), not the upload time. A tester who looks for "the newest retrieved set" by created time can be misled. | tools (`to_update_set.py`), 14.4 |

## Session and tabs
The session's current application (`global`) and update set (`0f069bb055b703102ca070799200e85d`, Default [Global]) were the same before and after (read from `sys_user_preference`). No impersonation, no sign-out. My first Chrome tab (1788568978) left my tab group when another tester's tab group was closed and rebuilt; I could not close it with the tool. My second tab (1788568988) was closed at the end.

## Records left on the instance
The 14 rows of `records.json` (ids as written), retrieved set `d375f9c832f97b1a4fe149016952e0a3`, local set `6f43aa7a837c5b10d6401665eeaad3b4`. No incident was written. Added `readback/` in this folder.
