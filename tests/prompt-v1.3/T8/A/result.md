# T8 path A (update set XML), result (prompt v1.3)

**Status: PASS.** No hand fix.

Tester run 2026-11-30, about 00:40 to 00:50 Denver. dev435256, UI Builder 30.1.12, admin.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `splice_record_page.py … -o records.spliced.json`: "copied page 257eb8fa… -> 039aa78f… (UIBM W8 Workspace Record Default) … 0 client script row(s)", 67 named sys_ids. `to_update_set.py`: "UIBM W8 Workspace.xml", 32 rows, RESULT clean (53 notes). Upload: retrieved set `8100115da65c78682af20223688e6db2`. Preview "Succeeded", 0 problems, Collisions 0, Total 32. Commit "Succeeded in 2 Seconds". Local set `7e82e4f6833c1b10d6401665eeaad3a6` complete, 32 `sys_update_xml` rows, 34 log rows, no error. |
| Q | PASS | `verify_readback.py records.spliced.json readback --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. The three A.6 rows the answer asked me to look at: layout `5f2b390b…` (specificity 30, order -100, `use_layout_items_only` false, `action_config` `d025edf0…`, active), action config `d025edf0…` (active), m2m: as written, nothing FILLED. ACL `now.uibm-w8.*`: read, active, admin_overrides, allow; role `itil`. |
| R | PASS | `/now/uibm-w8/home`: "You don't have any dashboards yet"; the side navigation has **Home only** (as the answer chose). INC0010151 "UIBM W8 test A" in `/now/uibm-w8/record/incident/347020b6…`: **UIBM W8 Ping** next to Save; click shows the info message "Ping". The "+" button opens a "Create New Incident" tab (not saved). |
| B | PASS | Editor URL from the answer opened "UIBM W8 Workspace Record Default" in under 40 s. No repair prompt, no scope banner, 2 warnings. Save not pressed. |
| S | not run | No natural change. |
| N | PASS | "Other W8 test" (INC0010152) in `/now/uibm-w8`: no Ping, Save is there. "UIBM W8 test A" in the v1.2 T7 workspace `/now/uibm-v7`: no Ping, Save is there. In Service Operations Workspace: no Ping; the bar is the normal one. In the T8/C workspace `/x/906694/uibm-w8`: exactly one Ping (the C one). Access by impersonation: final N step. |

## Pre-flight
| Check | Result |
|---|---|
| `itil` sys_id | `282bf1fac6112285017366cb5f867469`, same as the file |
| Path `uibm-w8` | only the T8/C row (`x_906694_uibm_w8`): no clash (ID-006!) |
| App config / action config names in Global | free |
| `action_name` `uibm_w8_ping` | one row, scope `x_906694_uibm_w8`, `experience_restricted` true: no clash, as the answer says |
| Incident layouts | 11 rows, for information (one is T8/C's, `91f88d2c…`) |

## Source record page and export
The answer says the source "can be the record page of an earlier workspace of yours", and gives the throw-away install only as an example. I used the T8/C page (**"UIBM W8 Workspace" of app "UIBM W8 Fluent"**, `257eb8fa68454e4ca407d104946c596e`), found with the answer's two queries (route `screen_type` `246025bc…`, screen `macroponent`). No client scripts. The Export > XML file was written the same way as in T7/A; its SHA-256 equals the browser export (`947430a918a8…`).

## The answer's untested guesses
| Guess | Outcome |
|---|---|
| No `listConfigId` page property (WSP-033) | works; I did not open `/list` because the side navigation has no List item |
| Side navigation "Home" only | works: only Home shows |
| Layout, action config and m2m rows with only the A.6 fields (no dictionary defaults on path A) | work; nothing missing at run time |
| `required_user_role_names` = `snc_internal` | the admin sees the button; other roles not tested here (N step) |

## Prompt problems found
None in this run.
- Small difference: the answer's Q step uses `verify_readback.py --urls` (save each JSONv2 URL by hand). I used `--alias pdi` (the same tool, the same data, read by `now-sdk`). This is the tester's choice, not a prompt problem.

## Records left on the instance
The 32 rows (registry `b50a080a29fd4e4980e2dbdfa1d10080`, app config `18c760449ed5447696cf18940e968c76`, record page `039aa78f230946c3bc9f17c7a8430d78`, assignment `2b510a7115f741c49188591a425004eb`), retrieved set `8100115da65c78682af20223688e6db2`, local set `7e82e4f6833c1b10d6401665eeaad3a6`. Files: `records.spliced.json`, `record_page_export.xml`, `UIBM W8 Workspace.xml`, `readback/`, `tester/`.
