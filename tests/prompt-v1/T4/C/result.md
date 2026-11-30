# T4 path C result (UIBM P4 Create, Fluent)

**Status: FAIL (R).** I PASS, Q PASS, R FAIL (same hand fix as path A), B not run on this run (run on T5/C), N not run here (run on T4/A), S not run.
dev435256, UI Builder 30.1.12, admin, 2026-11-29 about 10:40 to 11:10 Denver.

## Pre-flight (reads)
Path `uibm-p4` free (before the A import too); no `api_name` like "UIBM P4"; role `itil` exists (one row); `glide.appcreator.company.code` = `906694`. Version not readable (403 on `sys_store_app`).

## I
In `tests/prompt-v1/T4/C/project`: `npm install` (ok), `npx now-sdk build -a pdi` (exit 0, "Build completed successfully", no `ERROR` in `build.log`), `dist/app/author_elective_update/` absent, `npx now-sdk install -a pdi` (exit 0, "Installation completed"). App `sys_app` `fdb77968c75af6c6d9e99ee2106fef2b` ("UIBM P4 Fluent"), rollback context `9ff165e68330d710d6401665eeaad3e9`. `syslog` "Duplicate entry" in the last 20 minutes: none. One error-level syslog row "Could not find sys_plugins record for x_906694_uibm_p4: no thrown error" (the same row appears for every x_906694_uibm_p* install of the other testers; harmless).

## Q
Read-back commands of the answer (alias `pdi`) into `readback/`, then `verify_readback.py`: 0 errors, 0 warnings, 2 notes (the two `sys_security_acl_role` rows exist under sys_ids that `Acl()` chose: `fb7a4ead715e457d83336c77e657a8f3`, `2b77362b87724714af5591ffa3fefeb8`). RESULT clean.

## R
`/x/906694/uibm-p4/home`: button "New incident" shows. Click: modal "New incident" opens, **body empty** (same as path A: Custom modal `overrides.layout` has no `version`). **R = FAIL.**
- **Hand fix 1** (for learning): Table API PATCH with `sysparm_transaction_scope=fdb77968c75af6c6d9e99ee2106fef2b` of `sys_ux_macroponent` `8ed5392bd2bd1c2f2264dbf4d4ea6127`: added `"version": "3.1.0"` to `custom_modal_1.overrides.layout`. (The session's current application was not changed.) A later `now-sdk install` from the unchanged source would undo this.
- After the fix: typed `UIBM P4 test C1`, Save: message "Incident INC0010106 was created.". So the cross-scope write (DATA-028 guess: a broker in `x_906694_uibm_p4` inserting into Global `incident` with `GlideRecordSecure`) **works** for admin.

## B, S, N
B was run on T5/C (same build path) to save time; S not run (Save stays disabled without a change, and Fluent rows need "Edit in original scope"). N was run on T4/A with the same broker script.

## A/C clash on the registry path
Both runs write `sys_ux_page_registry.path` = `uibm-p4` (A: `93b883e1cb91273f52cfd8d13d6bba3c`, Global; C: `efb44b7f02ba37fc1a9e848507bdc5bb`, scope `fdb77968...`). The install took both (no path check runs, trap 12 of 13.20). At runtime there is no clash: `/now/uibm-p4/home` still opens the A page and `/x/906694/uibm-p4/home` the C page. Prompt finding: say whether two experiences may share a `path` value when one is `/now/` and one is `/x/<code>/` (G12): on this instance they can.

## Untested guesses
Same list as T4/A (relay, mapping, input props, VALUE_SET on blur, broker number): all worked after the hand fix. FLU-012 (non-admin access) not tested (no impersonation). DATA-028: worked (see R).

## sys_ids created
The 17 rows of the plan table in `answer.md` (role rows under the `Acl()` sys_ids above), app `fdb77968c75af6c6d9e99ee2106fef2b`, `incident` INC0010106 ("UIBM P4 test C1").
