# T10 path A (update set XML), result, prompt v1.7

**Status: PASS (admin checks I, Q, R, B). S not run. N waits for the impersonation step.**

Tester run 2026-11-30, about 13:27 to 13:32 Denver. dev435256, UI Builder 30.1.12, admin. Upload, Preview, Commit in Chrome (own tab, closed at the end). No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload made retrieved set "UIBM N10 Restricted" `245850a705b08d2b4f45fa6c8e9b7264` (state loaded). Preview: "Succeeded", 15 inserted, 0 collisions, total 15, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second" (about 13:28). Local set `7461db3283f49b10d6401665eeaad311`, state complete, application Global. `sys_update_xml`: 15 rows. `sys_update_set_log`: 17 rows, all Info (15 + start + end, as the answer said). |
| Q | PASS | `verify_readback.py records.json readback --global --alias pdi` (after the 12 commands of `readback_global_pdi.txt`): 0 errors, 0 warnings, 0 notes, RESULT clean. See "Read-back method" below. |
| R | PASS | `/now/uibm-n10/home` as admin: heading **"Agent view"** (H1, 1512x30 at y 52 by `getBoundingClientRect`; also in a screenshot). Tab title "UIBM N10 Restricted Home \| UIBM N10 Restricted \| ServiceNow". No console error after a reload. This is the heading the answer says admin gets. |
| B | PASS | Default variant `/now/builder/ui/edit/experience/b652431bc09a449789af9c57f67921dd/b49109d3a148400286511152fc47aff7/201e5eca47bd4fa98ae5dd222a739197`: opens, no repair prompt, tree Body > Heading 1 (no extra group node), canvas "Viewer view", scope picker Global, Save off (nothing changed). Agent variant `.../417ddc5b41b242b4b1a929833e204054`: canvas "Agent view", same tree, no repair prompt. Save not pressed. Only the usual "Did you know? You can tailor for different form factors" tip shows (not clicked). |
| S | not run | No natural change for this test. |
| N | not run here | Left for the impersonation step. |

## Pre-flight (answer step 0, read-only, 13:27)
The tester read the seven list queries of step 0 in the signed-in browser session (same queries, Table API JSON form).

| Check | Result |
|---|---|
| 1. Path `uibm-n10` | one row, `a8869fb072114be39f2e7254698247d0`, scope `7199312a...` = the T10/C app (installed a few minutes before). A row under `/x/906694/` is no clash (ID-006!), as the answer says. |
| 2. Role `uibm_n10a_viewer` | no row (free) |
| 3. `itil` | one row `282bf1fac6112285017366cb5f867469` |
| 4. App config "UIBM N10 Restricted" in Global | no row |
| 5. Audience "UIBM N10 Agents" | one row, scope = the T10/C app: another scope, so no clash, as the answer says |
| 6. ACL `now.uibm-n10.*` | no row |
| 7. Version | `sn_ui_builder` 30.1.12 |

## Q details (the rows the task asks for)
- Role row `sys_user_role` `7626f70248a9463fbf61b6d0ae36cdac`: name `uibm_n10a_viewer`, Global. Stored as written.
- Route ACL `sys_security_acl` `87dfa534f3254be1bc5dfa258a6944d7`: name `now.uibm-n10.*`, type `ux_route`, operation `read`, active true, admin_overrides true, advanced false, decision_type allow, Global (read about 1 minute after the commit).
- Role binding `sys_security_acl_role` `b13a4f95ccd24e298df2a1c969d5c8db`: role `uibm_n10a_viewer` (`7626f702...`). One row.
- Variants (`sys_ux_screen`): `201e5eca47bd4fa98ae5dd222a739197` default, order 200, no audience; `417ddc5b41b242b4b1a929833e204054` agent, order 100. Same screen type and app config.
- Audience `sys_ux_applicability` `fd08a2bc53e04daf8e34c4539a6bf68c`: "UIBM N10 Agents", `role_names` `itil`, `roles` empty, `api_name` `global.UIBM N10 Agents`.
- Audience link `sys_ux_applicability_m2m_screen` `2326ef23e39944229bde188103ac11a4`: audience row to the agent screen, order 0, active.

The answer checks the route ACL rows (check 4: `sys_security_acl` and `sys_security_acl_role` by list URL) and says not to judge the ACL by the UI Builder Roles field (ACC-014!). Good.

Manifest: the answer names `uibm_n10_restricted.manifest.json`, and the file in the folder has that name. A re-run of `to_update_set.py` (into a scratch folder) printed "manifest: uibm_n10_restricted.manifest.json" and "15 rows". The name is right.

## Read-back method (the path A change in v1.7)
The answer gives the browser list URLs (`readback_urls.txt`, `<table>.do?JSONv2&sysparm_query=...`) as the default, and the global `now-sdk` commands (`readback_global_pdi.txt`) as the other way "only if `now-sdk --version` answers".
- The URL form works on the instance: all 12 URLs, opened in the signed-in session, gave the rows (`sys_ux_macroponent` 6279 bytes, `sys_ux_screen` 3339 bytes, and so on; `__status` success).
- The tester could not save the 12 pages as files: the browser tool cuts its output near 1000 characters and blocks base64 output. This is a limit of the test tool, not of the answer. A person with a browser can do "Save page as".
- A global `now-sdk` is on this Mac (4.14.2), so the tester used the answer's second way: `bash readback_global_pdi.txt`, then `verify_readback.py ... --global --alias pdi`: clean.
- `verify_readback.py --check-commands readback_global_pdi.txt readback_urls.txt`: clean (one note V11: the URL file holds no command, which is expected).

Alias: every `now-sdk` command in `answer.md` and `readback_global_pdi.txt` has `-a pdi` (12 of 12 in the file). No placeholder, no invented alias. No file names the default alias.

## For the N step
| Item | Value |
|---|---|
| Role | `uibm_n10a_viewer` (`7626f70248a9463fbf61b6d0ae36cdac`) |
| Page URL | `https://dev435256.service-now.com/now/uibm-n10/home` |
| User with only `uibm_n10a_viewer` | "Viewer view" |
| User with `uibm_n10a_viewer` + `itil` | "Agent view" |
| User with only `itil` | "Access Denied" (tab title), "Security constraints prevent access to requested page" |
| User with only the path C role | "Access Denied" |
| admin | "Agent view" (seen) |

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| Admin gets "Agent view" (admin passes the `itil` audience; `admin_overrides` on the ACL) | Seen at run time. |
| `sys_ux_applicability_m2m_screen` with the 4 fields `active`, `applicability`, `order`, `screen` | Committed and read back as written; the editor opens the agent variant. |
| New Global role row in the same set | Committed; bound to the ACL. |
| Variant choice by order 100 / 200 | Admin gets the order-100 variant. The viewer-only case waits for N. |

## Hand fixes
None.

## Prompt problems found
- Small (14.2, read-back): the path A default is now "open each URL and save the page as a file". That is 12 manual saves for a person, and a browser automation tool may not be able to save the page at all. The global `now-sdk` way worked. The prompt could say: when a global `now-sdk` answers, use it first; the URL list is for users without it.
- Open from earlier runs (not new): no "new role name is free" pre-flight for path A in the prompt (the answer added it by itself again), and no template row for `sys_ux_applicability_m2m_screen` (3.10, 11.3, P83).

## Records left on the instance
The 15 rows of `records.json` (ids as written), retrieved set `245850a705b08d2b4f45fa6c8e9b7264`, local set `7461db3283f49b10d6401665eeaad311`. No incident read or changed. No user made. The session's application (Global) and update set (Default [Global]) were checked before and after and not changed. The tester's Chrome tab was closed. Added `readback/` in this folder.
