# Prompt v1.10, round 2: N checks by impersonation (T3, T4, T9, T10, T12, T13, T14)

Run 2026-12-25, about 09:03 to 09:12 Denver, on dev435256 (UI Builder 30.1.12). This step ran alone, after all other testers were done.

**Result: PASS.** All 32 checks gave the expected result. Nothing failed.

## How
- The admin session was already open in Chrome. No password was typed or set.
- No `uibm.l*` user existed before. I made five users with no password, through the Table API (`sys_user`, then `sys_user_has_role`):

| User | sys_id | Roles given |
|---|---|---|
| `uibm.l10a.viewer` | `f8940bf683515f50d6401665eeaad396` | `uibm_l10a_viewer` |
| `uibm.l10a.agent` | `81948bf683515f50d6401665eeaad3c6` | `uibm_l10a_viewer`, `itil` |
| `uibm.l10c.viewer` | `a194cbf683515f50d6401665eeaad3ba` | `x_906694_uibm_l10.viewer` |
| `uibm.l10c.agent` | `6194cbf683515f50d6401665eeaad3c6` | `x_906694_uibm_l10.viewer`, `itil` |
| `uibm.l.itil` | `ca940ff683515f50d6401665eeaad3be` | `itil` |

- For each user: `POST /api/now/ui/impersonate/<user sys_id>` with header `X-UserToken: window.g_ck` (answer 201), open the page, wait 6 to 9 seconds, take a screenshot. `/api/now/ui/user/current_user` proved the user on every T10 and T12 page, on both T9 pages with `itil`, and on the other pages at least once per test, except T3 detail and T14 About (same session, no change of user between). The T9 page with the 403 line has no token, so there the user was proved on the pages just before and just after.
- Each user saw the "Work your way" tour dialog of the platform on an early page. It is not part of the test pages. For `uibm.l.itil` it covered T10/C; I loaded that page again and saw the lock page.
- "Access Denied" below means: tab title "Access Denied | <experience> | ServiceNow" and a lock picture with "Security constraints prevent access to requested page".

## T10 and T12

| User | Page | Expected | Seen | Result |
|---|---|---|---|---|
| `uibm.l10a.viewer` | T10/A `/now/uibm-l10/home` | "Viewer view" | "Viewer view" | PASS |
| `uibm.l10a.agent` | T10/A `/now/uibm-l10/home` | "Agent view" | "Agent view" | PASS |
| `uibm.l.itil` | T10/A `/now/uibm-l10/home` | Access Denied | Access Denied | PASS |
| `uibm.l10c.viewer` | T10/C `/x/906694/uibm-l10/home` | "Viewer view" | "Viewer view" | PASS |
| `uibm.l10c.agent` | T10/C `/x/906694/uibm-l10/home` | "Agent view" | "Agent view" | PASS |
| `uibm.l.itil` | T10/C `/x/906694/uibm-l10/home` | Access Denied | Access Denied | PASS |
| `uibm.l10a.viewer` | T10/C `/x/906694/uibm-l10/home` | Access Denied (role of the other path) | Access Denied | PASS |
| `uibm.l10c.viewer` | T10/A `/now/uibm-l10/home` | Access Denied (role of the other path) | Access Denied | PASS |
| `uibm.l.itil` | T12 Global `/now/uibm-l12g/home` | "Scope test L12" | "Scope test L12", button "Show message" | PASS |
| `uibm.l.itil` | T12 Named `/now/uibm-l12b/home` | "Scope test L12" | the same | PASS |
| `uibm.l.itil` | T12 Scoped `/x/906694/uibm-l12a/home` | "Scope test L12" | the same | PASS |
| `uibm.l.itil` | T12 Fluent `/x/906694/uibm-l12/home` | "Scope test L12" | the same | PASS |
| `uibm.l10c.viewer` (no `itil`) | T12 Global `/now/uibm-l12g/home` | Access Denied | Access Denied | PASS |
| `uibm.l10c.viewer` (no `itil`) | T12 Named `/now/uibm-l12b/home` | Access Denied | Access Denied | PASS |
| `uibm.l10c.viewer` (no `itil`) | T12 Scoped `/x/906694/uibm-l12a/home` | Access Denied | Access Denied | PASS |
| `uibm.l10c.viewer` (no `itil`) | T12 Fluent `/x/906694/uibm-l12/home` | Access Denied | Access Denied | PASS |

## T9

| User | Page | Expected | Seen | Result |
|---|---|---|---|---|
| `uibm.l.itil` | T9/A `/now/uibm-l9/home` | page opens | "Themed page", green button, dark header bar | PASS |
| `uibm.l.itil` | T9/C `/x/906694/uibm-l9/home` | page opens | the same | PASS |
| `uibm.l10c.viewer` (no `itil`) | T9/A `/now/uibm-l9/home` | one red 403 line | empty page with the red line "403: You do not have permissions to access this page.", tab title "UIBM L9 Themed, ServiceNow" (with a bar between the two names) | PASS |
| `uibm.l10c.viewer` (no `itil`) | T9/C `/x/906694/uibm-l9/home` | one red 403 line | the same | PASS |

T9 uses the Portal App Shell; T10 and T12 use the Workspace App Shell (read from `sys_ux_page_registry`). This fits the two kinds of refusal.

## T3/A and T4, as `uibm.l.itil`

| Page | Check | Seen | Result |
|---|---|---|---|
| T3/A `/now/uibm-l3/home` | the list shows | "Newest active incidents" with cards, INC0010856 first | PASS |
| T3/A | a card opens the detail | third card: "Incident INC0010854", "Short description UIBM L4 A new text", "State New" | PASS |
| T4/A `/now/uibm-l4/home` | one Save, one incident | green "Incident INC0010857 was created."; one row "UIBM L4 A itil user", made by `uibm.l.itil` | PASS |
| T4/A | text, Tab, back in the field, Cmd+A and Backspace, Save | red "Type a short description, then press Save."; no new incident | PASS |
| T4/C `/x/906694/uibm-l4/home` | one Save, one incident | green "Incident INC0010858 was created."; one row "UIBM L4 C itil user", made by `uibm.l.itil` | PASS |
| T4/C | the same delete steps | the same red message; no new incident | PASS |

A read with now-sdk at the end shows that these two are the only incidents made on the instance after 09:00.

## The small games, as `uibm.l.itil`

One whole game of 30 seconds on each page, with real clicks.

| Page | Check | Seen | Result |
|---|---|---|---|
| T13/C2 `/x/906694/uibm-l22/game` | whole game, end window | 4 hits; page "Points: 4", window "Your points: 4" | PASS |
| T13/C2 | saved score | 1 row (`5ef583fa83515f50d6401665eeaad30d`), 4 points, player `uibm.l.itil`, 09:10:11 | PASS |
| T13/C2 `/scores` | the new score shows | 5, 4, 4, 3, 3; the third line is "UIBM uibm.l.itil 4" | PASS |
| T13/C2 `/scores` | bar chart | two bars: System Administrator (about 19, table has 19 rows) and UIBM uibm.l.itil (1) | PASS, with the storage error caught |
| T14/A2 `/now/uibm-l23/about` | opens | "How to play" and five rules | PASS |
| T14/A2 `/now/uibm-l23/game` | opens and plays | 2 hits; page "Points: 2", window "Your points: 2" | PASS |

- **The chart was seen only with help.** On the fresh load of Scores I wrapped `Storage.prototype.setItem` in a try/catch, in that page only, 0.8 seconds after the load began. It caught 8 `QuotaExceededError` (the page storage of this host is full in this Chrome). The storage was not cleared. The chart without this help was not tried in this step.
- **Rights for the chart.** The listed `/api/` requests of Scores all gave 200 or 201, also `/api/now/analytics/data/multivisdata`. The app has an active `report_view` ACL on its table. A table without this ACL was not tested.

## Notes
1. The wrong text of round 1 is gone: both T9 answers now promise the 403 line, word for word as the page shows it. The T10 and T12 answers promise "Access Denied", and that is what shows there.
2. The lines of the score list are close together, as the T13/C2 tester already wrote.
3. At the end I impersonated admin (`6816f79cc0a8016401c5a33be04be441`) again. `/api/now/ui/user/current_user` returned 200 and `admin`. The application (Global) and the update set (Default [Global]) are the same as before. Then I closed my own tab.

## Not run
- The T12 button; T3/C; T13/C2 and T14/A2 as a user without `itil`; the other steps of the strict T4 check as `uibm.l.itil`; the chart without the try/catch; a phone width.

## Records left on the instance
The five users above, their seven given roles (plus the roles that `itil` brings), incidents INC0010857 and INC0010858, and one row in `x_906694_uibm_l22_score` (20 rows now). No page record was changed. Nothing was deleted.
