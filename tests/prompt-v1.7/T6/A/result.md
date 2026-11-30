# T6 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked). No hand fix.

Tester run 2026-11-30, about 13:18 to 13:26 Denver. dev435256, UI Builder 30.1.12, admin.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload by `upload.do` (with `sysparm_target=sys_remote_update_set`), retrieved set "UIBM N6 Tabs" `b2d8f0a1a390c765b3208165c592407b` loaded. Preview "Succeeded", 14 inserted, 0 collisions, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set `af6fcbfe83749b10d6401665eeaad3b9` complete, Global. |
| Q | PASS | `sys_update_xml` = 14 rows; `sys_update_set_log` = 16 rows, all Info. `verify_readback.py ... --global --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-n6.*` (`cabf3388a07547cda89df6539fbb82f4`): active, read, `ux_route`, allow, admin_overrides; one role row, `itil`. |
| R | PASS | `/now/uibm-n6/home`: tabs "Overview" and "Details"; both switch. Overview shows "Overview text". Details shows "Active incidents: 217"; live count (`/api/now/stats/incident`, `active=true`) at the same moment: 217. No console error. |
| B | PASS | Home editor URL: opens, no repair prompt, tree Body > Tabs 1 > Container 1 > Stylized text 1, Container 2 > Viewport 1, no extra group node. Sub-page editor URL (with the headless-viewport suffix): opens as "Sub-page", Heading 1, data resource Look Up Records 1, canvas shows "Active incidents: 217". Save stays disabled; not pressed. |
| S | not run | No natural change for this test. |
| N | n/a | Not asked for T6. Access by impersonation is done in the final N step, not by this tester. |

## Pre-flight
The answer gives list URLs (default) or the same reads with a global `now-sdk` and `-a pdi` (its A9 alternative). I used the `now-sdk -a pdi` form.
- Path `uibm-n6`: no row (free).
- `itil` = `282bf1fac6112285017366cb5f867469` (the expected id; no rebuild).
- App config "UIBM N6 Tabs": no row.
- `sn_ui_builder` 30.1.12.
All easy, the instructions were enough.

## R details: true count and load timing
- **True count?** Yes, up to the limit. The page shows `results.length` of "Look up multiple records" with `limit` 1000 and `returnFields` `sys_id`. 217 is above 10 and above the default page size (100), and it equals the live count. Above 1000 it would stop at 1000 (the answer says this).
- **Load only on the Details click?** Yes. With the network tool on, I reloaded the page: 17 `/api/` calls at load (shell, graphql, presence, help, tours), **no** `/api/now/v1/batch`. After the first click on Details: one `/api/now/v1/batch` (200). Back to Overview and Details again: no new batch call (only `uxmetrics/interactions`).

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| The count stops at `limit` 1000; fine on a PDI | Right: 217 shown = 217 live. |
| The EAGER look-up on the sub-page runs only when the Details tab is first selected | Right: 0 batch calls before the click, 1 after, 0 on the second select. |
| "About 0.25 s after the click" | The number was there at my first screenshot (3 s wait); the exact time was not measured. |
| Headless viewport node `[B]` in P63 | Works at run time and in the editor. |
| Sub-page Heading `level` "2" | Renders; editor shows "Heading 1" node. No problem. |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Prompt section |
|---|---|---|
| T6v7-A1 | Still open: the run-time check says the sub-page shows "after about 0.25 s". Better: "wait until the number shows; if not within 10 s, reload once". | 14.1, CMP-018 |
| T6v7-A2 | Still open: the true count (Aggregation Query, P30) has no printed input shape, so the answer uses the capped `results.length` form and explains the cap. | 13.2 (P30), 0.3 |
| T6v7-A3 | Small, still open: the retrieved set shows "Loaded 2026-11-30 12:09:17" (the time written in the XML), not the upload time (about 13:19). | tools (`to_update_set.py`) |
| T6v7-A4 | Small: the instance URL was not given in the request, so every URL in the answer has `<instance>`. This is fine (the answer says to replace it), but a user must edit about 20 URLs by hand. The tool line `verify_readback.py --urls https://<instance>.service-now.com` prints them filled in, which helps. | 14.1, 14.3 |

Fixed since v1.6: the check commands now have a clear default (browser list URLs) and a clear alternative (global `now-sdk` with `-a pdi`) (T6v6-3).

## Saved command files
None saved by the answer. All `now-sdk` lines in the answer have `-a pdi`. No placeholder alias, no invented alias. (The URL placeholder `<instance>` is not an alias.)

## sys_ids
All 14 rows of `records.json` as written. Retrieved set `b2d8f0a1a390c765b3208165c592407b`, local set `af6fcbfe83749b10d6401665eeaad3b9`, registry `587e955dccfb41d3988295f68aebd634`, home route `c680ea8b5b244311acfd3ba472293855`, home screen `17a18a553235491e902b2a74195172c6`, details route `9e33765ce98b4aa8989d150554fc2d13`, details screen `dd313ec4bbbb4d318cdd2f036c9ed035`.

## Files added in this folder
`readback/` (9 files from the `now-sdk -a pdi` read-back).
