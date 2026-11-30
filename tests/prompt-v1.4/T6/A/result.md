# T6 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; R with a note; S not run; N not asked for T6.)

Tester run 2026-11-30, about 01:38 to 01:47 Denver. dev435256, UI Builder 30.1.12, admin. The answer was followed exactly. No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload by `upload.do` (with `sysparm_target=sys_remote_update_set`): retrieved set "UIBM X6 Tabs" `c80c0cd7b463ed00a9ac99da2a1b9263`. Preview: "Succeeded", Inserted 14, Collisions 0, Total 14; 0 rows in `sys_update_preview_problem`. Commit: "Update set committed - Succeeded in 1 Second". |
| Q | PASS | Local set `fe5fe0fa83bc1b10d6401665eeaad3f7` (state complete). `sys_update_set_log`: 16 rows, all Info, 0 Error. `sys_update_xml`: 14 rows. `verify_readback.py --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-x6.*` `aa8eae4143b443b49595b031b5421e03`: active, read, `admin_overrides` true, allow; role row `2a0d6c13a5204fe8b2c38d1137b9f2b8` = `itil` `282bf1fac6112285017366cb5f867469`. |
| R | PASS (note) | Tabs switch both ways; "Overview text"; "Active incidents: 196" = live 196. One batch call, only after the Details click. **Note:** on the very first open (about 1 minute after the commit) the Details tab showed "Active incidents:" with no number and no batch call for 14 s. The next two loads worked. See below. |
| B | PASS | Both editor URLs open with no repair prompt; trees as the answer says. No Save pressed. |
| S | not run | No natural change. |
| N | n/a | T6 has no negative case. Access by impersonation is the final N step of the plan. |

## Pre-flight (all four checks, as the answer says)
1. `itil` = `282bf1fac6112285017366cb5f867469` (global). Same as in the file, so no rebuild.
2. `sys_ux_page_registry` path `uibm-x6` or `uibm-x6/...`: empty.
3. `sys_ux_app_config` "UIBM X6 Tabs": empty.
4. `sn_ui_builder` version `30.1.12`.

## R (run time) in detail
- `/now/uibm-x6/home`: tabs "Overview" and "Details"; Overview is selected; "Overview text" shows (`<p>`, 1512 x 16).
- **First open, 01:41 Denver.** Before the click: 0 `/api/now/v1/batch` entries (network list and `performance` resource entries). Click on "Details": the heading "Active incidents:" showed (1512 x 30) with no number. After 14 s still no number and still no batch call. Console: two platform errors ("StackContextManager.with error running provided function", "Error while saving Layout Bounds Information"), not from this page.
- Control: the v1.3 page `/now/uibm-w6/home` (same sub-page JSON, checked by a diff of `data` and `composition`) worked right after: "Active incidents: 196".
- **Second open of X6, 01:43.** 0 batch calls before the click. Click on "Details": one `/api/now/v1/batch` call 172 ms after the click (status 200, about 189 ms, about 6.6 KB); heading "Active incidents: 196". Live count by `/api/now/stats/incident?sysparm_query=active=true&sysparm_count=true` at 01:43:34: **196**. Equal. Back to Overview: "Overview text" shows again; Details again: no new batch call. No console error.
- **Third open, 01:46.** Same: 0 calls before, one call 181 ms after the click, "Active incidents: 197" (one more incident made by another tester meanwhile).

**True count?** Yes, up to 1000. The page counts `results.length` of "Look up multiple records" with `limit` "1000" and `returnFields` "sys_id". 196 is above 10 and above the default page size (100), and equals the live count. Above 1000 active incidents it would show 1000 (the answer says so).
**Load only when Details is clicked?** Yes. No batch call before the click, one call after it, none on a second click.

About the first-open miss: no hand fix was made; only a page reload. I could not repeat it. Path C, opened for the first time a few minutes later, worked on its first open. So I count R as PASS, but a user who opens the page right after the commit may see the heading with no number once. Cause not proved (maybe a cache of the new page definitions on a busy instance).

## B (editor, read-only, no Save)
- Page: `/now/builder/ui/edit/experience/77f2aa2710a0449f8bcb3138c48bd408/ea5d7bff0c3b4d938d9c6c2b479f81c0/c6b89782d6ec4e309cc760e155d292b4`. Opens in about 20 s, no repair prompt. Tree: Body > Tabs 1 > Container 1 > Stylized text 1, Container 2 > Viewport 1. No extra group node. Canvas shows Overview / Details and "Overview text". Save greyed out.
- Sub-page (URL with `/params/is-headless-viewport/true/parent-screen-id/c6b8.../parent-element-id/viewport_1`): opens as "Sub-page overview" with "Back to UIBM X6 Tabs Home default". Tree: Body > Heading 1; data resource Look Up Records 1; canvas "Active incidents: 197". No repair prompt.

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| `limit` "1000" and `returnFields` "sys_id" (value changes of the tested shape) | Work: 196 counted; response about 6.6 KB. |
| The batch call goes out about 0.25 s after the first Details click, not at page load | Confirmed on the 2nd and 3rd open (172 ms, 181 ms). On the 1st open no call at all (see R note). |
| Stylized text `tag` `p` and Heading `level` `2` | Work: `<p>` and `<h2>` in the DOM. |
| Access for `itil` and denial for `canvas_user` | Not run here (final N step, impersonation not allowed for testers). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | Still open from v1.3 (T6v3-1): the run-time check says the number shows "after about 0.25 s". That is the time of the call, not a promise. Say "wait until the number shows; if it does not show within 10 s, reload once and try again" (see the first-open note). | 14.1 / 14.2 CHECKS_AFTER_APPLY, CMP-018 |
| 2 | Small: the answer's check 3 gives only the `--urls` form in the code block, and names `--alias` in a side note. Both work. | 14.4 |

## Session and tabs
The session's current application (Global) and update set (Default [Global]) were the same before and after. No impersonation, no sign-out. My Chrome tab was closed at the end.

## Tester note (not a page problem)
During Q the disk of this Mac was full for a short time. The first read-back wrote an empty `sys_security_acl_role.byacl.json`, and `verify_readback.py` then said MISSING for the role row. A direct query showed the row is there. I deleted the readback files and ran the read-back again: clean. The tool reads an empty file as "not JSON; skipped" and then reports MISSING; a clearer message ("file empty, read it again") would help.

## Records left on the instance
The 14 rows of `records.json` (ids as written), retrieved set `c80c0cd7b463ed00a9ac99da2a1b9263`, local set `fe5fe0fa83bc1b10d6401665eeaad3f7`. No incident was written. Added `readback/` in this folder.
