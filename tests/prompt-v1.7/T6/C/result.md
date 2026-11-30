# T6 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run, banner recorded; N not asked). No hand fix.

Tester run 2026-11-30, about 13:18 to 13:26 Denver. dev435256, UI Builder 30.1.12, admin.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`; `npx now-sdk build`: "Build completed successfully", `grep ERROR build.log` empty; no `dist/app/author_elective_update/`; `xml_to_records.py` + `check_page.py` on the build: 16 records, clean. `npx now-sdk install -a pdi`: "Installation completed" (13:18:48 to 13:18:55), rollback context `342f8b7e83749b10d6401665eeaad372`. |
| Q | PASS | `syslog` "Duplicate entry" in the last 15 min: 0 rows. `sys_metadata` of scope `84389edbb6ed88196fa60f0510e506c6`: 16 rows (as the answer says). `verify_readback.py ... --alias pdi`: 0 errors, 0 warnings, 1 note (V02, the expected `Acl()` role row under its own sys_id `204b3bc8c6624de09f19cbfef2267b99`, role `itil`), RESULT clean. ACL `x.906694.uibm-n6.*` `737fbf2e763c4792834ec04c87d1d818`: active, read, allow, admin_overrides; one role row, `itil`. |
| R | PASS | `/x/906694/uibm-n6/home`: tabs "Overview" and "Details"; both switch. Overview shows "Overview text". Details shows "Active incidents: 217" = live count 217 at the same moment. No console error. |
| B | PASS | Home editor URL opens with no repair prompt; tree Body > Tabs 1 > Container 1 > Stylized text 1, Container 2 > Viewport 1; no extra group node. Sub-page URL (with the headless-viewport suffix) opens as "Sub-page" with Heading 1 and Look Up Records 1; canvas showed "Active incidents: 223" (live count at 13:25: 223, other testers made incidents meanwhile). Save disabled; not pressed. |
| S | not run | Path C. Editor banner: "Different application scope. The page is in UIBM N6 Fluent." with a button "Edit in original scope". Save is disabled. |
| N | n/a | Not asked for T6; access checks run in the final N step. |

## Pre-flight
All commands run from the project folder with `-a pdi` (the answer already has `-a pdi` on every instance command):
- `sys_app` scope `x_906694_uibm_n6` or name "UIBM N6 Fluent": 0 rows. `sys_scope` `x_906694_uibm_n6`: 0 rows. So scope and name are free; the rename table was not needed.
- `sn_ui_builder` 30.1.12; company code 906694; path `uibm-n6`: no row; `itil` exists (Global).
Easy, the instructions were enough. The relative tool path `../../../../../prompt/tools/` from the project folder is right (five levels up).

`npx now-sdk build` was run without `-a` (the answer says the build is offline and needs no alias; it made no instance call).

## R details: true count and load timing
- **True count?** Yes, up to the limit. `results.length` of "Look up multiple records", `limit` "1000", `returnFields` `number`. 217 is above 10 and above the default page size (100) and equals the live count. Above 1000 it would stop at 1000 (the answer says this and lists it as a question).
- **Load only on the Details click?** Yes. Page load: no `/api/now/v1/batch` call (network tool on). First click on Details: one `/api/now/v1/batch` (200).

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Count stops at 1000; fine here | Right: 217 = 217. |
| Data reads once when the sub-page mounts (first Details click), not on each click | Right on path C load; the "no new read on a second click" part was checked on the same shape in T6/A (no new batch call). |
| `limit` "1000" (template has "100") | Works: 217 rows counted, so more than 100 rows come back. |
| `Acl()` with the role by name makes its own role row | Right: row `204b3bc8c6624de09f19cbfef2267b99`, role `itil` (V02 note). |
| 16 `sys_metadata` rows | Right: 16. |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Prompt section |
|---|---|---|
| T6v7-C1 | Still open: "about 0.25 s later it shows" in the run-time check. Better: "wait until it shows; if not within 10 s, reload once". | 14.2, CMP-018 |
| T6v7-C2 | Still open: Aggregation Query true count has no printed input shape (P30 vs 0.3). | 13.2 (P30), 0.3 |
| T6v7-C3 | Small: the run-time check says "As admin open `https://<your instance>...`": the instance was not given, so a placeholder is fair; but the editor checks give only the path (`/now/builder/...`) with no host. Use one form. | 14.4 |

Fixed since v1.6: the step list no longer starts with a `cd` from the repository root (T6v6-5).

## Saved command files
None. Every instance command in `answer.md` has `-a pdi`. No placeholder alias, no invented alias.

## sys_ids
App `84389edbb6ed88196fa60f0510e506c6` "UIBM N6 Fluent" (16 rows), registry `92f594cb5e374135bfa578f8230dc012`, home route `9e632a5d2a62475386550f8f7904bd1d`, home screen `98582269582f448294b69bc348b63b84`, details route `b4446885649d4f1d84b02501f4cf2f57`, details screen `16cd3fa1a8a54682b0034a05df7a32db`, ACL `737fbf2e763c4792834ec04c87d1d818`, ACL role row `204b3bc8c6624de09f19cbfef2267b99`, rollback context `342f8b7e83749b10d6401665eeaad372`.

## Files added or changed in this folder
`readback/` (9 files), `project/build.log` (rewritten by my build), `project/install.log`, `project/dist/` (rebuilt). `project/node_modules` was deleted after the run.
