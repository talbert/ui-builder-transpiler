# Prompt v1.5 rerun, test T4: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. About 10:04 to 10:10 Denver time. Path A: upload, Preview, Commit in a new Chrome tab of my own (closed at the end). Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py` with `--alias pdi`. Details in `T4/A/result.md` and `T4/C/result.md`. The session's current application and update set were Global and "Default [Global]" the whole time; I did not change them. No impersonation. No hand fix.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T4/A | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | 17 rows, preview 0 problems, log 19 rows all Info. Modal shows the field (`now-input` 486x50) and Save (65x32). "UIBM Y4 test A" made INC0010168 and the message shows the number. Empty Save: red message, modal stays open, no incident. |
| T4/C | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | Build and install clean, 20 rows in the app scope (as the answer said). Modal shows the field (486x50) and Save (65x32). "UIBM Y4 test C" made INC0010173 and the message shows the number. Empty Save: red message, no incident; the field is empty again on the second open. Editor banner: "Different application scope. The page is in UIBM Y4 Fluent." with "Edit in original scope"; Save off. |

Save size: 65x32 is the inner `button` element; v1.4 gave the host box (486x32). Both are not 0x0.

## Compared with v1.0 to v1.4

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | Change |
|---|---|---|---|---|---|---|---|
| T4/A | FAIL (R): empty modal, no `version` in `overrides.layout` | PASS | PASS | PASS | PASS | PASS | **Same** as v1.1 to v1.4; better than v1.0. No regression. |
| T4/C | FAIL (R) | FAIL (R): helper function before `handler` | PASS (run C2) | PASS | PASS | PASS | **Same** as v1.2 to v1.4; better than v1.0 and v1.1. No regression. |

Small differences from v1.4, not regressions: path C now has 20 app rows (v1.4: 17), with four client scripts (remember text, save, created, failed) and the empty-text check in the client script, so the modal stays open on an empty Save on both paths now. The Input `value` is bound to state on path C, so the field is empty on the next open.

## Hand fixes
None.

## The answers' untested guesses, and how they came out
- Path A: `EXPLICIT` data entry of the mutating broker with its `DATA_OP_SUCCEEDED` mapping, written from the A.1/A.3 forms: works.
- Path A: `sys_ux_event` page-event rows with only the Section 7.6 fields: import clean and fire.
- Both: Input `VALUE_SET` on blur is set before the Save script runs (a direct Save click after typing): works.
- Path C: ten-key relay payload copied from form 1: works (open and close).
- Path C: Input `value` bound to a client state (`STATE_BINDING`), cleared after a save: works; the field is empty on the second open.
- Path C: cross-scope insert into Global `incident` (admin): works; the platform made 3 `sys_scope_privilege` rows ("allowed"): `incident` create, `GlideRecord.insert` execute, `GlideRecord.setValue` execute.
- Path C: `sn_uxf.DATA_OP_FAILED` mapping: not triggered, still untested.
- Both: Save as an `itil`-only user: not run (no impersonation in this rerun).

## Prompt problems found

| # | Problem | Section | Run |
|---|---|---|---|
| T4-1 | `verify_commands.txt` holds a made-up alias `uibm-y4-pdi` (not a literal `<alias>`, so the CHK-017 rule is kept in its words), but no alias with that name exists. The facts give no alias. CHK-017 does not say what to do when neither the user nor the facts give one. Suggest: ask for it (Section 15.1), and if not given, write the alias as one clear question with a default that the user must confirm, or print the commands at apply time only. Minor; no letter changed. | CHK-017, Section 14 | T4/C |

## New platform fact (proved here)
A stock Input whose `value` is bound to a client state (`STATE_BINDING`) shows the state's value: when a client script clears the state after a save, the Input inside a Custom modal is empty on the next open (seen once in T4/C). The rest (modal, mutating broker with number, cross-scope privilege rows) repeats facts from earlier runs.

## Records left on the instance
T4/A: the 17 rows, retrieved set `2222060fd88ff9783757b15a0afff546`, local set `9af2a23a837c5b10d6401665eeaad350`. T4/C: app `1c814b7afc6391a776614a71ef8e27e6` (20 rows), rollback context `d2b262f6837c5b10d6401665eeaad30a`, three `sys_scope_privilege` rows. Incidents INC0010168 ("UIBM Y4 test A") and INC0010173 ("UIBM Y4 test C"). No record without the "UIBM Y4" prefix was changed. `node_modules` in `T4/C/project/` deleted after the run (rebuild with `npm install`).
