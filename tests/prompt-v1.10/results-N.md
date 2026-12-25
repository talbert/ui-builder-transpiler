# Prompt v1.10, N checks by impersonation (T3, T4, T9, T10, T12, T13)

Run from 2026-12-24, about 23:54, to 2026-12-25, 00:02 Denver, on dev435256 (UI Builder 30.1.12). This step ran alone, after all other testers were done.

**Result: PASS.** All 30 checks gave the expected access and data. One wrong text was found: the T9 answers promise the words "Access Denied", but the page shows another message (see Notes).

This step tests access only. It does not change the other results of the round: T4 stays PARTIAL (deleted text is still saved) and T13/C2 stays PARTIAL (the end window can show old points after Play again). These two faults were not tested again here.

## How
- The admin session was already open in Chrome. No password was typed or set.
- No `uibm.k*` user existed before. I made five users with no password, through the Table API (`sys_user`, then `sys_user_has_role`):

| User | sys_id | Roles given |
|---|---|---|
| `uibm.k10a.viewer` | `a2c6c5fa83dddb50d6401665eeaad3f7` | `uibm_k10a_viewer` |
| `uibm.k10a.agent` | `72c689fa83dddb50d6401665eeaad315` | `uibm_k10a_viewer`, `itil` |
| `uibm.k10c.viewer` | `9fc689fa83dddb50d6401665eeaad301` | `x_906694_uibm_k10.viewer` |
| `uibm.k10c.agent` | `e7c6c9fa83dddb50d6401665eeaad33b` | `x_906694_uibm_k10.viewer`, `itil` |
| `uibm.k.itil` | `33c60dfa83dddb50d6401665eeaad334` | `itil` |

- For each user: `POST /api/now/ui/impersonate/<user sys_id>` with header `X-UserToken: window.g_ck` (answer 201), open the page, wait 5 to 8 seconds, take a screenshot. The "seen" column comes from the screenshots. `/api/now/ui/user/current_user` proved each user on at least one page.
- Each user saw the "Work your way" tour dialog of the platform on the first page. It is not part of the test pages.
- "Access Denied" below means: tab title "Access Denied | <experience> | ServiceNow" and a lock picture with "Security constraints prevent access to requested page".

## T10 and T12

| User | Page | Expected | Seen | Result |
|---|---|---|---|---|
| `uibm.k10a.viewer` | T10/A `/now/uibm-k10/home` | "Viewer view" | "Viewer view" | PASS |
| `uibm.k10a.agent` | T10/A `/now/uibm-k10/home` | "Agent view" | "Agent view" | PASS |
| `uibm.k.itil` | T10/A `/now/uibm-k10/home` | Access Denied | Access Denied | PASS |
| `uibm.k10c.viewer` | T10/C `/x/906694/uibm-k10/home` | "Viewer view" | "Viewer view" | PASS |
| `uibm.k10c.agent` | T10/C `/x/906694/uibm-k10/home` | "Agent view" | "Agent view" | PASS |
| `uibm.k.itil` | T10/C `/x/906694/uibm-k10/home` | Access Denied | Access Denied | PASS |
| `uibm.k10a.viewer` (extra) | T10/C `/x/906694/uibm-k10/home` | Access Denied (role of the other path) | Access Denied | PASS |
| `uibm.k10c.viewer` (extra, new) | T10/A `/now/uibm-k10/home` | Access Denied (role of the other path) | Access Denied | PASS |
| `uibm.k.itil` | T12 Global `/now/uibm-k12g/home` | "Scope test K12" | "Scope test K12", button "Show message" | PASS |
| `uibm.k.itil` | T12 Named `/now/uibm-k12b/home` | "Scope test K12" | "Scope test K12", button "Show message" | PASS |
| `uibm.k.itil` | T12 Scoped `/x/906694/uibm-k12a/home` | "Scope test K12" | "Scope test K12", button "Show message" | PASS |
| `uibm.k.itil` | T12 Fluent `/x/906694/uibm-k12/home` | "Scope test K12" | "Scope test K12", button "Show message" | PASS |
| `uibm.k10c.viewer` (no `itil`) | T12 Global `/now/uibm-k12g/home` | Access Denied | Access Denied | PASS |
| `uibm.k10c.viewer` (no `itil`) | T12 Named `/now/uibm-k12b/home` | Access Denied | Access Denied | PASS |
| `uibm.k10c.viewer` (no `itil`) | T12 Scoped `/x/906694/uibm-k12a/home` | Access Denied | Access Denied | PASS |
| `uibm.k10c.viewer` (no `itil`) | T12 Fluent `/x/906694/uibm-k12/home` | Access Denied | Access Denied | PASS |

The T12 button was not pressed as `uibm.k.itil`.

## T9

| User | Page | Expected | Seen | Result |
|---|---|---|---|---|
| `uibm.k.itil` | T9/A `/now/uibm-k9/home` | page opens | "Themed page", green button, dark header bar | PASS |
| `uibm.k.itil` | T9/C `/x/906694/uibm-k9/home` | page opens | the same | PASS |
| `uibm.k10c.viewer` (no `itil`) | T9/A `/now/uibm-k9/home` | no access | empty page with "403: You do not have permissions to access this page." | PASS (note 1) |
| `uibm.k10c.viewer` (no `itil`) | T9/C `/x/906694/uibm-k9/home` | no access | the same | PASS (note 1) |

## T3/A and T4, as `uibm.k.itil`

| Page | Check | Seen | Result |
|---|---|---|---|
| T3/A `/now/uibm-k3/home` | the list shows | "Newest active incidents" with cards, INC0010843 first | PASS |
| T3/A | a card opens the detail | INC0010841: "Incident INC0010841", "Short description: UIBM K4 C first", "State: New" | PASS |
| T4/A `/now/uibm-k4/home` | Save makes one incident, message with the number | "Incident INC0010844 was created."; one row "UIBM K4 A itil user", made by `uibm.k.itil` | PASS |
| T4/C `/x/906694/uibm-k4/home` | the same | "Incident INC0010845 was created."; one row "UIBM K4 C itil user", made by `uibm.k.itil` | PASS |

## The small games, as `uibm.k.itil`

One whole game of 30 seconds on each page, with real clicks: 3 hits, 3 points.

| Check | T13/C `/x/906694/uibm-k20/` | T13/C2 `/x/906694/uibm-k22/` |
|---|---|---|
| End window | "Your points: 3", "Your score is saved." | "Your points: 3", "Your score is saved with your name." |
| One saved row, right player | PASS: 1 row, 3 points, player "UIBM uibm.k.itil" | PASS: 1 row, 3 points, player "UIBM uibm.k.itil" |
| Scores shows it | PASS: third of 3 rows | PASS: third of the five best |
| Bar chart for a user who is not an admin | PASS: System Administrator 2, UIBM uibm.k.itil 1 | PASS: System Administrator 10, UIBM uibm.k.itil 1 |

- **The chart needs no more rights than the two apps give.** On K20 the network list showed no refused request; the chart request `/api/now/analytics/data/multivisdata` gave 200. For K22 I did not read the network list, because the chart drew.
- Both apps have a `report_view` ACL for `itil` on their table. I did not test a table without this ACL, so it is still **not known if it is needed**.
- On each fresh load of Scores I wrapped `Storage.prototype.setItem` in a try/catch, in that page only, before the chart drew. It caught two `QuotaExceededError` each time (keys `GLOBAL` and `sn.polaris.<user>...`). The storage was not cleared. The chart without this help was not tried in this step.

## Notes
1. **Wrong text in the T9 answers.** Both say (step 8) that a user without `itil` sees "Access Denied". Seen: a red line "403: You do not have permissions to access this page." on an empty page, tab title "UIBM K9 Themed | ServiceNow". Likely cause: T9 uses the Portal App Shell; T10 and T12/C, which show the lock page, use the Workspace App Shell (read from `sys_ux_page_registry`). At fault: the prompt. Its access check (line 2522) and rule CHK-005 (line 6584, how to see a refusal) name only the lock page. They should also name the 403 line for a page in the Portal App Shell.
2. T4: the success message has a white box and no success color, as the tester saw.
3. Both end windows show a small scroll bar, as the testers saw.
4. At 00:01 I impersonated admin (`6816f79cc0a8016401c5a33be04be441`) again. `/api/now/ui/user/current_user` returned 200 and `admin`. The application (Global) and the update set (Default [Global]) are the same as before. Then I closed my own tab.

## Not run
- The faults of T4 and T13/C2 again; the T12 button; the pages T3/C and T13 as a user without `itil`; the chart on a table with no `report_view` ACL.

## Records left on the instance
The five users above, their seven given roles (plus the roles that `itil` brings), incidents INC0010844 and INC0010845, one row in `x_906694_uibm_k20_game` (3 rows now) and one row in `x_906694_uibm_k22_score` (11 rows now). No page record was changed. Nothing was deleted.
