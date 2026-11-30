# Prompt v1.6 rerun, test T4: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. About 11:40 to 11:49 Denver time. Path A: upload, Preview, Commit in a new Chrome tab of my own (closed at the end). Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py` with `--alias pdi`. Details in `T4/A/result.md` and `T4/C/result.md`. The session's current application and update set were Global and "Default [Global]" the whole time; I did not change them. No impersonation. No hand fix.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T4/A | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | 18 rows, preview 0 problems, log 20 rows all Info. Modal shows the field (`now-input` 486x50) and Save (host 486x32). "UIBM M4 test A" made INC0010176 and the message shows the number. Empty Save: red message, modal stays open, no incident. |
| T4/C | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | Build and install clean, 18 rows in the app scope (as the answer said). Modal shows the field (486x50) and Save (486x32). "UIBM M4 test C" made INC0010177 and the message shows the number. Empty Save: red message, no incident. Editor banner: "Different application scope. The page is in UIBM M4 Fluent." with "Edit in original scope"; Save off. |

Pre-flight: all checks of both answers gave the expected result (version 30.1.12, `itil` = `282bf1fac6112285017366cb5f867469`, path, `api_name`, names, events, scope and app name all free, the 4 components exist).
Saved command files (`T4/A/readback_commands.sh`, `T4/C/verify_commands.txt`): every command has `-a pdi`; no placeholder, no invented alias.

## Compared with v1.0 to v1.5

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | Change |
|---|---|---|---|---|---|---|---|---|
| T4/A | FAIL (R): empty modal | PASS | PASS | PASS | PASS | PASS | PASS | **Same** as v1.1 to v1.5; better than v1.0. No regression. |
| T4/C | FAIL (R) | FAIL (R): helper before `handler` | PASS (run C2) | PASS | PASS | PASS | PASS | **Same** as v1.2 to v1.5; better than v1.0 and v1.1. No regression. |

Small differences from v1.5, not regressions: path A has 18 rows (v1.5: 17; now one more client script, "Show create failure", and a `DATA_OP_FAILED` mapping); path C has 18 app rows (v1.5: 20; two client scripts instead of four, and the Input `value` is not bound to state). The v1.5 alias problem (invented alias `uibm-y4-pdi` in `verify_commands.txt`) is gone: v1.6 writes `-a pdi`.

## Hand fixes
None.

## The answers' untested guesses, and how they came out
- Both: a mutating transform broker that inserts the incident and returns `{ok, number, sys_id}`, with a `DATA_OP_SUCCEEDED` mapping on the data entry: works.
- Path A: `canCreate()` in the broker: works for admin.
- Path A: `sys_ux_event` page-event rows written with `description`, `event_name`, `label`, `props`, `required_translations`, `schema_version`: import clean and fire (open and close).
- Path C: closing the modal by a relay `EVENT` target in the data entry's `DATA_OP_SUCCEEDED` mapping (form 2): works.
- Path C: "Set client state" from the Input `VALUE_SET` with a `MAP_CONTAINER` payload: works.
- Both: Input `label` as `TRANSLATION_LITERAL` and `required` as `JSON_LITERAL` true: label shows with the required star.
- Both: `VALUE_SET` on blur, then a direct Save click: works.
- Path C: cross-scope insert into Global `incident` (admin): works; 3 `sys_scope_privilege` rows "allowed" (same as v1.5).
- Not tested: `DATA_OP_FAILED` (no forced failure), Save as an `itil`-only user (no impersonation in this rerun), old Input text on the next open (path A).

## Prompt problems found

| # | Problem | Section | Run |
|---|---|---|---|
| T4-1 | Minor. "No console error" in the run-time check does not say how to treat errors from the platform header bundles. On path A two errors came from `shell-bundle.jsdbx` ("Cannot set properties of null (setting 'textContent')") around the Save, while the page worked. Suggest: judge only errors from the page's own scripts and components. No letter changed. | 14 (CHECKS_AFTER_APPLY) | T4/A |
| T4-2 | Minor, platform. The first editor open (path A) stayed on "Loading..." for more than 2.5 minutes while other testers had UI Builder open; one reload opened it in about 30 s. A line "if the editor stays on Loading for more than 2 minutes, reload once" would help. | 14.3, 14.4 | T4/A |

The generators' own notes (read after the results) list gaps in the prompt that did not cause a failure here: the tested PV1-T4 broker script and the `DATA_OP_SUCCEEDED` mapping are not printed (P40, Section 7.6); no path A `sys_ux_event` template; no printed Input node (H.3); no rule which modal form to use on path C (7.6, EVT-027); FLU-043 rename list misses the relay `apiName`. All their guesses worked on the instance.

## New platform facts
None new. (Confirmed again: a mutating transform broker in an `x_` app makes 3 `sys_scope_privilege` rows on the first admin insert into Global `incident`.)

## Records left on the instance
T4/A: the 18 rows, retrieved set `b99cfe505f81d6c15efaf83fb94d8029`, local set `6ff8f67a83709b10d6401665eeaad317`. T4/C: app `c28e68af0118afb9684c9751c00ca6c6` "UIBM M4 Fluent" (18 rows), rollback context `0dc8f6f683709b10d6401665eeaad3a2`, three `sys_scope_privilege` rows. Incidents INC0010176 ("UIBM M4 test A") and INC0010177 ("UIBM M4 test C"). No record without the "UIBM M4" prefix was changed. `node_modules` under `T4/C/project` deleted after the run (rebuild with `npm install`).
