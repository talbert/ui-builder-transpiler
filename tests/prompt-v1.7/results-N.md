# Prompt v1.7, N checks by impersonation (T10 and T12)

Run 2026-11-30, about 13:45 to 13:51 Denver time. Instance dev435256, UI Builder 30.1.12. This step ran alone, after all other testers were done.

**Result: PASS. All 20 checks are as expected.**

## Method
- The admin session was already open in Chrome (own tab). No password was typed or set.
- Five test users were made with no password (Table API, `sys_user` and `sys_user_has_role`):

| User | sys_id | Roles given |
|---|---|---|
| `uibm.n10a.viewer` | `21c51f7683389b10d6401665eeaad38f` | `uibm_n10a_viewer` (`7626f702...`, the T10/A role) |
| `uibm.n10a.agent` | `2dc55f7683389b10d6401665eeaad324` | `uibm_n10a_viewer` + `itil` |
| `uibm.n10c.viewer` | `fdc59f7683389b10d6401665eeaad323` | `x_906694_uibm_n10.viewer` (`b904f8d3...`, the T10/C role) |
| `uibm.n10c.agent` | `71c59f7683389b10d6401665eeaad33b` | `x_906694_uibm_n10.viewer` + `itil` |
| `uibm.n.itil` | `5ac5df7683389b10d6401665eeaad319` | `itil` only (`282bf1fa...`) |

- To act as a user: `POST /api/now/ui/impersonate/<user sys_id>` with header `X-UserToken: window.g_ck` (answer 201 each time). After each switch, `/api/now/ui/user/current_user` gave the expected user name.
- The page text is in shadow DOM, so the result was read from a screenshot of each page. The tab title was also read.
- "Access Denied" means: tab title "Access Denied | <experience> | ServiceNow" and a lock picture with "Security constraints prevent access to requested page".
- The "Work your way" tour dialog showed on the first page of some users. It covers the page but the heading was readable behind it. It was closed where it was in the way.

## Results

| User | Page | Expected | Seen | Result |
|---|---|---|---|---|
| `uibm.n10a.viewer` | T10/A `/now/uibm-n10/home` | "Viewer view" | "Viewer view" | PASS |
| `uibm.n10a.agent` | T10/A `/now/uibm-n10/home` | "Agent view" | "Agent view" | PASS |
| `uibm.n.itil` | T10/A `/now/uibm-n10/home` | Access Denied | Access Denied | PASS |
| `uibm.n10c.viewer` | T10/C `/x/906694/uibm-n10/home` | "Viewer view" | "Viewer view" | PASS |
| `uibm.n10c.agent` | T10/C `/x/906694/uibm-n10/home` | "Agent view" | "Agent view" | PASS |
| `uibm.n.itil` | T10/C `/x/906694/uibm-n10/home` | Access Denied | Access Denied | PASS |
| `uibm.n10a.viewer` | T10/C `/x/906694/uibm-n10/home` (other path's role) | Access Denied | Access Denied | PASS |
| `uibm.n10c.viewer` | T10/A `/now/uibm-n10/home` (other path's role) | Access Denied | Access Denied | PASS |
| `uibm.n.itil` | T12 Global `/now/uibm-n12g/home` | "Scope test N12" | "Scope test N12", button "Show message" | PASS |
| `uibm.n.itil` | T12 Named `/now/uibm-n12b/home` | "Scope test N12" | "Scope test N12", button "Say hello" | PASS |
| `uibm.n.itil` | T12 Scoped `/x/906694/uibm-n12a/home` | "Scope test N12" | "Scope test N12", button "Say hello" | PASS |
| `uibm.n.itil` | T12 Fluent `/x/906694/uibm-n12/home` | "Scope test N12" | "Scope test N12", button "Say hello" | PASS |
| `uibm.n10a.viewer` | T12 Global | Access Denied | Access Denied | PASS |
| `uibm.n10a.viewer` | T12 Named | Access Denied | Access Denied | PASS |
| `uibm.n10a.viewer` | T12 Scoped | Access Denied | Access Denied | PASS |
| `uibm.n10a.viewer` | T12 Fluent | Access Denied | Access Denied | PASS |
| `uibm.n10c.viewer` | T12 Global | Access Denied | Access Denied (tab title) | PASS |
| `uibm.n10c.viewer` | T12 Named | Access Denied | Access Denied (tab title) | PASS |
| `uibm.n10c.viewer` | T12 Scoped | Access Denied | Access Denied (tab title) | PASS |
| `uibm.n10c.viewer` | T12 Fluent | Access Denied | Access Denied (screenshot and tab title) | PASS |

The two "other path's role" rows were extra checks. They show that each path's route ACL accepts only its own role.

## Summary per test
- T10/A: N PASS. The variant choice by audience works (viewer gets the order-200 default, agent gets the order-100 `itil` variant). T10/A is now PASS on all run letters.
- T10/C: N PASS. Same as T10/A, with the scoped role. T10/C is now PASS on all run letters.
- T12 (all four pages): N PASS. Users with `itil` get the page; users without `itil` get Access Denied.

## End state
- At the end the session was switched back to admin (`6816f79cc0a8016401c5a33be04be441`). `current_user` answered `admin` at 13:50 Denver.
- The tester's Chrome tab was closed.
- The five test users and their role rows stay on dev435256 (no password, active). No incident was read or changed. This step did not change the current application or update set (not read again after the run).
