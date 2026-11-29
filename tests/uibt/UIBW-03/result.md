# UIBW-03: save a shipped read-only page as admin

**Status: PASS (the cause is now proven).** Letters Q, N. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

Shipped row used: `sys_ux_macroponent` "SGW Governance Default" `8609f09d53547610129bddeeff7b12a8` (scope `sn_cmdb_ws`, `sys_policy` = `read`). It was not changed: `sys_mod_count` 306 and `sys_updated_on` 2026-10-26 18:49:16 before and after.

## What each way of writing does
| Way | Result | Exact text |
|---|---|---|
| Table API `PATCH` of `description` | HTTP 403, nothing written | `{"error":{"message":"Operation Failed","detail":"ACL Exception Update Failed due to security constraints"},"status":"failure"}` |
| Table API `PATCH` of `sys_policy` to empty | HTTP 403, the same text | the same |
| Classic form, session application Global | the form is read-only for the scope reason | "This record is in the CMDB Workspace application, but Global is the current application. To edit this record click here." |
| Classic form opened with `sysparm_record_scope=<sn_cmdb_ws sys_id>` (the "click here" link; the session application stays Global) | no Update and no Delete button; `g_form.isReadOnly('description')` is true | Access Message: "This item is read-only based on its protection policy." The header says "You are editing a record in the CMDB Workspace application (cancel)". |
| UI Builder | not opened again in this batch. Test UPGRADE-TEST2 saw the banner "Read-only. The page definition has a protection policy." | |

On the classic form `g_form.getValue('sys_policy')` gives an empty string: the field is not on the form.

## Which field causes it: two control rows
1. **Table API insert with `sys_policy` = `read` in Global**: row "UIBM W03 policy read probe" `fcf47d1a83fc1710d6401665eeaad317`. The API ignored the field: `sys_policy` is stored empty, and a later `PATCH` of `sys_policy` (`protected`) is ignored too (HTTP 200, value stays empty). The row can be changed freely. Side fact: the insert stored an empty `name` although the body had one (the tab was a form opened with `sysparm_record_scope` at that time); a later `PATCH` set the name.
2. **Update set commit with `<sys_policy>read</sys_policy>` in Global**: row "UIBM W03 policy read xml" `1c602df5693d782d92530d8221f038b5` (file `../UIBT-F2/out/uibm-f2.xml`, retrieved set "UIBM F2 ACL defaults import"). The commit stored `sys_policy` = `read`. A Table API `PATCH` of `description` then failed with HTTP 403 and the same text "ACL Exception Update Failed due to security constraints". The row is in Global, was made by `admin` on this instance one minute before, and has nothing else in common with the shipped row.

So `sys_ux_macroponent.sys_policy` = `read` alone makes the row read-only, also for `admin`, also in Global, also for a row that this instance made itself. The Table API cannot set or clear the field. An update set commit can set it.

## For the monograph
| Statement in the monograph | What the test showed | Settled |
|---|---|---|
| ch18 18.13.12, row UIBW-03: "No test has proven that `sys_policy` is the only cause." ch16 16.8.3 / 16.9.13: "Which field makes UI Builder show a shipped page as read-only?" | A Global test row with `sys_policy` = `read` and no other special value is refused in the same way. The field is the cause. | yes (for the Table API and the classic form; the UI Builder banner on the test row was not looked at) |
| new | A generator must never write `sys_policy` = `read` or `protected` into its own XML: the customer then cannot change the page, and the Table API cannot remove the value. A new commit of the same row with an empty `sys_policy` was not tried. | new rule |

## Left on the instance
`sys_ux_macroponent` `fcf47d1a83fc1710d6401665eeaad317` (editable) and `1c602df5693d782d92530d8221f038b5` (read-only by policy; it is not on any page). Bodies: `records.json`. Read-back: `policy-macroponents.json`.
