# UIBT-143 Small runtime checks

Status: **PARTIAL**. The menu check gave a clear result. The policy check could not be made with the Table API.

Run: 2026-11-28, about 16:40 to 17:20 Denver time. dev435256, user admin, Global scope, UI Builder 30.1.12. Writes by Table API from a classic page tab. Checks I (update set XML) and F (Fluent) not run. No impersonation.
Files: `notes-raw.md` (every body value sent and every observation, in run order), `records-readback.json` (the rows as stored, read with `now-sdk query -a pdi`; several JSON objects one after another).

## 1. `sys_policy` = `read` on a UIBM page
- PATCH of `sys_ux_macroponent.sys_policy` to `read` on "UIBM T143 Policy Page" (`21eee1da83bc1710d6401665eeaad323`): HTTP 200, but the field stayed empty and `sys_mod_count` stayed 0. The write is dropped without a message.
- POST of a new page row with `sys_policy` = `read` in the body: HTTP 201, but the stored row was **empty**: no name, no `composition`, no `layout`, no `extends`, empty `sys_policy`. The one key made the instance drop every sent field. The row (`522fe91e83bc1710d6401665eeaad328`) was then named "UIBM T143 Policy Page 2" by PATCH.
- UI Builder opens "UIBM T143 Policy Page" as a normal editable page, as expected with an empty field.
- So the Table API cannot set `sys_policy` (admin, no elevated role). The read-only check in UI Builder on a UIBM page was not possible this way. Next try: an update set XML with `<sys_policy>read</sys_policy>` (not run in this batch).

## 2. Workspaces menu after a new `sys_ux_registry_m2m_category` row
- Row for "UIBM T137 Workspace" inserted at about 17:00. One reload of a `/now/` page in the same admin session, about 15 seconds later: the Workspaces menu lists "UIBM T137 Workspace".
- Second row for "UIBM T141 Workspace B" at 17:01:53: listed after the next reload.
- The menu also lists "UIBM T04 One Variant", "UIBM T50 Workspace" and "UIBM T82 Workspace", which batch F-access saw missing in the admin session.
- No cache flush and no new login was needed. `cache.do` was **not run**: nothing was left to test, and a flush slows the other helpers.
- Why batches A-experience and F-access saw a stale menu is not known. Possible causes: a newer admin session, or a cache reset by the upgrade tests of the afternoon.

## Open points
| Statement in the monograph | What the test showed | Settled |
|---|---|---|
| ch03, ch09 9.11 and 9.15, ch11, ch18 18.6.1 and 18.12 (question 47): does a cache flush refresh the Workspaces menu of a running session? | On 2026-11-28 17:00 no flush was needed: a new row showed after one page reload in the running session. This does not fit "the menu of a running session is stale" | partly (the flush itself was not run; the stale case could not be reproduced) |
| ch16 16.8.3 and 16.21 (question 8): which field makes UI Builder mark a page read-only | Not tested: the Table API does not store `sys_policy` | no |
| ch16 (item "8: Not found") | Same | no |

## New facts
- A Table API PATCH of `sys_policy` returns 200 and changes nothing.
- A Table API POST that carries `sys_policy` stores an empty row. A generator must never send the field in a Table API body.
