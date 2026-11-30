# T6 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked). No hand fix.

Tester run 2026-11-30, about 14:23 to 14:31 Denver. dev435256, UI Builder 30.1.12, admin.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `upload.do` (with `sysparm_target=sys_remote_update_set`), retrieved set "UIBM J6 Tabs" `dcc54559991b381b5a3f400588e79e6f`. Preview "Succeeded", Collisions 0, Total 14, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set `a57edf3a83789b10d6401665eeaad377` complete; `sys_update_xml` 14 rows; `sys_update_set_log` 16 rows, all Info. |
| Q | PASS | `verify_readback.py ... --global --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean (9 read-back files). ACL `now.uibm-j6.*` `b0c0dcd1170145b38475cfe3c911018d` and its role row `7639b229fcbf49a4b421691855689fe2` (role `itil`) read back as written. |
| R | PASS | `/now/uibm-j6/home`: tabs "Overview" and "Details"; both switch. Overview shows "Overview text". Details shows "Active incidents: 229"; live count (`/api/now/stats/incident`, `active=true`) at 14:26:58 was 229. No console error. |
| B | PASS | Home editor URL opens with no repair prompt; tree Body > Tabs 1 > Container 1 > Stylized text 1, Container 2 > Viewport 1; no extra group node. Sub-page URL (with the headless-viewport suffix) opens as "Sub-page" with Heading 1 and data resource Look Up Records 1; canvas showed "Active incidents: 231" (other testers made incidents meanwhile). Save disabled; not pressed. A "Did you know?" form-factor tip showed; I did not click it. |
| S | not run | No natural change for this test. |
| N | n/a | Not asked for T6; access checks run in the final N step. |

## Pre-flight
The answer's default form is browser list URLs. I ran the same queries with `now-sdk query ... -a pdi` (the answer's own option for a global `now-sdk`):
- Path `uibm-j6` (and child paths): 0 rows.
- ACL `now.uibm-j6.*`: 0 rows.
- `itil` = `282bf1fac6112285017366cb5f867469` (same as the file, so no rebuild).
- `sys_ux_app_config` "UIBM J6 Tabs": 0 rows.
- `sn_ui_builder` 30.1.12.
Easy, the instructions were enough.

## R details: true count and load timing
- **True count?** Yes, up to the limit. The heading is `results.length` of "Look up multiple records" with `limit` "10000", `returnFields` `sys_id`. 229 is above 10 and above the default page size (100), and it equals the live count read at the same moment. Above 10000 active incidents it would stop at 10000 (the answer says so).
- **Load only on the Details click?** Yes. Page load (network tool on before the load): 15 `/api/now/` calls, none to `/api/now/v1/batch`. First click on Details: one `/api/now/v1/batch` (200). Back to Overview, then Details again: no new batch call.

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| `limit` "10000" with `returnFields` `sys_id` gives the full count (up to 10000) | Works: 229 = 229 (more than 100 rows came back). |
| The sub-page and its data call start on the first Details click, about 0.25 s after it | Right: one batch call after the first click, none before. The number was there at the first screenshot (4 s wait). |
| Data reads once, not on each click | Right: no new call on a second Details click. |
| Heading level "2" | Renders as a section heading; no problem. |
| 14 rows, log 2 more | Right: 14 and 16. |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Prompt section |
|---|---|---|
| T6v8-A1 | Small, new: the answer says the `--global --alias pdi` form of `verify_readback.py` "saves each read-back file itself". It does not: it prints the `now-sdk query` commands and stops; I ran them, then ran the tool again. The prompt (or the tool) should say "run the printed commands, then run the tool again", the same as for `--urls`. | 14.1 (path A checks), tools (`verify_readback.py --global`) |
| T6v8-A2 | Still open: "after about 0.25 s it shows". Better: "wait until the number shows; if not within 10 s, reload once". | 14.1, CMP-018 |
| T6v8-A3 | Still open: P30 Aggregation Query true count has no printed input shape (0.3 lists it as open). The answer uses `results.length` with `limit` 10000 and explains the cap. | 13.2 (P30), 0.3 |
| T6v8-A4 | Small, still open: the retrieved set's "Loaded" time is the time in the XML (21:13:39 UTC, which is 14:13:39 Denver; the form shows "13:13:39" in the admin user's time zone), not the upload time (about 14:25 Denver). | tools (`to_update_set.py`) |

Fixed since v1.7: the host `dev435256.service-now.com` is in every URL (no `<instance>` placeholder; T6v7-4 does not apply now that the host is given).

## Saved command files
None. Every `now-sdk` command in the answer has `-a pdi`. No placeholder alias, no invented alias.

## sys_ids
Registry `27ff786d2a7b4be1a5fcabf3efb8e8a4`, home route `4d182cf01f46494b9f15f931415d54ee`, home screen `8f3352af4ff747ce831eff127b2b6a8a`, details route `e2c0bd491cc24847bb809cc6124f9f72`, details screen `00d6ae83500e449eb713aafa8459869f`, ACL `b0c0dcd1170145b38475cfe3c911018d`, ACL role row `7639b229fcbf49a4b421691855689fe2`. Retrieved set `dcc54559991b381b5a3f400588e79e6f`, local set `a57edf3a83789b10d6401665eeaad377`.

## Files added in this folder
`readback/` (9 files).
