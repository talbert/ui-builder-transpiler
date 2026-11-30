# T12 path A, named global app ("UIBM N12 Named"), result

Tester run 2026-11-30, about 13:26 to 13:34 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS** (I, Q, R, B pass; S not run; N later by impersonation).

| Letter | Status | Note |
|---|---|---|
| Pre-flight | all match, no rebuild | App confirmed before the import (`now-sdk query sys_app -a pdi`, 13:26): "UIBM Scope Test B GlobalApp", `e50fc91ae89342c9bb1e4b6cf36f6751`, scope `global`, source `global`, version 0.0.1. The file was built with `--scope-version 0.0.1` and `global.` as `unique_name` start, so 0.2 needed no rebuild. `itil` = base-system id. Path `uibm-n12b` free; app config name free. |
| I | PASS | Retrieved set "UIBM N12 Named" `ba0887a62fe501704c15ce0fb106a5ad`, application "UIBM Scope Test B GlobalApp". Preview "Succeeded", Collisions 0, Inserted 11, Total 11. Commit "Succeeded in 0 Seconds" at 13:28. Local set `f561db3283f49b10d6401665eeaad379` (application `e50fc91a...`) complete, 11 `sys_update_xml` rows, log 13 rows, all Info. |
| Q | PASS | `verify_readback.py ... --global --alias pdi`: 0/0/0, RESULT clean. `sys_metadata`: all 11 rows `sys_scope` = `sys_package` = `e50fc91ae89342c9bb1e4b6cf36f6751`. ACL `now.uibm-n12b.*` with role `itil`. |
| R | PASS | `/now/uibm-n12b/home`: heading "Scope test N12", button "Say hello". Click: light blue info banner "Hello", info icon, dismiss X, top centre. Two clicks: one banner. No console error. |
| B | PASS | Editor opens with no repair prompt; tree Body > Heading 1, Button 1; banner "Different application scope. The page is in UIBM Scope Test B GlobalApp." with "Edit in original scope"; Save disabled (as the answer said). Save not pressed. |
| S | not run | No natural change. |
| N | later | For the final impersonation step. |

Page URL for the N step: `https://dev435256.service-now.com/now/uibm-n12b/home`

## User steps the answer asks for
Pre-flight 0.1 to 0.5 (easy; 0.2 is now "rebuild only if not 0.0.1 / not global", and both matched), upload, Preview, Commit, checks 1 to 7. The answer names the manifest file the tool printed: `uibm_n12_named.manifest.json`.

Saved command files: `readback_global_cmds.txt` has `-a pdi` on all 10 `now-sdk query` lines; `readback_urls.txt` has no `now-sdk` line. No placeholder alias, no invented alias. Small point: `readback_urls.txt` also carries the lines "# Read-back commands (run them; ...)" and a `mkdir -p` line, copied from the tool output; harmless but odd in a URL list.

## The answer's untested guesses and how they came out
- App `version` 0.0.1 and `source` `global` (best values, "not read"): both matched; rows read back as written.
- `itil` base-system id: matched.
- Scope banner in the editor: shown as predicted.
- One banner on a second click: confirmed.
- Access by non-admin users: for the N step.

## Hand fixes
None.

## Prompt problems found
None that caused a failure. See the note on `readback_urls.txt` above (tool output, `verify_readback.py --urls`, Section 14.1 / CHK-001!).

## Session state
Current application and update set of admin unchanged. Own Chrome tab closed.

## sys_ids created
11 rows of `records.json` in app `e50fc91a...`, retrieved set `ba0887a62fe501704c15ce0fb106a5ad`, local set `f561db3283f49b10d6401665eeaad379`. No incident changed. Added: `readback/`, `readback-cmds.txt`.
