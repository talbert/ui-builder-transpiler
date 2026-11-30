# T12 path A, scoped app ("UIBM N12 Scoped"), result

Tester run 2026-11-30, about 13:26 to 13:34 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS** (I, Q, R, B pass; S not run; N later by impersonation).

| Letter | Status | Note |
|---|---|---|
| Pre-flight | all match, no rebuild | P1: app confirmed before the import (`now-sdk query sys_app -a pdi`, 13:26): "UIBM Scope Test A", `6388e0404f5e45199962da3ba184869c`, scope and source `x_906694_uibm_a`, version 0.0.1 (the file has 0.0.1). P2: `glide.appcreator.company.code` = 906694. P3: `itil` = base-system id. P4: no `uibm-n12a` path. P5: name free. P6: 30.1.12. |
| I | PASS | Retrieved set "UIBM N12 Scoped" `9793b9c53228df747a3627e4876aaf2f`, application "UIBM Scope Test A". Preview "Succeeded", Collisions 0, Inserted 11, Total 11. Commit "Succeeded in 1 Second" at 13:29. Local set `7981937283f49b10d6401665eeaad339` (application `6388e040...`) complete, 11 `sys_update_xml` rows, log 13 rows, all Info (the answer said 13). |
| Q | PASS | `verify_readback.py ... --global --alias pdi`: 0/0/0, RESULT clean. `sys_metadata`: all 11 rows `sys_scope` = `sys_package` = `6388e0404f5e45199962da3ba184869c`. ACL `x.906694.uibm-n12a.*` with role `itil`. |
| R | PASS | `/x/906694/uibm-n12a/home`: heading "Scope test N12", button "Say hello". Click: light blue banner "Hello" with dismiss X at the top. Two clicks: one banner. No console error. |
| B | PASS | Editor opens, no repair prompt; tree Body > Heading 1, Button 1; banner "Different application scope. The page is in UIBM Scope Test A."; Save disabled (as predicted). Save not pressed. |
| S | not run | No natural change. |
| N | later | For the final impersonation step. |

Page URL for the N step: `https://dev435256.service-now.com/x/906694/uibm-n12a/home`

## User steps the answer asks for
Pre-flight P1 to P6 (easy), upload, Preview, Commit, checks 1 to 7. The answer names the manifest file the tool printed: `uibm_n12_scoped.manifest.json`. No command file saved; the text uses `-a pdi` and `--alias pdi`.

## The answer's untested guesses and how they came out
- App version 0.0.1: matched; no rebuild.
- Company code 906694 (ACL name `x.906694.uibm-n12a.*`): matched; the route ACL works (page opens; N will test the deny side).
- `itil` base-system id: matched.
- Scope banner and disabled Save in the editor: shown.
- One banner on a second click: confirmed.

## Hand fixes
None.

## Prompt problems found
None.

## Session state
Current application and update set of admin unchanged. Own Chrome tab closed.

## sys_ids created
11 rows of `records.json` in app `6388e040...`, retrieved set `9793b9c53228df747a3627e4876aaf2f`, local set `7981937283f49b10d6401665eeaad339`. No incident changed. Added: `readback/`, `readback-cmds.txt`.
