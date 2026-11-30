# T2 path C (Fluent), result

Tester run 2026-11-30, about 11:57 to 12:00 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 0 (FLU-043): `sys_app` and `sys_scope` for `x_906694_uibm_m2` / "UIBM M2 Fluent": both empty. Registry: one row with path `uibm-m2`, in **Global** (the T2/A experience, 3 minutes old): the answer says a Global row is no clash, right. `itil` exists. |
| I | PASS | The answer says `npm install` is done (node_modules was there), so I did not run it. `npx now-sdk build`: success, no ERROR, no `author_elective_update/`, 14 files, `check_page.py` on the build clean. `npx now-sdk install -a pdi` at 11:58:27: "Installation completed". syslog "Duplicate entry": none. `sys_metadata` of the scope: 14 rows (as the answer says). |
| Q | PASS | `readback-commands.txt` (10 commands, `-a pdi`), then `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02 for the ACL role row), RESULT clean. ACL `1d5169e504d347339560e9bf095ab28a` `x.906694.uibm-m2.*`: active, read, allow, admin_overrides true. Page: heading `label` + `level`; buttons `label` only; `bundles` `[]`; screen `event_mappings` `[]`. |
| R | PASS | `/x/906694/uibm-m2/home`: 0; "+" x2 = 2; "−" x3 = -1. No console error. (The first screenshot after 5 s was white; at 10 s the page was there.) |
| B | PASS | Editor URL from the answer: no repair prompt; tree Heading 1, Button 1, Button 2, no extra group node. Banner: "Different application scope. The page is in UIBM M2 Fluent." with "Edit in original scope" (not pressed). Save disabled. Not saved. |
| S | not run | path C; answer says skip |
| N | not run | final step of the plan |

Buttons (H.3): only `label`, no `variant` (default secondary). v1.5 wrote `variant` "primary"; this answer keeps the default. Both are allowed.

## The answer's untested guesses
- Proposed values for "scope taken": `x_906694_uibm_m22` / "UIBM M2 Fluent 2". Not needed (scope free).
- "A reload shows 0 again": not checked by reload, but the count is client state only (no data). Not a check letter.

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
App `010e3c936617a300f7255d4965913afb` "UIBM M2 Fluent", 14 rows (15 after T11/C). Files added: `readback/`, `readback-before-T11/`, `project/build.log`, `project/install.log`.
