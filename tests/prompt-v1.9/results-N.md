# Prompt v1.9, N checks by impersonation (T10 and T12)

Run on 2026-11-30, about 16:03 to 16:06 Denver, on dev435256 (UI Builder 30.1.12). This step ran alone, after all other testers were done.

**Result: PASS.** All 15 checks (14 asked for, plus 1 extra) gave the expected result. T10/A N: PASS. T10/C N: PASS. T12 N: PASS on all four paths.

## How
- The admin session was already open in Chrome. No password was typed or set.
- I made five users with no password, through the Table API (`sys_user`, then `sys_user_has_role`):

| User | sys_id | Roles |
|---|---|---|
| `uibm.h10a.viewer` | `4505f37a83fc9b10d6401665eeaad39f` | `uibm_h10a_viewer` |
| `uibm.h10a.agent` | `0105f37a83fc9b10d6401665eeaad3de` | `uibm_h10a_viewer`, `itil` |
| `uibm.h10c.viewer` | `5105377a83fc9b10d6401665eeaad3f6` | `x_906694_uibm_h10.viewer` (the T10/C role, `ca9723b3...`) |
| `uibm.h10c.agent` | `2d05777a83fc9b10d6401665eeaad300` | `x_906694_uibm_h10.viewer`, `itil` |
| `uibm.h.itil` | `6105777a83fc9b10d6401665eeaad3a1` | `itil` |

- For each user: `POST /api/now/ui/impersonate/<user sys_id>` with header `X-UserToken: window.g_ck` (answer 201), then open the page, wait 4 seconds and take a screenshot. The page text is in shadow DOM, so the "seen" column comes from the screenshots.
- Each user saw the "Work your way" tour dialog on the first page. I closed it. It is not part of the test page.
- "Access Denied" means: tab title "Access Denied | <experience> | ServiceNow", and a lock picture with the text "Security constraints prevent access to requested page".

## Results

| User | Page | Expected | Seen | Result |
|---|---|---|---|---|
| `uibm.h10a.viewer` | T10/A `/now/uibm-h10/home` | "Viewer view" | "Viewer view" | PASS |
| `uibm.h10a.agent` | T10/A `/now/uibm-h10/home` | "Agent view" | "Agent view" | PASS |
| `uibm.h.itil` | T10/A `/now/uibm-h10/home` | Access Denied | Access Denied | PASS |
| `uibm.h10c.viewer` | T10/C `/x/906694/uibm-h10/home` | "Viewer view" | "Viewer view" | PASS |
| `uibm.h10c.agent` | T10/C `/x/906694/uibm-h10/home` | "Agent view" | "Agent view" | PASS |
| `uibm.h.itil` | T10/C `/x/906694/uibm-h10/home` | Access Denied | Access Denied | PASS |
| `uibm.h10a.viewer` (extra check) | T10/C `/x/906694/uibm-h10/home` | Access Denied (the T10/A role must not open the T10/C page) | Access Denied | PASS |
| `uibm.h.itil` | T12 Global `/now/uibm-h12g/home` | "Scope test H12" | "Scope test H12" and button "Show message" | PASS |
| `uibm.h.itil` | T12 Named `/now/uibm-h12b/home` | "Scope test H12" | "Scope test H12" and button "Say hello" | PASS |
| `uibm.h.itil` | T12 Scoped `/x/906694/uibm-h12a/home` | "Scope test H12" | "Scope test H12" and button "Say hello" | PASS |
| `uibm.h.itil` | T12 Fluent `/x/906694/uibm-h12/home` | "Scope test H12" | "Scope test H12" and button "Show message" | PASS |
| `uibm.h10c.viewer` (no `itil`) | T12 Global `/now/uibm-h12g/home` | Access Denied | Access Denied | PASS |
| `uibm.h10c.viewer` (no `itil`) | T12 Named `/now/uibm-h12b/home` | Access Denied | Access Denied | PASS |
| `uibm.h10c.viewer` (no `itil`) | T12 Scoped `/x/906694/uibm-h12a/home` | Access Denied | Access Denied | PASS |
| `uibm.h10c.viewer` (no `itil`) | T12 Fluent `/x/906694/uibm-h12/home` | Access Denied | Access Denied | PASS |

Admin ("Agent view" on T10/A and T10/C) was already seen in the tester runs and is not repeated here.

## Notes
- The T10/C page shows the header title "UIBM H10 Restricted", the same as T10/A. Each page is still reached by its own role only (see the extra check). In v1 the T10/C role was the T10/A role (R13, R14). In v1.9 the T10/C app has its own role, so T10/C no longer stays PARTIAL for that reason.
- At 16:06 I impersonated admin (`6816f79cc0a8016401c5a33be04be441`) again. `/api/now/ui/user/current_user` returned `admin`, with no impersonation. Then I closed my tab.

## Records left on the instance
The five users above and their seven `sys_user_has_role` rows. No incident and no page record was changed.
