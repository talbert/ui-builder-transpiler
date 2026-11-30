# T12 path A, scoped app ("UIBM J12 Scoped"), result

Status: **PASS** (I, Q, R, B pass; S not run; N in the final step).
Tester run 2026-11-30, about 14:31 to 14:45 Denver. dev435256, UI Builder 30.1.12, admin. Every `now-sdk` command ran with `-a pdi`.

Page URL (for the N step): https://dev435256.service-now.com/x/906694/uibm-j12a/home

| Letter | Status | Note |
|---|---|---|
| Pre-flight | all match | The app row exists (checked at 14:31, before the import at about 14:34): "UIBM Scope Test A", scope `x_906694_uibm_a`, version 0.0.1, source `x_906694_uibm_a`; no rebuild. `itil` = base id. Path `uibm-j12a` free; ACL `x.906694.uibm-j12a.*` free; app config name free; company code 906694; UI Builder 30.1.12. |
| I | PASS | Preview: Collisions 0, 0 preview problems. Commit OK. Retrieved set `bef3a213078627d14f56c39dd14b1199`; local set `6980a77e83b89b10d6401665eeaad30f` (application `6388e040...`, complete). Log 13 rows, all Info. 11 `sys_update_xml` rows. |
| Q | PASS | `verify_readback.py --global --alias pdi` after `readback_cmds.txt`: RESULT clean, 0 notes. All rows `sys_scope` = `sys_package` = `6388e0404f5e45199962da3ba184869c` (right application). ACL `bdf2acbd...` `x.906694.uibm-j12a.*`: active, admin_overrides, allow, read, ux_route; one role row `itil`. |
| R | PASS | Heading "Scope test J12" (H1) and button "Say hello". Two clicks: one info banner "Hello", icon `circle-info-outline`, dismiss button, top centre. No console error. |
| B | PASS | Editor opens; no repair prompt; tree Heading 1, Button 1, no extra group node. Banner "Different application scope. The page is in UIBM Scope Test A." with "Edit in original scope"; Save disabled, as the answer predicts (EXP-015!). Save not pressed. |
| S | not run | No natural change. |
| N | later | Final impersonation step. |

## The answer's untested guesses, and what happened
- `application_version` 0.0.1: matched.
- Company code 906694 in the ACL name and URL: matched; page opens at `/x/906694/uibm-j12a/home`.
- Scope banner in the editor: shown as predicted.

## Other checks
- The answer names the manifest file and quotes `manifest: uibm_j12_scoped.manifest.json`; the file is in the folder.
- `readback_cmds.txt`: `-a pdi` on all 10 lines; no placeholder. The verify command in check 3 uses relative paths (`records.json readback`), so it must run from the run folder; the answer says "from this folder" only for the rebuild. Minor.
- Session application and update set unchanged.

## Hand fixes
None.

## Files added by the tester
`readback/`.
