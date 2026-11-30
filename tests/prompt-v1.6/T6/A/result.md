# T6 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked). No hand fix.

Tester run 2026-11-30, about 11:40 to 11:48 Denver. dev435256, UI Builder 30.1.12, admin session.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload by `/upload.do?...sysparm_target=sys_remote_update_set`. Preview "Succeeded", Collisions 0, Total 14, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set complete, 14 `sys_update_xml` rows, `sys_update_set_log` 16 rows, all Info. |
| Q | PASS | `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-m6.*`: active, `read`, admin_overrides true, `decision_type` allow; one role row `itil` (`282bf1fac6112285017366cb5f867469`). |
| R | PASS | See below. Tabs switch, "Overview text", "Active incidents: 208" = live 208. Data call only after the Details click. |
| B | PASS (note) | Home page and sub-page open read-only by the answer's URLs, no repair prompt, no extra group node. Note: the first open of the sub-page URL stayed on "Loading..." for more than 80 s; a reload opened it in about 30 s. Many testers had editors open at the same time; I count this as instance load, not the answer. |
| S | not run | No natural change for this test. |
| N | not asked | Impersonation is done by the final N step, not by testers. |

## Pre-flight (all read-only, with `-a pdi`)
1. UI Builder version: `30.1.12`.
2. Path `uibm-m6`: 0 rows in `sys_ux_page_registry` (free).
3. App config name "UIBM M6 Tabs": 0 rows (free).
4. `itil` sys_id: `282bf1fac6112285017366cb5f867469`, the same as in `records.json`, so no rebuild.
Also: `check_update_set.py uibm_m6_tabs.xml` gave 0 errors, 0 warnings, 1 note (U13, empty `<sys_policy/>`), 14 rows. Easy to follow.

## R in detail
- `/now/uibm-m6/home` (about 1 minute after the commit): tabs "Overview" and "Details". Overview shows the Heading "Overview text".
- Network before the click (network tool on before the page load, and `performance.getEntriesByType('resource')`): **0** `/api/now/v1/batch` calls. The sub-page code bundle `/uxpf/en/f5e67a3472e64db4844a4559a6c3f581.jsdbx` (the Details macroponent) was already loaded on page load, but no data call.
- Click "Details": one `/api/now/v1/batch` POST (status 200), and "Active incidents: 208" shows within 3 s.
- Live count, read at the same moment: `/api/now/stats/incident?sysparm_count=true&sysparm_query=active=true` = **208**. Equal.
- Back to Overview, then Details again: no new batch call (still one).
- No console error.

**True count?** The look-up has `limit` "1000" and `returnFields` "sys_id"; the label is `results.length`. 208 is above 10 and above the default page size (100), and it equals the live count. So it is a true count up to 1000 active incidents; above 1000 it would show 1000. The answer says this and asks the user (question 3).

**Data load only on the Details click?** Yes, on this load: 0 data calls before the click, 1 after it. The v1.5 note (one batch call before any click on the first load) did not happen this time.

## B in detail
- Home page `/now/builder/ui/edit/experience/3712f90c.../1f37b476.../3ab91864...`: tree Body > Tabs 1 > Container 1 > Heading 1, Container 2 > Viewport 1. Canvas shows the tabs and "Overview text". No repair prompt. Scope picker shows Global.
- Sub-page (with `/params/is-headless-viewport/true/parent-screen-id/.../parent-element-id/viewport_1`): header "UIBM M6 Tabs, Sub-page, Back to UIBM M6 Tabs"; tree Body > Heading 1; Data resources > Look Up Records 1; canvas "Active incidents: 210". No repair prompt. (See the loading note above.)
- I did not press Save.

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Overview text as a Heading (P01) inside Container 1 in the "overview" slot | Works, shows "Overview text". |
| Sub-page rows 10 to 12 from the field rules (OVL-001!), screen fields copied from A.1 | Work: imported clean, render, open in the editor. |
| Load request on `MACROPONENT_READY`; Tabs mounts the Details tab only when first selected, so the EAGER look-up runs only then | True: no data call before the click, one after it. The sub-page bundle loads early, the data does not. |
| Count = `results.length` with `limit` 1000, `returnFields` `sys_id` | Works; true count up to 1000 (208 = 208). |
| "About 0.25 s" after the click | Not measured exactly; the number was there at the first screenshot, within 3 s. |
| Sub-page editor URL with the `/params/...` suffix (EXP-015!) | Right. |

## Hand fixes
None.

## How I ran the commands
The answer's commands are `npx now-sdk ... -a pdi` from `T6/A/`. That folder has no `package.json` or `node_modules`, so I ran the same commands with the now-sdk binary of `T6/C/project/node_modules/.bin` (SDK 4.14.3). The command text and alias were not changed. `verify_commands.txt` holds `-a pdi` on all 9 lines: no placeholder, no invented alias.

## Prompt problems found
| # | Problem | Prompt section |
|---|---|---|
| T6v6-1 | Still open (T6v5-1): the run-time check says the number shows "about 0.25 s" after the click. Say "wait until it shows; if not in 10 s, reload once". | 14.1 / 14.2, CMP-018 |
| T6v6-2 | Still open (T6v5-2): the true count by Aggregation Query is still "open" in Section 0.3, so the answer uses the capped `results.length` form and must ask. | 13.2 (P30), 0.3 |
| T6v6-3 | Small: path A check commands use `npx now-sdk` from the run folder, which has no project. `npx` then needs a global or downloaded now-sdk. Say where to run them from (any Fluent project folder, or a global install). | 14.3 / 14.4 |
| T6v6-4 | Small, still open (T6v5-4): the retrieved set shows "Loaded 2026-11-30 10:31:57" (the time written in the XML), not the upload time (about 11:42). | tools (`to_update_set.py`) |

## Records left on the instance
The 14 rows of `records.json` (ids as written). Retrieved set `f1ebca56bc5d73b2ed034613124c1dde`, local update set `6329faba83709b10d6401665eeaad325`. No incident was written. The session's current application (Global) and update set (Default [Global]) were not changed (the runtime banner showed them after the work). No impersonation. Added: `readback/` in this folder.
