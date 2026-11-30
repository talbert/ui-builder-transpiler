# T8 path C (Fluent), result (prompt v1.3)

**Status: PASS.** No hand fix.

Tester run 2026-11-30, about 00:33 to 00:42 Denver. dev435256, UI Builder 30.1.12, now-sdk 4.14.3, alias `pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, `npx now-sdk build` (success, no ERROR), no delete folder, `check_page.py --copied 257eb8fa…`: RESULT clean (53 notes). `npx now-sdk install -a pdi`: "Installation completed". Rollback context `62efd0fe83b81b10d6401665eeaad3c3`. |
| Q | PASS | No "Duplicate entry" in `syslog`. `sys_metadata` in scope `f00db2dee135ef5deb5d95e637d01518`: 36 rows (= 36 files). `verify_readback.py`: 0 errors, 0 warnings, 8 notes (1 x V02 role bound by name to `itil`; 7 x V06 FILLED `order` = 1000 on the page properties). RESULT clean. Extra checks of the answer: ACL `x.906694.uibm-w8.*` read, active, admin_overrides, allow; role row `itil`; assignment specificity 21, `experience_restricted` true, `client_action` empty; form action 20; layout 30 with `action_config` `91f88d2c…`; page property `actionConfigId` = `91f88d2c…`, `listConfigId` = `3afab67f…` (own config). All as written. |
| R | PASS | INC0010150 "UIBM W8 test C" in `/x/906694/uibm-w8/record/incident/b87060b6…`: the action bar shows **UIBM W8 Ping** next to Save. Click: blue info message "Ping". |
| B | PASS (note) | Editor URL from the answer. **First open: still "Loading..." after about 150 s** (no console error). After a reload the page opened in about 40 s: no repair prompt, banner "Different application scope. The page is in UIBM W8 Fluent.", 2 warnings. Save not pressed. Other testers were loading UI Builder at the same time, so the slow first open is probably load, not the output. |
| S | not run | Path C. The banner is as above. |
| N | PASS | "Other W8 test" (INC0010152) in this workspace: no Ping, Save is there. "UIBM W8 test C" in the T7/C workspace (`/x/906694/uibm-w7`): no Ping, Save is there. In Service Operations Workspace: no Ping; Save, Create incident task, Assign to me, Resolve are there. Access by impersonation: left to the final N step. |

## Pre-flight (read-only)
UI Builder 30.1.12; company code 906694; `itil` exists; path `uibm-w8` free; `action_name` `uibm_w8_ping` free; names "UIBM W8 Workspace", "UIBM W8 List Config", "UIBM W8 Action Config" free. All clear and easy.

## The answer's untested guesses
| Guess | Outcome |
|---|---|
| Empty `UxListMenuConfig()` (`categories: []`) | builds, installs, reads back; `listConfigId` names it. (I did not open `/list`.) |
| No payload rows for a `client_script` action | works: the click shows "Ping" |
| `action_attributes` empty | works |

## Also seen
After T8/A was installed (Global, same `action_name` `uibm_w8_ping`, also experience-restricted), this workspace still shows exactly **one** Ping button on "UIBM W8 test A" (INC0010151). The two actions do not clash.

## Prompt problems found
None in this run.

## Records left on the instance
App "UIBM W8 Fluent" `f00db2dee135ef5deb5d95e637d01518` (36 rows). Incidents INC0010150 "UIBM W8 test C", INC0010151 "UIBM W8 test A", INC0010152 "Other W8 test" (made by this tester). Added: `install.log`, `../readback/`.
