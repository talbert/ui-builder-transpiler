# Prompt v1.5, N checks by impersonation (T10 and T12)

**Status: PASS. All 17 checks gave the expected result.**

Run 2026-11-30, about 10:25 to 10:33 Denver time, on dev435256 (UI Builder 30.1.12). This step ran alone, after all other testers had finished. The session was admin at the start. No password was typed or set.

## How the check was done
- Five users were made in `sys_user` with no password, and their roles were added in `sys_user_has_role` (Table API, as admin):

| User | sys_id | Roles |
|---|---|---|
| `uibm.y10a.viewer` | `feb8ee3a83fc5b10d6401665eeaad326` | `uibm_y10a_viewer` |
| `uibm.y10a.agent` | `7ab8627a83fc5b10d6401665eeaad363` | `uibm_y10a_viewer`, `itil` |
| `uibm.y10c.viewer` | `8fb8a27a83fc5b10d6401665eeaad349` | `x_906694_uibm_y10.viewer` |
| `uibm.y10c.agent` | `4bb8a27a83fc5b10d6401665eeaad354` | `x_906694_uibm_y10.viewer`, `itil` |
| `uibm.y.itil` | `93b8e2f683fc5b10d6401665eeaad394` | `itil` |

- Role sys_ids: `uibm_y10a_viewer` = `37f77cfe69e141bca1d543377688126c`, `x_906694_uibm_y10.viewer` = `b74b4101bb2d46a982acf676985cb4e3`, `itil` = `282bf1fac6112285017366cb5f867469`.
- For each user: `POST /api/now/ui/impersonate/<user sys_id>` with the header `X-UserToken: window.g_ck`, from a page in the tester's own Chrome tab. Each call answered 201 with the right `impersonatedUser`. Then the page was opened and a screenshot was taken (the text is in shadow DOM).
- "Access Denied" means: tab title "Access Denied | <experience> | ServiceNow", a lock picture, and the text "Security constraints prevent access to requested page".
- The "Work your way" tour dialog showed for most users on their second page. It was closed with its X. It is not part of the test page.

## Results

| User | Page | Expected | Seen | Result |
|---|---|---|---|---|
| `uibm.y10a.viewer` | T10/A `/now/uibm-y10/home` | "Viewer view" | "Viewer view" | PASS |
| `uibm.y10a.viewer` | T10/C `/x/906694/uibm-y10/home` | Access Denied (wrong role) | Access Denied | PASS |
| `uibm.y10a.viewer` | T12 Global `/now/uibm-y12g/home` | Access Denied (no `itil`) | Access Denied | PASS |
| `uibm.y10a.viewer` | T12 Named `/now/uibm-y12b/home` | Access Denied | Access Denied | PASS |
| `uibm.y10a.viewer` | T12 Scoped `/x/906694/uibm-y12a/home` | Access Denied | Access Denied | PASS |
| `uibm.y10a.viewer` | T12 Fluent `/x/906694/uibm-y12/home` | Access Denied | Access Denied | PASS |
| `uibm.y10a.agent` | T10/A | "Agent view" | "Agent view" | PASS |
| `uibm.y10a.agent` | T10/C | Access Denied (wrong role) | Access Denied (tab title, lock page after the tour was closed) | PASS |
| `uibm.y10c.viewer` | T10/C | "Viewer view" | "Viewer view" | PASS |
| `uibm.y10c.viewer` | T10/A | Access Denied (wrong role) | Access Denied | PASS |
| `uibm.y10c.agent` | T10/C | "Agent view" | "Agent view" (seen behind the tour dialog) | PASS |
| `uibm.y.itil` | T10/A | Access Denied | Access Denied | PASS |
| `uibm.y.itil` | T10/C | Access Denied | Access Denied | PASS |
| `uibm.y.itil` | T12 Global | "Scope test Y12" | "Scope test Y12", button "Say hello" | PASS |
| `uibm.y.itil` | T12 Named | "Scope test Y12" | "Scope test Y12", button "Show message" | PASS |
| `uibm.y.itil` | T12 Scoped | "Scope test Y12" | "Scope test Y12", button "Say hello" | PASS |
| `uibm.y.itil` | T12 Fluent | "Scope test Y12" | "Scope test Y12", button "Say Hello" (outlined) | PASS |

Summary by test:
- **T10/A: N PASS.** Viewer sees "Viewer view", agent sees "Agent view", itil-only gets Access Denied. A path C user gets Access Denied.
- **T10/C: N PASS.** Viewer sees "Viewer view", agent sees "Agent view", itil-only gets Access Denied. A path A user gets Access Denied. The route ACL uses this app's own role (not the T10/A role, as in v1.0), so T10/C is a full PASS this time.
- **T12 (all four): N PASS.** The itil-only user opens each page and sees "Scope test Y12" with its button. A viewer with no `itil` gets Access Denied on each page. The answer guesses marked "partly tested" for the run-time refusal are now tested.

## Back to admin
At the end the session impersonated admin again (`6816f79cc0a8016401c5a33be04be441`; answer 201). A classic page then showed `g_user.userName` = `admin` and `g_user.userID` = `6816f79cc0a8016401c5a33be04be441`. The tester's tab was closed.

## Records left on the instance
The five users above and their seven `sys_user_has_role` rows. They have no password. No incident was read or changed. The session's application and update set were not changed.
