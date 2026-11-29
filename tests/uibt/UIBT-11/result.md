# UIBT-11

**Status: PARTIAL.** The row is written and correct; the Workspaces menu did not show the new entry in the running session, and a new login was not allowed in this batch.

## What was written
One `sys_ux_registry_m2m_category` row: `page_registry` = the registry of "UIBM T04 One Variant" (`dce80a09a35c8044ac3068248474bf9b`), `experience_category` = `afb4e3e173322010f0ca1e666bf6a726` (Workspace), `order` = `500`. sys_id `4f21554e83b49310d6401665eeaad38c`. The table has no name field, so the row carries no "UIBM" text.

## Letters
- Q: ran. All three fields equal. `sys_scope` global.
- R: ran, without a new login. The Polaris **Workspaces** menu was opened twice after full page reloads, about 20 and 45 minutes after the insert. It lists Asset Workspace, CMDB Workspace, ITOM Infra Services Workspace, Knowledge Center, Process Mining Workspace, Request App Workspace, Service Operations Workspace, "UIBM GlobalApp WS" and "UIBM Scoped WS" (two Fluent test workspaces of the day before, which have the same kind of row). "UIBM T04 One Variant" is NOT listed.
- "R after a new login": NOT RUN. The brief forbids logging out. So the test cannot tell "needs a new login" from "needs something more than this row".
- I: not run.

## Deviations from the chapter
None proven. The result fits the video note in 18.6.1 that a user may have to log in again. [UNSURE]

## Fields the instance changed on insert
None.

## How it was written

Written on 2026-11-27 (Denver) on dev435256 as `admin`, UI Builder 30.1.12. Writes: Table API from a classic page tab.
Recipe: `../_batch-A-experience/helpers.js` + the lines for this test in `../_batch-A-experience/writes.js` (the helper builds the exact JSON bodies; sys_ids are random per run).
Rows as stored: the `rows-*.json` files in this folder (read with `now-sdk query -a pdi`). Checks I and F: see "Letters".
Route ACL pair (`sys_security_acl` + `sys_security_acl_role`): not created (brief rule). UI Builder shows "Roles: No roles found". Only `admin` opened the pages.

---
## 2026-11-28 (batch F-access): recheck

**Status: PASS (cause found; no row was changed).**

- Field compare: the `sys_ux_registry_m2m_category` row of "UIBM T04 One Variant" has the same fields as the rows of "UIBM Scoped WS" and "UIBM GlobalApp WS" (same `experience_category` `afb4e3e173322010f0ca1e666bf6a726`; only `order` 500 against 1000, and scope). The five `sys_ux_page_registry` rows (Scoped WS, GlobalApp WS, T82 Workspace, T50 Workspace, T04) differ only in `title`, `path`, `admin_panel`, scope and dates. Nothing to fix.
- `admin`, same browser session, about 6 hours after the insert: the Workspaces menu still lists only "UIBM GlobalApp WS" and "UIBM Scoped WS" (made on 2026-11-27 06:19 UTC). It lacks all three experiences whose row was made on 2026-11-28 03:10 to 03:14 UTC: "UIBM T04 One Variant", "UIBM T50 Workspace" and "UIBM T82 Workspace". The last one was made by Fluent `Workspace()`, the same way as "UIBM Scoped WS". So the row shape is not the cause.
- Impersonated `uibm.roletest` (a session that starts new): the Workspaces menu lists ITOM Infra Services Workspace, Knowledge Center, Process Mining Workspace, UIBM GlobalApp WS, UIBM Scoped WS, **UIBM T04 One Variant, UIBM T50 Workspace, UIBM T82 Workspace**.
- Back as `admin` (impersonation ended): the admin menu is still the old list.

**Cause:** the menu list is built when the user's session starts and is kept for that session. The one `sys_ux_registry_m2m_category` row is enough; a user sees the entry in a new session. This confirms the video note in 18.6.1 ("log in again"). The menu also filters by route access: `uibm.roletest` does not see Asset, CMDB, Request App and Service Operations Workspace.
Not tested: whether a cache flush alone refreshes a running session.
