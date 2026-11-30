# T9 path A (update set XML), prompt v1.1, result

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS (note), S not run, N PASS. No hand fix.

Tester run 2026-11-29, about 15:03 to 15:20 Denver. dev435256, UI Builder 30.1.12, admin.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload of `uibm_q9_themed.xml` (35 807 bytes): retrieved set "UIBM Q9 Themed" `f53a5d2f4cde94ac9f660497d18b5205`, Loaded, 12 customer updates. Preview: "Succeeded in 1 Second", Inserted 12, Updated 0, Collisions 0, Total 12, 0 `sys_update_preview_problem` rows. Commit: "Succeeded in 1 Second". Local set `5dce5aae8338d710d6401665eeaad36d` (complete, created 15:09): 12 `sys_update_xml` rows; `sys_update_set_log` 14 rows, all Info, none Error. |
| Q | PASS | `verify_readback.py` (queries run with alias `pdi`): 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `1011e49c…` `now.uibm-q9.*`: active, admin_overrides, allow; role row `f2fe6f27…` names `itil` `282bf1fa…`. Registry: `parent_app` empty, `root_macroponent` `1e3d29d9…`, `admin_panel` = app config, active. `m2m_app_config_theme`: one row, theme `a4dd0218…`, order 0. |
| R | PASS | `/now/uibm-q9/home` as admin: served alone (no Unified Navigation element). Heading "Themed page". Button "UIBM Q9 button": computed `background-color` `rgb(0, 121, 107)` = #00796B. Page header `.sn-canvas-header-container` (1512 x 56 px): `rgb(38, 50, 56)` = #263238. Root variables `--now-color--primary-1` `0, 121, 107`, `--now-canvas-header-container--background-color` `38, 50, 56`. No console error after a reload. |
| B | PASS (note) | Read-only. With the route sys_id in the URL (`/now/builder/ui/edit/experience/a8c374b241e34d48bafb69f9c19a07ff/4109ea15ad3a474c9e0334c9853ca682/b5c781c2a2974db39caf5d97d1419985`): opens with no repair prompt; tree Body > Heading 1, Button 1, no extra group node; teal button in the canvas; red badge "1" (not opened; in v1.0 this was "Buttons need at least one event to work"). Save stays disabled; not pressed. **Note:** the answer's URL `…/a8c374b2…/home/b5c781c2…` was still on "Loading..." after 20 s; on path C the same URL form went to the experience overview page. |
| S | not run | No natural change; S for this page shape ran in v1.0 (T9/A, P run). |
| N | PASS | Shell theme unchanged: same 2 `m2m_app_theme` rows (Coral order 0, Polaris order 1); `/now/nav/ui/home` primary `0,128,163`, nav header `3,45,66`, the same as before. Access checks with a non-admin user (answer's check 7) not run (no impersonation allowed). |

## Pre-flight (read-only)
1. `sys_scope` `sn_ui_builder` version `30.1.12`.
2. `itil` = `282bf1fac6112285017366cb5f867469`: same as in `records.json`, so no edit and no rebuild.
3. `sys_ux_page_registry` `path=uibm-q9^ORpathSTARTSWITHuibm-q9/`: 0 rows.
4. Portal App Shell `1e3d29d9…`, scope `sn_app_shell_aw`: exists.
5. Default theme `a309795273230010fd843c78caf6a724`: exists.
6. Heading, Button, Page Template: 3 rows.
7. `m2m_app_theme` `ux_app=c86a62e2…`: `070175b40c975210f877c1fb030e2941` (Coral `fad87d2ca304121029a4d1aed31e610f`, order 0), `a5b075b40c975210f877c1fb030e2912` (Polaris `31bf91ae07203010e03948f78ad30095`, order 1).

## Shell theme (Coral) before and after
| When | `m2m_app_theme` rows | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before (15:04) | the 2 rows above | `0,128,163` / `3,45,66` |
| After commit (about 15:12) | the same 2 rows | `0,128,163` / `3,45,66`; screenshot: dark navy Coral header bar |

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Header key `--now-canvas-header-container--background-color` (`[TEST PV1-T9]`) | Worked. This was the v1.0 failure; now fixed. |
| G1 rows on path A taken from THM-001! and the A.9 row shape (`sys_domain`, `sys_domain_path` `/`) | Imported clean, read back equal, and work. |
| `chrome_header` / `chrome_footer` set A values (Workspace App Shell template) on a Portal App Shell | No problem seen: page renders, no console error. |
| U12 warning (empty `parent_app`) is wanted | Right: the theme shows because `parent_app` is empty. |
| Access refusal for a non-`itil` user | Not run. |

## Hand fixes
None.

## Tester problems (not the answer's)
- My first two uploads used `/upload.do?sysparm_referring_url=sys_remote_update_set_list.do` without `sysparm_target=sys_remote_update_set`. The page then said "File uibm_q9_themed.xml uploaded, use uibm_q9_themed.xml to access it" and made **no** retrieved set (none found by name or by sys_id). With `&sysparm_target=sys_remote_update_set` the third upload worked. The answer's step 2 (Retrieved Update Sets > Import Update Set from XML) gives the right URL; only my direct URL was wrong. No `sys_attachment` row named `uibm_q9_themed.xml` was readable afterwards.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | Editor URL in CHECKS_AFTER_APPLY check 6 uses the route name `home`; UI Builder 30.1.12 wants the `sys_ux_app_route` sys_id in that place (here `4109ea15ad3a474c9e0334c9853ca682`). | CHECKS_AFTER_APPLY template (Editor row), EXP-015 |

## sys_ids created
All 12 rows of `records.json` (ids as written: app config `67cd29bc57594c58a23a6ebb9dd13263`, registry `a8c374b241e34d48bafb69f9c19a07ff`, route `4109ea15ad3a474c9e0334c9853ca682`, page `7490831c5ee44a4a867af45b8c3b0148`, screen `b5c781c2a2974db39caf5d97d1419985`, ACL `1011e49cda5b4d51a007ab633e55b258`, ACL role `f2fe6f2754ec4a44898a61b0fda533aa`, theme `a4dd02183b1a4e34921af832a55230ce`, m2m_app_config_theme `07fc3565f23b4a68b9a34bf24bd526b2`), plus:
| What | sys_id |
|---|---|
| `sys_remote_update_set` | `f53a5d2f4cde94ac9f660497d18b5205` |
| `sys_update_set` (local, complete) | `5dce5aae8338d710d6401665eeaad36d` |

## Files changed in this folder
Added `readback/`. Nothing else changed. The session's current application and update set were not changed.
