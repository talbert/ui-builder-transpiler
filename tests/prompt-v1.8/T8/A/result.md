# T8 path A (update set XML), result

**Status: PASS (with N)** (I, Q, R, B, N pass; S not run)

Tester run 2026-11-30, about 14:32 to 14:42 Denver time. dev435256, UI Builder 30.1.12.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `finish.sh` worked. Upload, Preview: "Succeeded in 2 Seconds", Collisions 0, Total 32, 0 rows in `sys_update_preview_problem`. Commit: "Succeeded in 2 Seconds". Local set `9d3167b283f89b10d6401665eeaad3ce` (complete): 32 `sys_update_xml` rows (= the number `to_update_set.py` printed), log 34 rows, all Info. |
| Q | PASS | `readback_commands.sh` (written again by `finish.sh`, 17 lines with `-a pdi`), run with `npx now-sdk` in place of a global `now-sdk`; then `verify_readback.py ... --urls`: 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | INC0010201 "UIBM J8 test A" in `/now/uibm-j8/record/incident/323fdffe83789b10d6401665eeaad3f0`: Save and one "UIBM J8 Ping" button; a click shows the info message "Ping". `/now/uibm-j8/list`: "No lists available", as the answer says. |
| B | PASS | Editor URL of the answer opened "UIBM J8 Workspace Record Default", Global, no repair prompt, 2 warnings. Not saved. |
| S | not run | No natural change. |
| N | PASS | INC0010202 "Other J8 test" in `/now/uibm-j8`: Save only. INC0010201 in the T7/A workspace `/now/uibm-j7/record/...`: Save only. INC0010201 in Service Operations Workspace: Save, Create incident task, Assign to me, Resolve; no Ping. |

## Pre-flight
With `npx now-sdk ... -a pdi` (no global `now-sdk`). 30.1.12; `itil` = `282bf1fa...`; path `uibm-j8`: only the T8/C row in `x_906694_uibm_j8` (an `x_` app: no clash by the answer's rule); ACL `now.uibm-j8.*`, app config, action config in Global: empty. `action_name` `uibm_j8_ping`: one row, the T8/C one (scope "UIBM J8 Fluent", experience-restricted). The answer's "Expect" column says "Empty", but its rule says only a Global row or a row that is not experience-restricted competes; this row is neither, so I went on. It did not compete (see R and N).

## Record page export (WSP-032)
Source page: the record page that T8/C had just installed, `sys_ux_macroponent` `9a8f077a100f47d3a74ba7e801136752` (screen `72675ff7...`, scope "UIBM J8 Fluent"); no client scripts. `export/record_page.xml` (70,891 bytes) was built from a `now-sdk query -a pdi` read with `tester/json_to_unload.py`, not by browser Export > XML (rule of this run; tester method, not a hand fix).
`sh finish.sh`: "copied page 9a8f077a... -> fee5d528... (UIBM J8 Workspace Record Default); 0 client script row(s)", **"wrote records.spliced.json: 32 rows"**, **"wrote uibm_j8_workspace.xml: 160120 bytes, 32 rows"**, check_update_set 0 errors, 0 warnings, 85 notes, RESULT clean; `--check-commands`: clean. The answer said "32 rows plus one per client script": correct (32).

## The answer's untested guesses and how they came out
- Path A field lists of `sys_ux_action_config`, `sys_ux_m2m_action_assignment_action_config`, `sys_ux_form_action_layout` (reconstructed): import clean, read back clean, the button works and shows only in this workspace.
- `action_attributes` as empty text: no problem.
- `use_layout_items_only` false: Save stays in the bar next to the button.
- No `listConfigId`: List shows "No lists available".

## Hand fixes
None.

## Prompt problems found
- Small: the pre-flight row for `action_name` says "Expect: Empty", but a same-name experience-restricted row in another scope is no clash by the same row's rule. Say "Empty, or only experience-restricted rows of other scopes" (Section 14 pre-flight, ACT-032).

## New observation
Two experience-restricted assignments with the same `action_name` `uibm_j8_ping` (T8/C in `x_906694_uibm_j8`, T8/A in Global), each linked only to its own action configuration: each workspace shows exactly one Ping button, and neither shows in the other workspace or in Service Operations Workspace.

## Records left
The 32 rows, retrieved set `0f4e08537bc0343ba617129e6aa92dc3`, local set `9d3167b283f89b10d6401665eeaad3ce`. Registry `fe799b301a0182470307a088a6f2cedc`, page `fee5d5287ce88e190e93cd46f12ed2a0`. Incidents of T8/C result. Files added: `export/record_page.xml`, `records.spliced.json`, `uibm_j8_workspace.xml`, `uibm_j8_workspace.manifest.json`, `readback/`, `tester/`; `readback_urls.txt` and `readback_commands.sh` were rewritten by `finish.sh` (the answer's design).
