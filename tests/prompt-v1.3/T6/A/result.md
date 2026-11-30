# T6 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked for T6.)

Tester run 2026-11-30, about 00:30 to 00:39 Denver. dev435256, UI Builder 30.1.12, admin. The answer was followed exactly. No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload by `/upload.do?...&sysparm_target=sys_remote_update_set`. Preview "Succeeded in 1 Second", Collisions 0, Total 14, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set `a1df98be83b81b10d6401665eeaad34c` complete, 14 `sys_update_xml` rows, `sys_update_set_log` 16 rows, all Info. |
| Q | PASS | `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `25f5305d...`: active true, admin_overrides true, decision_type allow. |
| R | PASS | See below. 181 = live 181; the data call runs only after the first Details click. |
| B | PASS (note) | Both editor URLs open with no repair prompt. Note: the first open of the sub-page URL stayed on "Loading..." for more than 60 s; a reload opened it in under 30 s. |
| S | not run | No natural change for this test. |
| N | n/a | T6 has no negative case. |

## Pre-flight (all as the answer expects)
- `sys_scope` `sn_ui_builder` version `30.1.12`.
- `itil` = `282bf1fac6112285017366cb5f867469` (no rebuild needed).
- `sys_ux_page_registry` path `uibm-w6`: empty. `sys_ux_app_config` "UIBM W6 Tabs": empty. `sys_security_acl` `now.uibm-w6.*`: empty.

## R (run time) in detail
- `/now/uibm-w6/home`: tabs "Overview" and "Details" show. Overview is selected and shows the heading "Overview text" (getBoundingClientRect 1512 x 30).
- Before the click: the network list after a fresh page load has `graphql`, `ui/presence`, `ui/history` and other shell calls, but **no** `/api/now/v1/batch` call. There is no "Active incidents" heading in the DOM.
- Click on "Details": one `/api/now/v1/batch` call starts about 0.17 s after the click (transfer size about 6.2 KB). The heading "Active incidents: 181" shows. Live count by `/api/now/stats/incident?sysparm_query=active=true&sysparm_count=true`: **181**. Equal.
- Note: in a screenshot about 4 s after the click the heading read "Active incidents:" with no number yet, because the batch call was still pending (the instance was slow, many testers at once). A few seconds later it read "Active incidents: 181". The answer's "after about 0.25 s" is the mount time, not the time to the number.
- Back to Overview: "Overview text" shows (height 30), the count heading has height 0. Details again: "Active incidents: 181" shows, and **no** new `/api/now/` call. The look-up does not run again.
- No console error.

**True count?** Yes, up to 1000. The page shows `results.length` of "Look up multiple records" with `limit` "1000" and `returnFields` "sys_id". 181 is above 10 and above the default page size (100), and it equals the live count.
**Load only when Details is clicked?** Yes. No batch call before the click; one batch call after the first click; none after the second.

## B (editor, read-only, no Save)
- Home: `/now/builder/ui/edit/experience/e238217992fa4fc9be2f16bb30d75e2b/a1814c2f36e74d05ae63f19e0d3e12da/6e1be9941d534a5daa266d7a233fa9c5`. Opens with no repair prompt. Tree: Body > Tabs 1 > Container 1 > Heading 1, Container 2 > Viewport 1. No extra group node. Save is greyed out. Only the "Did you know?" tip shows.
- Sub-page (with the `/params/is-headless-viewport/...` suffix as the answer gives it): opens as "Sub-page" with "Back to UIBM W6 Tabs". Tree: Body > Heading 1; data resource Look Up Records 1. Canvas shows "Active incidents: 187" (other testers made more incidents meanwhile). No repair prompt. First open hung on "Loading..." for over 60 s; the reload opened it.

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| `limit` raised from 100 to "1000" | Works: 181 rows counted (above 100). |
| `returnFields` = "sys_id" only | Works. The batch response is about 6.2 KB for 181 rows (v1.2 with the template fields: about 26.5 KB for 166 rows). |
| Load fired on `MACROPONENT_READY` still loads only when the tab opens | Confirmed again (no batch call before the click). |
| Sub-page mounts "about 0.25 s" after the click | The call starts about 0.17 s after the click; the number shows when the call ends (some seconds on a busy instance). |
| Impersonation access check | Not run (testers do not impersonate; the final N step does this). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | Small: the run-time check says the number shows "after about 0.25 s". That is the mount time. On a busy instance the heading shows "Active incidents:" with no number for some seconds while the batch call runs. The check could say "wait for the number". | 14.1 CHECKS_AFTER_APPLY, CMP-018 |
| 2 | Small: the answer's ACL check says "about 1 minute after the commit". The values were already right at once. Not wrong, only slow. | 14.1 |

## Other notes
- The retrieved set "Loaded" field showed 2026-11-29 23:20:37 (instance display time), which is the time in the XML file from `to_update_set.py`, not the upload time. The local set was made at 00:32:55 Denver.
- The session's current application and update set were not changed (header showed "Global" and "Default [Global]" before and after).

## Records left on the instance
14 rows of `records.json` (ids as written). Retrieved set `7c2c4212fa1b5b02c55dd7ad433c5472`, local set `a1df98be83b81b10d6401665eeaad34c`. No incident was written. Added `readback/` in this folder.
