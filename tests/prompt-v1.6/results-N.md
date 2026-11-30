# N checks by impersonation, prompt v1.6 (run 2026-11-30)

**Result: all 15 checks PASS. T10/A, T10/C and all four T12 runs pass N.**

Run 2026-11-30, about 12:00 to 12:11 Denver time. Instance dev435256, UI Builder 30.1.12. I worked alone in my own Chrome tab, and I was signed in as admin. I did not type or set a password.

## Method

The same method as "N and variant checks, run 2026-11-29 by impersonation" in `tests/prompt-v1/results-T10-T12.md`.

1. As admin, I made five users with no password (`sys_user`, active), and gave them roles (`sys_user_has_role`) by the REST Table API.
2. I changed user with `POST /api/now/ui/impersonate/<user sys_id>` and the header `X-UserToken: window.g_ck`, from a page in my own tab. Every call answered 201.
3. I opened each page and took a screenshot. The page text is in the shadow DOM, so I read the screenshots. I also read the tab title.
4. On the first page of each new user, the "Work your way" tour dialog showed. I closed it before I read the page.

"Access Denied" here means: the tab title starts with "Access Denied |", and the page shows the lock picture with the text "Security constraints prevent access to requested page".

## Test users

| User | sys_id | Roles |
|---|---|---|
| `uibm.m10a.viewer` | `873fb2be83f09b10d6401665eeaad3fb` | `uibm_m10a_viewer` |
| `uibm.m10a.agent` | `4f3f7afe83f09b10d6401665eeaad32f` | `uibm_m10a_viewer` + `itil` |
| `uibm.m10c.viewer` | `eb3fbafe83f09b10d6401665eeaad309` | `x_906694_uibm_m10.viewer` (the T10/C role) |
| `uibm.m10c.agent` | `6f3fbafe83f09b10d6401665eeaad320` | `x_906694_uibm_m10.viewer` + `itil` |
| `uibm.m.itil` | `b33fbafe83f09b10d6401665eeaad3c1` | `itil` |

Role sys_ids: `uibm_m10a_viewer` `465d4cbd45a9451c9160826ae1a9c816`, `x_906694_uibm_m10.viewer` `3761bd9d0f7f4632ae2b1dca67b0040a`, `itil` `282bf1fac6112285017366cb5f867469`.

## Results

| User | Page | Expected | Seen | Result |
|---|---|---|---|---|
| `uibm.m10a.viewer` | T10/A `/now/uibm-m10/home` | "Viewer view" | "Viewer view" | PASS |
| `uibm.m10a.agent` | T10/A `/now/uibm-m10/home` | "Agent view" | "Agent view" | PASS |
| `uibm.m.itil` | T10/A `/now/uibm-m10/home` | Access Denied | Access Denied | PASS |
| `uibm.m10a.viewer` | T10/C `/x/906694/uibm-m10/home` | Access Denied (other path's role) | Access Denied | PASS |
| `uibm.m10c.viewer` | T10/C `/x/906694/uibm-m10/home` | "Viewer view" | "Viewer view" | PASS |
| `uibm.m10c.agent` | T10/C `/x/906694/uibm-m10/home` | "Agent view" | "Agent view" | PASS |
| `uibm.m.itil` | T10/C `/x/906694/uibm-m10/home` | Access Denied | Access Denied | PASS |
| `uibm.m.itil` | T12 Global `/now/uibm-m12g/home` | "Scope test M12" | "Scope test M12" + button "Say hello" | PASS |
| `uibm.m.itil` | T12 Named `/now/uibm-m12b/home` | "Scope test M12" | "Scope test M12" + button "Show message" | PASS |
| `uibm.m.itil` | T12 Scoped `/x/906694/uibm-m12a/home` | "Scope test M12" | "Scope test M12" + button "Say hello" | PASS |
| `uibm.m.itil` | T12 Fluent `/x/906694/uibm-m12/home` | "Scope test M12" | "Scope test M12" + button "Show message" | PASS |
| `uibm.m10a.viewer` (no `itil`) | T12 Global `/now/uibm-m12g/home` | Access Denied | Access Denied | PASS |
| `uibm.m10a.viewer` (no `itil`) | T12 Named `/now/uibm-m12b/home` | Access Denied | Access Denied | PASS |
| `uibm.m10a.viewer` (no `itil`) | T12 Scoped `/x/906694/uibm-m12a/home` | Access Denied | Access Denied | PASS |
| `uibm.m10a.viewer` (no `itil`) | T12 Fluent `/x/906694/uibm-m12/home` | Access Denied | Access Denied | PASS |

That is 15 rows. The row "`uibm.m10a.viewer` on T10/C" is an extra cross-check (a user with only the path A role).

Not seen: `uibm.m10c.viewer` on the T10/A page. The tour dialog covered the page, and I did not read the tab title before I moved on. This check was not in the task, so it does not change the result.

## T10 tests

- T10/A: viewer, agent and itil-only all give the page or the denial the answer said. N PASS.
- T10/C: the same. Its own role `x_906694_uibm_m10.viewer` controls the page, not the T10/A role. N PASS.

## T12 tests

All four pages open for an `itil` user and are refused for a user without `itil`. N PASS on Global, Named, Scoped and Fluent.

## End of run

- At the end I impersonated admin again (`6816f79cc0a8016401c5a33be04be441`). The current user API then said `admin`, sys_id `6816f79cc0a8016401c5a33be04be441`. The session is admin.
- I closed my tab.

## Records left on the instance

The five users above and their seven `sys_user_has_role` rows (`473f7afe83f09b10d6401665eeaad328`, `8f3f7afe83f09b10d6401665eeaad333`, `873f7afe83f09b10d6401665eeaad33a`, `2f3fbafe83f09b10d6401665eeaad30d`, `af3fbafe83f09b10d6401665eeaad324`, `a73fbafe83f09b10d6401665eeaad32b`, `f33fbafe83f09b10d6401665eeaad3c5`). No password was set. No incident was read or changed. No test page was changed.
