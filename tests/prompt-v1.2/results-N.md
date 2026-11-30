# Prompt v1.2: N checks by impersonation (T10 and T12)

**Status: PASS. All 17 checks are as expected.**

Run 2026-11-29, about 19:49 to 19:53 Denver time, on dev435256 (UI Builder 30.1.12). The tester was alone in the browser session. The admin session already existed in Chrome; no login page was shown. No password was typed or set.

## Method
1. Five test users were made with no password (Table API, as admin). Each user got only the roles below (rows in `sys_user_has_role`).
2. For each user: `POST /api/now/ui/impersonate/<user sys_id>` with the header `X-UserToken: window.g_ck`, from a page in the tester's own tab. Then the tester opened each page and took a screenshot. Page text is in shadow DOM, so the screenshots are the proof.
3. "Access Denied" means: the tab title "Access Denied | <experience> | ServiceNow", a lock picture, and the text "Security constraints prevent access to requested page".
4. The "Work your way" tour dialog showed on the first page of each new user. It sits over the page and is not part of the test. The heading under it was still readable. It was closed with its X button.

## Users made

| User name | sys_id | Roles given |
|---|---|---|
| `uibm.v10a.viewer` | `2d2f9bee83b01b10d6401665eeaad30c` | `uibm_v10a_viewer` |
| `uibm.v10a.agent` | `b92f9bee83b01b10d6401665eeaad3f9` | `uibm_v10a_viewer`, `itil` |
| `uibm.v10c.viewer` | `462fdbee83b01b10d6401665eeaad3f6` | `x_906694_uibm_v10.uibm_v10_viewer` |
| `uibm.v10c.agent` | `022f1fee83b01b10d6401665eeaad301` | `x_906694_uibm_v10.uibm_v10_viewer`, `itil` |
| `uibm.v.itil` | `d22f1fee83b01b10d6401665eeaad3ba` | `itil` |

## Results

Pages:
- T10/A: `/now/uibm-v10/home`
- T10/C: `/x/906694/uibm-v10/home`
- T12 Global: `/now/uibm-v12g/home`; T12 Named: `/now/uibm-v12b/home`; T12 Scoped: `/x/906694/uibm-v12a/home`; T12 Fluent: `/x/906694/uibm-v12/home`

| User | Page | Expected | Seen | Result |
|---|---|---|---|---|
| `uibm.v10a.viewer` | T10/A | "Viewer view" | heading "Viewer view", tab "UIBM V10 Restricted Home \| UIBM V10 Restricted" | PASS |
| `uibm.v10a.agent` | T10/A | "Agent view" | heading "Agent view" | PASS |
| `uibm.v.itil` | T10/A | Access Denied | Access Denied | PASS |
| `uibm.v10c.viewer` | T10/C | "Viewer view" | heading "Viewer view", tab "UIBM V10 Home \| UIBM V10 Restricted" | PASS |
| `uibm.v10c.agent` | T10/C | "Agent view" | heading "Agent view" | PASS |
| `uibm.v.itil` | T10/C | Access Denied | Access Denied | PASS |
| `uibm.v10a.viewer` | T10/C (extra: other path's role) | Access Denied | Access Denied | PASS |
| `uibm.v10c.viewer` | T10/A (extra: other path's role) | Access Denied | Access Denied | PASS |
| `uibm.v.itil` | T12 Global | "Scope test V12" | heading "Scope test V12" + button "Show message" | PASS |
| `uibm.v.itil` | T12 Named | "Scope test V12" | heading "Scope test V12" + button "Show message" | PASS |
| `uibm.v.itil` | T12 Scoped | "Scope test V12" | heading "Scope test V12" + button "Show message" | PASS |
| `uibm.v.itil` | T12 Fluent | "Scope test V12" | heading "Scope test V12" + button "Show message" | PASS |
| `uibm.v10a.viewer` (no `itil`) | T12 Global | Access Denied | Access Denied | PASS |
| `uibm.v10a.viewer` (no `itil`) | T12 Named | Access Denied | Access Denied | PASS |
| `uibm.v10a.viewer` (no `itil`) | T12 Scoped | Access Denied | Access Denied | PASS |
| `uibm.v10a.viewer` (no `itil`) | T12 Fluent | Access Denied | Access Denied | PASS |
| admin (back at the end) | session check | admin | `gs.getUserID()` = `6816f79cc0a8016401c5a33be04be441`, `g_user.userName` = admin | PASS |

## What this means
- T10/A: N PASS. The audience variant works for real users: viewer gets the default variant, viewer + `itil` gets the Agent variant, `itil` alone is stopped by the route ACL.
- T10/C: N PASS. In v1.0 T10/C stayed PARTIAL because both paths shared one role. Now each path has its own role, and the two roles do not open each other's page (the two extra rows). So T10/C is a full PASS for N.
- T12: N PASS on all four scopes (Global, named global app, scoped app, Fluent app). The `itil` route ACL lets an `itil` user in and keeps a user without `itil` out in every scope. This also confirms the `[PARTLY_TESTED]` points in T12/A-named and T12/C (non-admin access).

## Session state at the end
Impersonation ended with admin (`6816f79cc0a8016401c5a33be04be441`), checked on a fresh page load. The tester's own tab was closed. The five test users stay on the instance for later runs.
