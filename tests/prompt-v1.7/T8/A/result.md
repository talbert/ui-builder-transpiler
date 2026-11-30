# T8 path A (update set XML), result

**Status: PASS** (I, Q, R, B, N pass; S not run). No hand fix.

Tester run 2026-11-30, about 13:29 to 13:39 Denver time. dev435256, UI Builder 30.1.12, admin session in Chrome.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Splice and write worked (see below). Upload, Preview: "Succeeded", Collisions 0, Total 32, 0 preview problems. Commit: "Succeeded in 2 Seconds". Local set `af229b7683f49b10d6401665eeaad38d` (complete): 32 `sys_update_xml` rows (the number step 4 printed), log 34 rows, all Info. |
| Q | PASS | `verify_readback.py records.spliced.json readback --global --alias pdi` (the answer's A9 alternative): 17 commands, all with `-a pdi`; second run: 0 errors, 0 warnings, 0 notes, RESULT clean. So the three action-config rows (`sys_ux_action_config`, `sys_ux_m2m_action_assignment_action_config`, `sys_ux_form_action_layout`) read back exactly as written. |
| R | PASS | INC0010189 "UIBM N8 test A" at `/now/uibm-n8/record/incident/1f309ff683b49b10d6401665eeaad366`: action bar "Save" and "UIBM N8 Ping". Click: info message "Ping". |
| B | PASS | `/now/builder/ui/edit/experience/99d7310e3df8bd7eb9785dfad7b20376/20ea47a470bf840692f2f488170e3f98/323a86d0cf996e681c21e1b85618bba2`: page "UIBM N8 Record Default", Global, no repair prompt, 2 warnings. No Save. |
| S | not run | No natural change. |
| N | PASS | Condition: INC0010190 "Other N8 test" in `/now/uibm-n8`: only Save. Only this workspace: INC0010189 in Service Operations Workspace: Save, Create incident task, Assign to me, Resolve, no Ping; in the T7/A workspace `/now/uibm-n7`: only Save; in the T8/C workspace `/x/906694/uibm-n8`: exactly one "UIBM N8 Ping" (the T8/C button), not two. Access by impersonation: final N step. |

## Pre-flight (step 0)
Read with `now-sdk query -a pdi` (A9 alternative). 1: 30.1.12. 2: `itil` = `282bf1fac6112285017366cb5f867469` (no `sed` needed). 3: path `uibm-n8`: only the T8/C row in `x_906694_uibm_n8` (no clash). 4: "UIBM N8 Workspace" and "UIBM N8 Action Config" only in the T8/C scope, none in Global. 5: `action_name=uibm_n8_ping`: one row, scope T8/C, `experience_restricted` true (no clash, ACT-032). 6: 19 layouts for `incident`, none with action config `7611fa2a077457bea1c22ac539ddd593`.

## Step 2 to 4: the source page, splice and write
The answer does not name a source page. I chose the record page T8/C had just installed: `8ec37b6add0a4b25a81d6215dd5ba751` "Record Default" in "UIBM N8 Fluent" (a customer-owned `Workspace()` page, as the answer asks). No client scripts on it. Export > XML from `sys_ux_macroponent_list.do?sysparm_query=sys_id=8ec37b6add0a4b25a81d6215dd5ba751`, saved as `source_record_page.xml` (71,381 bytes; Chrome kept it as a pending download, I copied it).
- Step 3, as written with `--export source_record_page.xml` (a file): "copied page 8ec37b6a... -> 6d1d8bd7... (UIBM N8 Workspace Record Default) from plain records; 0 client script row(s)", **"wrote records.spliced.json: 32 rows"**. The answer said 32 without scripts: correct.
- Step 4: "wrote uibm_n8_workspace.xml: 159884 bytes, 32 rows", manifest written, 0 errors, 0 warnings, 85 notes, RESULT clean.

## The answer's untested guesses and how they came out
- Path A field lists of the three action-config rows (not printed in the prompt for path A): import clean, read back with no CHANGED, button works. Good guess.
- `use_layout_items_only` = false on commit (marked PARTLY_TESTED): Save and the "..." menu still show; the button shows after Save.
- Button roles `snc_internal`: admin sees the button. (Other users: final N step.)
- "/now/uibm-n8/list says No lists available": not checked.

## Prompt problems found
| # | Problem | Section | Note |
|---|---|---|---|
| T8A-1 | The answer says in step 2.5 "`--export` takes a folder", but step 3 passes a file (`--export source_record_page.xml`). The tool accepts both, so no harm here, but the text is not consistent. | 4.5 (splice tool use) | minor |

## Records left on the instance
The 32 rows (registry `99d7310e3df8bd7eb9785dfad7b20376`, app config `1fc64b9379c852993aacffe2d36af33e`, page `6d1d8bd752f58380a08946e1afb9c3d0`, assignment `4fa63f93892efaaa943ceb1bf6c9f86b`, action config `7611fa2a077457bea1c22ac539ddd593`). Retrieved set `391c3ed3ef5270eb547ef6c2eaf67e78`, local set `af229b7683f49b10d6401665eeaad38d`. Incidents INC0010189 "UIBM N8 test A" and INC0010190 "Other N8 test".
Files added: `source_record_page.xml`, `records.spliced.json`, `uibm_n8_workspace.xml`, `uibm_n8_workspace.manifest.json`, `readback/`, `rb_cmds.txt`.
