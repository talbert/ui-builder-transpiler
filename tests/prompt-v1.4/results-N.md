# Prompt v1.4: N checks by impersonation (T10 and T12)

**Status: PASS. All 17 checks give the expected result.**

Run on 2026-11-30, from about 02:03 to 02:08 Denver time. Instance dev435256, UI Builder 30.1.12. This was the last step of the rerun. All other testers were done, so the tester was alone in the admin browser session. The tester worked in a new Chrome tab and closed it at the end.

## Method

- No password was typed or set. The admin session was already open.
- The tester made five users with no password through the Table API (`sys_user`), and gave them roles with `sys_user_has_role` rows:

| User (`sys_user.user_name`) | `sys_user.sys_id` | Roles |
|---|---|---|
| `uibm.x10a.viewer` | `f7a43cba83305b10d6401665eeaad3b2` | `uibm_x10a_viewer` |
| `uibm.x10a.agent` | `3ba4bcba83305b10d6401665eeaad31b` | `uibm_x10a_viewer`, `itil` |
| `uibm.x10c.viewer` | `48b4b87a83305b10d6401665eeaad3b3` | `x_906694_uibm_x10.viewer` |
| `uibm.x10c.agent` | `90b4fcba83305b10d6401665eeaad30d` | `x_906694_uibm_x10.viewer`, `itil` |
| `uibm.x.itil` | `acb4fcba83305b10d6401665eeaad3b9` | `itil` |

- To switch user, the tester sent `POST /api/now/ui/impersonate/<user sys_id>` with the header `X-UserToken: window.g_ck` from a page in the tab. Every call gave status 201.
- The page text is in shadow DOM, so the tester read each result from a screenshot.
- "Access Denied" means: the tab title "Access Denied | <experience> | ServiceNow", a lock picture, and the text "Security constraints prevent access to requested page".
- On the first page for a new user, the "Work your way" tour dialog showed. The page heading was still visible behind it. For `uibm.x.itil` the tester closed the dialog and then read the page.

## Results

Pages:
- T10/A: `/now/uibm-x10/home`
- T10/C: `/x/906694/uibm-x10/home`
- T12 Global: `/now/uibm-x12g/home`
- T12 Named: `/now/uibm-x12b/home`
- T12 Scoped: `/x/906694/uibm-x12a/home`
- T12 Fluent: `/x/906694/uibm-x12/home`

| User | Page | Expected | Seen | Result |
|---|---|---|---|---|
| `uibm.x10a.viewer` | T10/A | "Viewer view" | H1 "Viewer view" | PASS |
| `uibm.x10a.viewer` | T10/C | Access Denied (other path's role) | Access Denied | PASS |
| `uibm.x10a.agent` | T10/A | "Agent view" | H1 "Agent view" | PASS |
| `uibm.x10a.agent` | T10/C | Access Denied (other path's role) | Access Denied | PASS |
| `uibm.x10c.viewer` | T10/C | "Viewer view" | H1 "Viewer view" | PASS |
| `uibm.x10c.viewer` | T10/A | Access Denied (other path's role) | Access Denied | PASS |
| `uibm.x10c.agent` | T10/C | "Agent view" | H1 "Agent view" | PASS |
| `uibm.x.itil` | T10/A | Access Denied | Access Denied | PASS |
| `uibm.x.itil` | T10/C | Access Denied | Access Denied | PASS |
| `uibm.x.itil` | T12 Global | "Scope test X12" | "Scope test X12" + button "Say hello" | PASS |
| `uibm.x.itil` | T12 Named | "Scope test X12" | "Scope test X12" + button "Show message" | PASS |
| `uibm.x.itil` | T12 Scoped | "Scope test X12" | "Scope test X12" + button "Show message" | PASS |
| `uibm.x.itil` | T12 Fluent | "Scope test X12" | "Scope test X12" + button "Show message" | PASS |
| `uibm.x10a.viewer` (no `itil`) | T12 Global | Access Denied | Access Denied | PASS |
| `uibm.x10a.viewer` (no `itil`) | T12 Named | Access Denied | Access Denied | PASS |
| `uibm.x10a.viewer` (no `itil`) | T12 Scoped | Access Denied | Access Denied | PASS |
| `uibm.x10a.viewer` (no `itil`) | T12 Fluent | Access Denied | Access Denied | PASS |

Four rows are extra cross checks that were not asked for: a path A user on the path C page, and the other way round. The button on T12 was not clicked here; the click was checked as admin in the T12 result files.

## Summary by test

- **T10/A: N PASS.** Viewer sees "Viewer view", agent sees "Agent view", itil-only and the T10/C users get Access Denied.
- **T10/C: N PASS.** Viewer sees "Viewer view", agent sees "Agent view", itil-only and the T10/A users get Access Denied. Unlike v1 (R13, R14), this path now has its own role, so the check is complete.
- **T12 (all four pages): N PASS.** A user with only `itil` opens each page. A user with no `itil` gets Access Denied on each page. This tests the `[PARTLY_TESTED]` guesses in T12/A-named and T12/C (FLU-012): both hold.

## End state

- At 02:07 the tester impersonated admin (`6816f79cc0a8016401c5a33be04be441`) again. A check of `/api/now/ui/user/current_user` from a new page gave `admin`, sys_id `6816f79cc0a8016401c5a33be04be441`.
- The tester's tab was closed.

## Records left on the instance

- 5 `sys_user` rows (table above) and 7 `sys_user_has_role` rows: `3fa43cba83305b10d6401665eeaad3b7`, `7ba4bcba83305b10d6401665eeaad31f`, `73a4bcba83305b10d6401665eeaad326`, `08b4fcba83305b10d6401665eeaad306`, `d0b4fcba83305b10d6401665eeaad311`, `90b4fcba83305b10d6401665eeaad324`, `ecb4fcba83305b10d6401665eeaad3bd`.
- Each user now also has user preference rows from the first page load (for example the tour dialog state).
- No incident was read or changed. No page, ACL or role was changed.
