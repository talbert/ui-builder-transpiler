# T12 path A, scoped app ("UIBM H12 Scoped"), result

Status: **PASS** (I, Q, R, B pass; S not run; N in the final step).
Tester run 2026-11-30, about 15:43 to 15:52 Denver. dev435256, UI Builder 30.1.12, admin. Every `now-sdk` command ran with `-a pdi`.

Page URL (for the N step): https://dev435256.service-now.com/x/906694/uibm-h12a/home

| Letter | Status | Note |
|---|---|---|
| Pre-flight | all match | The app row exists: `now-sdk query sys_app -a pdi` at 15:43, before the import at about 15:45: "UIBM Scope Test A", scope `x_906694_uibm_a`, version 0.0.1, source `x_906694_uibm_a`. No rebuild. `itil` = base id. Path `uibm-h12a` and ACL `x.906694.uibm-h12a.*` free; app config name free. Company code `906694`. UI Builder 30.1.12. |
| I | PASS | Retrieved set `f4e8bcb6423cd124206b8e972cf77516` (application = the app): Preview "Succeeded", Collisions 0, Total 11, 0 preview problems. Commit "Succeeded in 1 Second" (15:45). Local set `7fb07b3683bc9b10d6401665eeaad352` (application `6388e040...`, complete). Log 13 rows, all Info. 11 `sys_update_xml` rows. |
| Q | PASS | Ran the answer's file `readback_global.txt`, then `verify_readback.py records.json readback --global --alias pdi`: RESULT clean, 0 notes. Right application: all 11 rows have `sys_scope` = `sys_package` = `6388e0404f5e45199962da3ba184869c`. |
| R | PASS | `/x/906694/uibm-h12a/home`: H1 "Scope test H12" and button "Say hello". Two clicks: one info `now-alert` "Hello", icon `circle-info-outline`, top centre. No console error. |
| B | PASS | Editor opens; no repair prompt; tree Heading 1, Button 1, no extra group node. Banner "Different application scope. The page is in UIBM Scope Test A." with "Edit in original scope"; Save disabled. Save not pressed. |
| S | not run | The answer says skip it when the banner shows; it showed. |
| N | later | Final impersonation step. |

## The answer's untested guesses, and what happened
- App version 0.0.1: matched; no rebuild.
- Route ACL `x.906694.uibm-h12a.*` from the company code (`[PARTLY_TESTED]` when the code differs): the code is 906694, so the open part was not reached; page opens.
- `itil` base id: matched. One banner on a second click: confirmed.
- Access by a user without `itil`: for the N step.

## Other checks
- The answer names the manifest file `uibm_h12_scoped.manifest.json` ("`manifest:` line of `to_update_set.py`"); it does not quote the line (minor). The file is in the folder.
- Saved command files: `readback_global.txt` has `-a pdi` on all 10 `now-sdk` lines; `readback_urls.txt` uses the real host. No placeholder, no invented alias.
- Small text slip: the "Built with" block calls `prompt/tools/to_update_set.py` (a path from the repository root) while the rebuild block calls `../../../../prompt/tools/...` from the run folder. Not used here (no rebuild).
- Session application and update set unchanged.

## Hand fixes
None.

## Files added by the tester
`readback/`.

## Prompt problems found (none caused a failure)
- No default for an unknown app version (The default, 1.2, CHK-002!).
- No path A change table for an `x_` app (A.1.1, 8.3, 10.1).
- Company code read: required or only informative for an existing `x_` app (15.1 A3, 10.2, ACC-001!).
- No default button label (15.1.3 P6, H.3).
- Path check across URL roots: `sys_scope` alone does not show `/now/` vs `/x/` (15.3, ID-006!).
- ACC-014! tagged "(paths C)" but applies to path A too.
