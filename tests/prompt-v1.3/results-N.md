# Prompt v1.3: N checks by impersonation (T10 and T12)

**Result: PASS. All 17 checks gave the expected result (13 required checks and 4 extra checks).**

Run on 2026-11-30, from about 00:50 to 00:58 Denver time, on dev435256 (UI Builder 30.1.12). One tester worked alone in one Chrome tab. The session was admin at the start. No password was typed or set.

## Users made (no password)

The users were made with the Table API from the admin tab. The roles are direct grants in `sys_user_has_role`.

| User | sys_id | Roles |
|---|---|---|
| `uibm.w10a.viewer` | `8df4e832837c1b10d6401665eeaad35c` | `uibm_w10a_viewer` |
| `uibm.w10a.agent` | `15f420b2837c1b10d6401665eeaad314` | `uibm_w10a_viewer` + `itil` |
| `uibm.w10c.viewer` | `25f460b2837c1b10d6401665eeaad325` | `x_906694_uibm_w10.viewer` |
| `uibm.w10c.agent` | `71f460b2837c1b10d6401665eeaad334` | `x_906694_uibm_w10.viewer` + `itil` |
| `uibm.w.itil` | `0ef460b2837c1b10d6401665eeaad3d9` | `itil` |

## Method

1. Impersonate the user: `POST /api/now/ui/impersonate/<user sys_id>`, with the header `X-UserToken: window.g_ck` taken from a page in the same tab. Each call returned 201.
2. Open the page, wait, take a screenshot. The page text is in shadow DOM, so the result comes from the screenshot. For the T12 pages, the tab title was also read.
3. Each user sees a "Work your way" tour dialog the first time. It was closed. It is not part of the test page.

"Access Denied" here means the tab title "Access Denied | &lt;experience&gt; | ServiceNow" and a lock picture with the text "Security constraints prevent access to requested page".

## Results

| User | Page | Expected | Seen | Result |
|---|---|---|---|---|
| `uibm.w10a.viewer` | T10/A `/now/uibm-w10/home` | "Viewer view" | "Viewer view" | PASS |
| `uibm.w10a.agent` | T10/A `/now/uibm-w10/home` | "Agent view" | "Agent view" | PASS |
| `uibm.w.itil` | T10/A `/now/uibm-w10/home` | Access Denied | Access Denied | PASS |
| `uibm.w10c.viewer` | T10/C `/x/906694/uibm-w10/home` | "Viewer view" | "Viewer view" | PASS |
| `uibm.w10c.agent` | T10/C `/x/906694/uibm-w10/home` | "Agent view" | "Agent view" | PASS |
| `uibm.w.itil` | T10/C `/x/906694/uibm-w10/home` | Access Denied | Access Denied | PASS |
| `uibm.w.itil` | T12 Global `/now/uibm-w12g/home` | "Scope test W12" | "Scope test W12" + button "Show message" | PASS |
| `uibm.w.itil` | T12 Named `/now/uibm-w12b/home` | "Scope test W12" | "Scope test W12" + button "Say hello" | PASS |
| `uibm.w.itil` | T12 Scoped `/x/906694/uibm-w12a/home` | "Scope test W12" | "Scope test W12" + button "Say hello" | PASS |
| `uibm.w.itil` | T12 Fluent `/x/906694/uibm-w12/home` | "Scope test W12" | "Scope test W12" + button "Say hello" | PASS |
| `uibm.w10a.viewer` | T12 Global | Access Denied | Access Denied | PASS |
| `uibm.w10a.viewer` | T12 Named | Access Denied | Access Denied | PASS |
| `uibm.w10a.viewer` | T12 Scoped | Access Denied | Access Denied | PASS |
| `uibm.w10a.viewer` | T12 Fluent | Access Denied | Access Denied | PASS |

Extra checks. These show that the roles of the two paths are separate:

| User | Page | Expected | Seen | Result |
|---|---|---|---|---|
| `uibm.w10a.viewer` | T10/C `/x/906694/uibm-w10/home` | Access Denied | Access Denied | PASS |
| `uibm.w10c.viewer` | T10/A `/now/uibm-w10/home` | Access Denied | Access Denied | PASS |

(The table above has 14 rows. With the 2 extra rows and the admin check below, 17 checks gave the expected result.)

## What this means

- T10/A: N PASS. The page uses the path's own role, and the audience works by `itil`.
- T10/C: N PASS. In the v1.0 N run (2026-11-29), the path C role row was still the path A role (problems R13, R14). That problem is gone: the scoped role `x_906694_uibm_w10.viewer` opens the page alone, and the path A role does not.
- T12 (all four paths): N PASS. The `itil` route ACL lets an itil-only user in and keeps a user without `itil` out.

## Note on timing

One screenshot taken 4 seconds after a page change still showed the page before it (wrong experience name in the top bar). After this, each T12 check used a 6 second wait and also read the tab title. The results above use only screenshots where the top bar or the tab title matches the page.

## End state

- The session was set back to admin (`POST /api/now/ui/impersonate/6816f79cc0a8016401c5a33be04be441`, 201). Check at 00:58 Denver: `/api/now/ui/user/current_user` returned `admin`, `6816f79cc0a8016401c5a33be04be441`. PASS.
- The tab was closed.
- Records left on the instance: the 5 users above and their 7 direct role rows. No incident was read or changed. The session's current application and update set were not changed.
