# T7 path C (Fluent), result (prompt v1.3)

**Status: PASS.** No hand fix.

Tester run 2026-11-30, about 00:32 to 00:40 Denver. dev435256, UI Builder 30.1.12, now-sdk 4.14.3, alias `pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, `npx now-sdk build` ("Build completed successfully", no ERROR line), no `author_elective_update` folder, `check_page.py --copied aa3fa282…`: RESULT clean (53 notes, all stock forms of the `Workspace()` page). `npx now-sdk install -a pdi`: "Installation completed". Rollback context `7cef9cbe83b81b10d6401665eeaad31f`. |
| Q | PASS | `syslog` "Duplicate entry" in the last 15 minutes: none. `sys_metadata` in scope `6b9256b46f1e829bc5457da5fc321b9b`: 32 rows (= 32 files). `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02: the `itil` role row is bound by name to `282bf1fac6112285017366cb5f867469`, as the answer said). RESULT clean. |
| R | PASS | `/x/906694/uibm-w7/list`: the Lists tab shows category "UIBM W7 Incidents" > "UIBM W7 Active incidents" (188 rows, columns Number, Short description, Priority, State). Click on INC0010148 "UIBM W7 test 1" opened `/x/906694/uibm-w7/record/incident/5070ec76…` with the full incident form (Default view). No console error. |
| B | PASS | Editor URL from the answer opened the record page "Record Default" in about 30 s. No repair prompt. Banner: "Different application scope. The page is in UIBM W7 Fluent." with the button "Edit in original scope" (not pressed). Warnings badge: 2. Save not pressed. |
| S | not run | Path C. The editor banner is the one above. |
| N | not asked | Access by impersonation is left to the final N step (PLAN.md). |

## Pre-flight (all read-only, `now-sdk query -a pdi`)
| Check | Result |
|---|---|
| UI Builder version | 30.1.12 |
| Company code | 906694 |
| `itil` | one row, `282bf1fac6112285017366cb5f867469` |
| Path `uibm-w7` | free (no row) |
| Names "UIBM W7 Workspace", list menu, audience "UIBM W7 Agents" | free |
| Scope `x_906694_uibm_w7` | free |

Every pre-flight step was clear and easy.

## What I saw
- When the list page opened first, the **My Lists** tab was active and showed "UIBM T22 My List" (a personal list left by another test). I had to click **Lists** to see the list menu. This is normal workspace behavior (it opens the last used tab), not a fault of the output.
- The record page loads in 2 steps: first the header only, then after about 10 s the full form.

## The answer's untested guesses
| Guess | Outcome |
|---|---|
| `sys_ux_list` `hide_*` values written by the Fluent build (WSP-025) | read back as built; the list works with all normal controls |
| `wbApplicabilityConfigId` = app config (WSP-023) | works: the list shows for admin |
| no `api_name` written on the audience | the platform filled `api_name` = `x_906694_uibm_w7.UIBM W7 Agents`; no problem |

## Prompt problems found
None in this run.
- Minor (tester note, not the prompt): on this machine the default now-sdk alias is another instance. The answer always writes `-a <alias>`, so this was safe.

## Records left on the instance
App "UIBM W7 Fluent" `6b9256b46f1e829bc5457da5fc321b9b` (32 rows). Test incidents INC0010148 "UIBM W7 test 1" and INC0010149 "UIBM W7 test A" (both made by this tester through the Table API). Added: `install.log`, `../readback/`.
