# Prompt v1.4 rerun, test T4: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. About 01:37 to 01:46 Denver time. Path A: upload, Preview, Commit in a new Chrome tab of my own. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py` (read with `--alias pdi`). Details in `T4/A/result.md` and `T4/C/result.md`. The session's current application and update set were Global and "Default [Global]" the whole time; I did not change them. No impersonation. No hand fix.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T4/A | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | 17 rows, log 19 rows all Info. Modal shows the field (486x50) and Save (486x32). "UIBM X4 test A" made INC0010158 and the message shows the number. Empty Save: red message, modal stays open, no incident. |
| T4/C | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | Build and install clean, 17 rows in the app scope. Modal shows the field (486x50) and Save (486x32). "UIBM X4 test C" made INC0010164 and the message shows the number. Empty Save: red message from the broker, no incident. Editor banner: "Different application scope. The page is in UIBM X4 Fluent." with "Edit in original scope"; Save off. |

## Compared with v1.0 to v1.3

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | Change |
|---|---|---|---|---|---|---|
| T4/A | FAIL (R): empty modal, no `version` in `overrides.layout` | PASS | PASS | PASS | PASS | **Same** as v1.1 to v1.3; better than v1.0. No regression. |
| T4/C | FAIL (R) | FAIL (R): helper function before `handler` | PASS (run C2) | PASS | PASS | **Same** as v1.2 and v1.3; better than v1.0 and v1.1. No regression. The changed templates A.1 and A.2 and the new `check_page.py` built, installed and checked clean. |

Small differences from v1.3, not regressions: path C now has 17 app rows (v1.3: 18) and only one client script; path A keeps the modal open on an empty Save (check in the client script), path C closes it (check in the broker, then the close relay runs on `DATA_OP_SUCCEEDED`).

## Hand fixes
None.

## The answers' untested guesses, and how they came out
- Input node with `label` (`TRANSLATION_LITERAL`) and `required` (`JSON_LITERAL` true): works on both paths; the label shows the required mark.
- `VALUE_SET` on blur, then a click on Save: the state is set before the Save script or `EXECUTE` runs (both paths).
- Path A `sys_ux_event` rows with `event_name`, `label`, `description`, `props`, `required_translations`, `schema_version`: import clean, read back clean, both events fire.
- Path C `sn_uxf.DATA_OP_FAILED` mapped to a client script: builds and installs clean, no editor warning. Not proven at run time (no failure).
- Path A "modal closes also on `ok: false`": not tested (no `ok: false` answer on path A).
- Scoped broker insert into Global `incident` (path C): works for admin; three `sys_scope_privilege` rows "Allowed" made on first use (`GlideRecord.insert`, `incident` Create, `GlideRecord.setValue`).
- Non-admin `itil` write and `canvas_user` "Access Denied" (both answers): not run, because testers do not impersonate. The plan's final impersonation step covers only T10 and T12.
- Success message: neutral outlined, not green (both paths), as the answers said.

## Notes
- Editor (B): both pages show 1 warning, "This data broker is not eligible for early evaluation" (Performance), on the `EXPLICIT` writing broker. Not a repair prompt. DATA-016 names this warning only for read resources.
- The path A editor first stayed a blank white page for about 90 s while many testers loaded the editor; a reload opened it in under 30 s.
- Path A console: one exception from `uxab/shell-bundle.jsdbx` ("Cannot set properties of null (setting 'textContent')") at 01:41:35; it is in the shell bundle, not in the page, and the page worked. Path C: no console error.
- N: only the empty Save was tested. Text without the "UIBM X4" prefix was not typed (test-data rule).

## Prompt problems found
| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T4-v14-1 | The editor warning "not eligible for early evaluation" is expected for an `EXPLICIT` writing broker too; DATA-016 and the editor check say it only for read resources. | DATA-016, 14.3, 14.4 | T4/A, T4/C |
| T4-v14-2 | Where the empty-input check sits decides what the user sees: in a client script the modal stays open; in the broker the modal closes (the close relay runs on `DATA_OP_SUCCEEDED` also for `ok: false`). The prompt does not say this. | 7.6, 13 (P56, P25) | T4/C |
| T4-v14-3 | The access checks in both answers need impersonation, which the shared-session test plan forbids; DATA-028 (non-admin cross-scope write) stays untested for T4. Plan limit, not a prompt error. | 14.3, 14.4, DATA-028 | both |

The generators' own notes (`gen-notes.md`, read after the results were written) list more gaps (no printed write-chain example, no Input node, no `sys_ux_event` path A template). None of them caused a failure here.

## New platform fact
None new. This run confirms the v1.1 to v1.3 facts again (modal with `overrides.layout.version` 3.1.0 renders its children; `sys_scope_privilege` rows made on first cross-scope use).

## Records left on the instance
T4/A: the 17 rows, retrieved set `3b89857e241979c67fcae6f6717904ee`, local set `442f20ba83bc1b10d6401665eeaad3ab`. T4/C: app "UIBM X4 Fluent" `187627502f69568a05071dce1ff6d4a2` (17 rows), three `sys_scope_privilege` rows. Incidents INC0010158 ("UIBM X4 test A") and INC0010164 ("UIBM X4 test C"). No record without the "UIBM" prefix was changed.
