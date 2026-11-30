# Prompt v1.8, N checks by impersonation (T10 and T12)

**Result: PASS. All 16 checks match what we expected.**

Run on 2026-11-30, about 14:49 to 14:52 Denver time. Instance: dev435256 (UI Builder 30.1.12). One tester worked alone in one Chrome tab, after all other testers were done. The tab was already signed in as admin, so no password was typed or set.

## Method

- I made five test users with no password. I used `POST /api/now/table/sys_user` and `POST /api/now/table/sys_user_has_role`. All role rows came back with state "active".
- I changed user with `POST /api/now/ui/impersonate/<user sys_id>`. The header `X-UserToken` was `window.g_ck` from a page in my own tab. Each call answered 201.
- After each change, `GET /api/now/ui/user/current_user` gave the expected user name.
- The page text is in shadow DOM, so I read each result from a screenshot.
- "Access Denied" means: the tab title starts with "Access Denied", and the page shows a lock picture with the text "Security constraints prevent access to requested page".
- On the first page after each new user, a "Work your way" tour dialog opened over the page. I closed it. If it covered the page, I opened the page again and took a new screenshot. The dialog is not part of the test pages.

## Test users (made in this run)

| User name (`sys_user.user_name`) | sys_id | Roles |
|---|---|---|
| `uibm.j10a.viewer` | `cfd367be83f89b10d6401665eeaad318` | `uibm_j10a_viewer` |
| `uibm.j10a.agent` | `c3d367be83f89b10d6401665eeaad3f9` | `uibm_j10a_viewer`, `itil` |
| `uibm.j10c.viewer` | `97d3e33e83f89b10d6401665eeaad3df` | `x_906694_uibm_j10.viewer` |
| `uibm.j10c.agent` | `dfd3a7be83f89b10d6401665eeaad3e4` | `x_906694_uibm_j10.viewer`, `itil` |
| `uibm.j.itil` | `a3d3e7be83f89b10d6401665eeaad385` | `itil` |

Role sys_ids: `uibm_j10a_viewer` = `95937f58c00b4e72b272d05d62647822`, `x_906694_uibm_j10.viewer` = `4b6aa7ab4e0e4198a55d9470e5c5fea4`, `itil` = `282bf1fac6112285017366cb5f867469`.

## Pages

- T10/A: `/now/uibm-j10/home`
- T10/C: `/x/906694/uibm-j10/home`
- T12 Global: `/now/uibm-j12g/home`
- T12 Named: `/now/uibm-j12b/home`
- T12 Scoped: `/x/906694/uibm-j12a/home`
- T12 Fluent: `/x/906694/uibm-j12/home`

## Results

| User | Page | Expected | Seen | Result |
|---|---|---|---|---|
| `uibm.j10a.viewer` | T10/A | "Viewer view" | H1 "Viewer view" | PASS |
| `uibm.j10a.agent` | T10/A | "Agent view" | H1 "Agent view" | PASS |
| `uibm.j.itil` | T10/A | Access Denied | Access Denied | PASS |
| `uibm.j10c.viewer` | T10/A | Access Denied (path C role only) | Access Denied | PASS |
| `uibm.j10c.viewer` | T10/C | "Viewer view" | H1 "Viewer view" | PASS |
| `uibm.j10c.agent` | T10/C | "Agent view" | H1 "Agent view" | PASS |
| `uibm.j.itil` | T10/C | Access Denied | Access Denied | PASS |
| `uibm.j10a.viewer` | T10/C | Access Denied (path A role only) | Access Denied | PASS |
| `uibm.j.itil` | T12 Global | "Scope test J12" | H1 "Scope test J12", button "Show message" | PASS |
| `uibm.j.itil` | T12 Named | "Scope test J12" | H1 "Scope test J12", button "Say hello" | PASS |
| `uibm.j.itil` | T12 Scoped | "Scope test J12" | H1 "Scope test J12", button "Say hello" | PASS |
| `uibm.j.itil` | T12 Fluent | "Scope test J12" | H1 "Scope test J12", button "Say hello" | PASS |
| `uibm.j10a.viewer` (no `itil`) | T12 Global | Access Denied | Access Denied | PASS |
| `uibm.j10a.viewer` (no `itil`) | T12 Named | Access Denied | Access Denied | PASS |
| `uibm.j10a.viewer` (no `itil`) | T12 Scoped | Access Denied | Access Denied | PASS |
| `uibm.j10a.viewer` (no `itil`) | T12 Fluent | Access Denied | Access Denied | PASS |

Note: the table has 16 checks: 8 for T10 (6 asked, plus 2 extra cross-role checks) and 8 for T12. The extra checks show that a path A role does not open the path C page, and the reverse.

## Summary per test

- **T10/A, N: PASS.** Viewer gets "Viewer view", agent gets "Agent view", `itil` only gets Access Denied.
- **T10/C, N: PASS.** The same, with the path C role `x_906694_uibm_j10.viewer`. In v1.8 the path C role is its own role (not the path A role, as in the 2026-11-29 run), so T10/C is a full PASS.
- **T12 (all four), N: PASS.** A user with only `itil` opens each page. A user with no `itil` gets Access Denied on each page.

## End of run

- I impersonated admin (`6816f79cc0a8016401c5a33be04be441`) again. `current_user` gave user name `admin` with that sys_id. The session is admin.
- I closed my tab.
- The five test users stay on the instance (no password, active). Delete them later if they are not needed.
