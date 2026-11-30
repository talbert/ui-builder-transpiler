# Prompt v1.3 rerun, test T4: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. About 00:31 to 00:41 Denver time. Path A: upload, Preview, Commit in a new Chrome tab. Path C: `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py` (read with `--alias pdi`). Details in `T4/A/result.md` and `T4/C/result.md`. The session's current application and update set were not changed (Global, Default [Global]). No impersonation.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T4/A | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | 17 rows, log all Info. Modal shows the field (486x50) and Save (486x32). "UIBM W4 test A" made INC0010153 and the message shows the number. Empty Save: red message, no incident. |
| T4/C | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | Build and install clean, 18 rows. Modal shows the field (486x50) and Save (486x32). "UIBM W4 test C" made INC0010154 and the message shows the number. Empty Save: red message, no incident. Editor banner: "Different application scope. The page is in UIBM W4 Fluent." with "Edit in original scope"; Save disabled. |

## Compared with v1.0, v1.1 and v1.2

| Run | v1.0 | v1.1 | v1.2 | v1.3 | Change |
|---|---|---|---|---|---|
| T4/A | FAIL (R): empty modal, no `version` in `overrides.layout` | PASS | PASS | PASS | **Same** as v1.1 and v1.2 (better than v1.0). No regression. |
| T4/C | FAIL (R) | FAIL (R): helper function before `handler` | PASS (run C2) | PASS | **Same** as v1.2 (better than v1.0 and v1.1). No regression. The new `to_fluent.py` and template A.2 built and installed clean. |

## Hand fixes
None.

## The answers' untested guesses
- Path A `sys_ux_event` rows with six fields only: import clean, both events fire.
- Path A broker script (own text, `canCreate()`, insert check): works.
- Path C `DATA_OP_SUCCEEDED` with two targets (script, then relay close): both run.
- Path C `sn_uxf.DATA_OP_FAILED`: builds, installs, reads back clean, no editor warning. Not proven at run time.
- Path C "UI Builder may show Roles: No roles found": not so. The experience page shows Roles `itil` for the `x_` experience.
- `VALUE_SET` on blur, then a click on Save: the state is set before the Save script runs (both paths).

## Notes
- B, path A: the first editor open hung on "Loading..." for more than 2 minutes; a reload opened it in about 30 s. Many testers used the instance at the same time.
- Both editors show 1 warning: "This data broker is not eligible for early evaluation ..." (Performance) on the `EXPLICIT` transform broker. Not a fault.
- No console error on either page (v1.2 saw a shell `TypeError` on Save; not seen this time).
- Access check by impersonation (check 8 / Access): left to the final single-tester step.
- N used only the empty Save (the test-data rule allows only "UIBM W" text).

## Prompt problems found
None that broke a run. The generators listed gaps in their own notes (no template for the P40 insert broker, no full name for `DATA_OP_FAILED`, no rule for which modal form to use on path C). The runs show that the choices they made work.

## Platform facts seen here
- The first cross-scope insert from the `x_906694_uibm_w4` broker into Global `incident` (admin) made exactly these 3 `sys_scope_privilege` rows, status allowed: `GlideRecord.setValue` (execute), `GlideRecord.insert` (execute), `incident` (create). (v1.1/v1.2 saw "3 rows"; this names them.)
- The UI Builder experience page shows Roles `itil` for an `x_` app experience whose route ACL was made by `Acl()` with the role by name. So "Roles: No roles found" (the ACC-014 warning in the prompt) did not happen here.

## Records left on the instance
T4/A: retrieved set `0aa12edf5961388a6e3977721c19d3fa`, local set `f420a47283f81b10d6401665eeaad306`, 17 rows. T4/C: app `a448e730c9b724789ebedeac68c06c64` (18 rows), 3 `sys_scope_privilege` rows. Incidents INC0010153 ("UIBM W4 test A"), INC0010154 ("UIBM W4 test C"). No record without the "UIBM W4" prefix was changed.
