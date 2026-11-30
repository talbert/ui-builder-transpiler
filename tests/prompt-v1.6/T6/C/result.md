# T6 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run, banner recorded; N not asked). No hand fix.

Tester run 2026-11-30, about 11:40 to 11:48 Denver. dev435256, UI Builder 30.1.12, admin session. SDK 4.14.3.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, `to_fluent.py` (output byte-same as the delivered `page.now.ts`), `npx now-sdk build -a pdi`: "Build completed successfully", no ERROR in `build.log`, no `author_elective_update/`, 16 files; built-records check clean. `npx now-sdk install -a pdi` (11:41:28 to 11:41:35): "Installation completed", rollback context `cfd8fa3a83709b10d6401665eeaad35c`. |
| Q | PASS | syslog "Duplicate entry" in the last 15 min: 0. `sys_metadata` in scope `2ad2696022bc738362b22971015073a8`: 16 rows (as the answer says). ACL role row `2505b6f29b2c42438fae8e43d341265d` = `itil`. `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02, the expected role-row sys_id), RESULT clean. |
| R | PASS | `/x/906694/uibm-m6/home`: tabs switch, "Overview text", "Active incidents: 209" = live 209. Data call only after the Details click. |
| B | PASS | Both editor URLs open read-only, no repair prompt, no extra group node. |
| S | not run | Banner recorded (below). |
| N | not asked | Impersonation is done by the final N step. |

## Pre-flight (all read-only, with `-a pdi`)
- `sys_app` with scope `x_906694_uibm_m6` or name "UIBM M6 Fluent": 0 rows. `sys_scope` `x_906694_uibm_m6`: 0 rows. Free, so the answer's table row "Both empty" applies.
- Path `uibm-m6`: 0 rows. `itil` exists (`282bf1fac6112285017366cb5f867469`). UI Builder `30.1.12`.
Easy to follow.

## R in detail
- Page opened, network counted by `performance.getEntriesByType('resource')`: after 6 s, **0** `/api/now/v1/batch` calls. Overview shows "Overview text" (Stylized text, small body text).
- Click "Details": one batch call (at 11.7 s, right after the click); "Active incidents: 209" shown within 3 s.
- Live count at the same moment (`/api/now/stats/incident`, `active=true`): **209**. Equal. (Another tester had made one more active incident since the path A check.)
- No console error.

**True count?** `limit` "1000", `returnFields` "sys_id,number", label = `results.length`. 209 is above 10 and above the default page size (100) and equals the live count, so it is a true count up to 1000. Above 1000 it would show 1000; the answer says so.

**Data load only on the Details click?** Yes: 0 calls before, 1 after.

## B in detail
- Home page: banner "Different application scope. The page is in UIBM M6 Fluent." with the button "Edit in original scope"; Save is disabled. Tree Body > Tabs 1 > Container 1 > Stylized text 1, Container 2 > Viewport 1. Canvas shows the tabs and "Overview text".
- Sub-page (with the `/params/is-headless-viewport/...` suffix): same banner; tree Body > Heading 1; Data resources > Look Up Records 1; canvas "Active incidents: 210". Opened in about 30 s.
- I did not press Save or "Edit in original scope".

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Overview text as Stylized text `tag` `p` (P02) | Works. |
| Look-up `limit` 1000, `returnFields` `sys_id,number` | Works; true count up to 1000. |
| Load request on `MACROPONENT_READY`; the Details content mounts only on the first select | True: data call only after the click. |
| "About 0.25 s" after the click | Not measured exactly; the number was there within 3 s. |
| Save disabled with a scope banner | True (text above). |
| Build writes 16 files, `sys_metadata` gives 16 rows | True. |
| UI Builder may show "Roles: No roles found" | Not checked (no need; ACL rows checked by query). |

Optional step not run: the answer's "make one incident UIBM M6 count check" data check. The live count already moved by one between the two runs (208, then 209) and each page followed it.

## Hand fixes
None.

## Saved command files
None saved by this run (`verify_readback.py` prints the commands; the answer does not save them). Every `now-sdk` command in `answer.md` that reaches the instance has `-a pdi`; the offline `npx now-sdk build` has no `-a` (I added `-a pdi` anyway, by the test rule). No placeholder, no invented alias.

## Prompt problems found
| # | Problem | Prompt section |
|---|---|---|
| T6v6-1 | Still open: "about 0.25 s" in the run-time check. | 14.1 / 14.2, CMP-018 |
| T6v6-2 | Still open: capped count; Aggregation Query still "open" in 0.3. | 13.2 (P30), 0.3 |
| T6v6-5 | Small: step 1 says "run every command from the project folder" and then starts with `cd tests/prompt-v1.6/T6/C/project` (a path from the repository root). Harmless but mixed. | 14.2 |

## Records left on the instance
App `2ad2696022bc738362b22971015073a8` "UIBM M6 Fluent" (16 rows), rollback context `cfd8fa3a83709b10d6401665eeaad35c`. No incident was written. The session's current application and update set were not changed. Added: `readback/`, `project/install.log`, `project/build.log` (rewritten), `project/dist/` (rebuilt, same 16 files).
