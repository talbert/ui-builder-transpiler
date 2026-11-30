# T10 path A (update set XML), result, prompt v1.6

**Status: PASS (admin checks I, Q, R, B). S not run. N waits for the impersonation step.**

Tester run 2026-11-30, about 11:46 to 11:54 Denver. dev435256, UI Builder 30.1.12, admin. Upload, Preview, Commit in Chrome (own tab, closed at the end). No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload of `uibm_m10_restricted.xml`: retrieved set "UIBM M10 Restricted" `151c2eacb5551d0ebfdec790eb67ce7c`. Preview: "Succeeded", Collisions 0, Total 15, 0 rows in `sys_update_preview_problem`. First Commit (about 11:48) failed with the platform message "Another update operation is being performed: Committing update set: UIBM M7 Workspace. Try again when it is completed." (another tester). After that commit ended, Commit again: Committed. Local set `acaab6f683b09b10d6401665eeaad335` "complete". `sys_update_set_log`: 17 rows, all Info (15 + start and end, as the answer said). `sys_update_xml` of the local set: 15 rows. |
| Q | PASS | `verify_readback.py records.json readback --alias pdi` (after the 12 commands of `readback_commands.txt`): 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | `/now/uibm-m10/home` as admin: heading **"Agent view"** (H1, 1512x30 at y 52, found by `getBoundingClientRect` in the shadow DOM; also seen in a screenshot). Tab title "UIBM M10 Restricted Home \| UIBM M10 Restricted \| ServiceNow". No console error. This is the heading the answer says admin gets. |
| B | PASS | Default variant `/now/builder/ui/edit/experience/a5ff3ed892b04ac0a7ed86c55b791356/282c52220b244659952cab44a77b96c8/a172e13937884d759a3834723b8a4bbd`: opens, no repair prompt, tree Body > Heading 1, page picker lists "UIBM M10 Restricted Home (2)" with "...Home Agent" and "...Home default". Agent variant `.../4dcd3b3cff0544f4b1708d9e68a8844d`: canvas iframe holds H1 "Agent view", same tree; Settings view of the variant: order 100, active, Audiences "UIBM M10 Agents", order 0, scope Global, active. Save not pressed. |
| S | not run | No natural change for this test. |
| N | not run here | Left for the impersonation step. |

## Pre-flight (answer step 0, read-only, 11:46), all as expected
| Check | Result |
|---|---|
| Path `uibm-m10` free | no row |
| Role `uibm_m10a_viewer` free | no row |
| `itil` exists | `282bf1fac6112285017366cb5f867469` |
| Audience "UIBM M10 Agents" free | no row |
| App config "UIBM M10 Restricted" free in Global | no row |
| UI Builder version | `30.1.12` |

## Q details (the rows the task asks for)
- Role row `sys_user_role` `465d4cbd45a9451c9160826ae1a9c816`: name `uibm_m10a_viewer`, scope `global`. Stored as written.
- Route ACL `sys_security_acl` `b6143a041d1f4c3d819a64ddb1bec210`: name `now.uibm-m10.*`, type `ux_route` (`b9eb8a1b873303002941b53046cb1234`), operation `read`, active, admin_overrides true, decision_type allow, scope `global`.
- Role binding `sys_security_acl_role` `10f23c27a4e94c2eb02c55b155065a6d`: `sys_user_role` = `465d4cbd45a9451c9160826ae1a9c816` (the new role). One row.
- Variants `sys_ux_screen` of screen type `1a03df891a984a7086966f0b0165cdda`: `4dcd3b3cff0544f4b1708d9e68a8844d` "UIBM M10 Restricted Home Agent" order 100, and `a172e13937884d759a3834723b8a4bbd` "UIBM M10 Restricted Home default" order 200; both active, no `screen_condition`.
- Audience `sys_ux_applicability` `bdc22fb94fa8432491465f989aac3cc9`: name "UIBM M10 Agents", `role_names` `itil`, `api_name` `global.UIBM M10 Agents`, active.
- Audience link `sys_ux_applicability_m2m_screen` `cd032d73fdb9440b89c407dd937739d7`: audience `bdc22fb9...` to screen `4dcd3b3c...`, order 0, active.

The answer checks the route ACL rows (`sys_security_acl` + `sys_security_acl_role`, check 4) and says not to judge access by the UI Builder Roles field (ACC-014!). Good.

Manifest: the answer names `uibm_m10_restricted.manifest.json` "from the tool's `manifest:` line". The file in the folder has that name. A tester re-run of `to_update_set.py` into the scratchpad printed `manifest: .../uibm_m10_restricted.manifest.json`, the same name. Good.

Alias: every `now-sdk` command in `answer.md` and in `readback_commands.txt` has `-a pdi` (12 of 12 in the file). No placeholder, no invented alias. No file names the default alias.

## For the N step
| Item | Value |
|---|---|
| Role | `uibm_m10a_viewer` (`465d4cbd45a9451c9160826ae1a9c816`) |
| Page URL | `https://dev435256.service-now.com/now/uibm-m10/home` |
| User with only `uibm_m10a_viewer` | "Viewer view" |
| User with `uibm_m10a_viewer` + `itil` | "Agent view" |
| User with only `itil` | "Access Denied" (tab title), "Security constraints prevent access to requested page" |
| User with only the path C role | "Access Denied" |
| admin | "Agent view" (seen) |

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| `sys_ux_applicability_m2m_screen` with only `active`, `applicability`, `order`, `screen` | Imported clean, read back as written, editor shows the audience on the Agent variant. Works. |
| Update set `type` of the m2m row = the table name (no label in the tool) | No preview problem, no log error. Works. |
| Role row in the PV1-T10 form | Imported clean, stored as written. |
| Admin gets "Agent view" | Seen at run time. |

## Hand fixes
None.

## Prompt problems found
None new in this run. The answer was easy to follow. Small notes:
- The answer does not say that a Commit can fail with "Another update operation is being performed" when someone else commits at the same time, and that a retry after that commit ends is safe (Section 14.2, apply steps). Shared instances only.
- Open from earlier runs: no template row for `sys_ux_applicability_m2m_screen` (3.10, 11.3, P83); the answer says so itself.

## Records left on the instance
The 15 rows of `records.json` (ids as written), retrieved set `151c2eacb5551d0ebfdec790eb67ce7c`, local set `acaab6f683b09b10d6401665eeaad335`. No incident read or changed. No user made. The session's application (Global) and update set (Default [Global]) were not changed. Added `readback/` in this folder.
