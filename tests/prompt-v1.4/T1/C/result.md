# T1 path C (Fluent), result

Tester run 2026-11-30, about 01:51 to 01:53 Denver. dev435256, UI Builder 30.1.12. `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi` in `project/`.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Has the free-scope check (FLU-043): `sys_app` and `sys_scope` for `x_906694_uibm_x1` / "UIBM X1 Fluent" returned 0 rows. Company code 906694. Path check found only the Global `uibm-x1` row of T1/A, which the answer correctly calls no clash. `itil` exists. UI Builder 30.1.12. |
| I | PASS | Build "completed successfully", no ERROR, no `author_elective_update/`; `check_page.py dist/built-records.json` clean (12 records). Install "Installation completed" (rollback context `dbc1b4ba83fc1b10d6401665eeaad365`). No "Duplicate entry" in syslog. `sys_metadata` of scope `00c92fb4c99ffc492b89f3938897e453`: 12 rows (as the answer says). |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02: the role row made by `Acl()` under its own sys_id `f013f988eebe449d81176dbeafe08584`, role `itil`; expected), RESULT clean. `bundles` `[]`, screen `event_mappings` `[]`, `heading_1` has only `label`, `level`. ACL `x.906694.uibm-x1.*` active, allow, admin_overrides; role `itil`. |
| R | PASS | `/x/906694/uibm-x1/home`: H1 "Hello from X1" (1512x30). No console error. |
| B | PASS | Opens with no repair prompt; tree Body > Heading 1. Banner: "Different application scope. The page is in UIBM X1 Fluent." with "Edit in original scope" (not pressed). Save disabled. |
| S | not run | Path C. |
| N | not run | Needs impersonation. |

## The answer's untested guesses
- None in the shape. The FLU-043 check for a free scope: works (0 rows).

## Hand fixes
None.

## Prompt problems found
- Tool, small: the V02 note of `verify_readback.py` prints an empty value: "bound to role 282bf...469, not : Acl() finds the role by name". The text after "not" is empty because the record list has the role by name. Not a fail. (tools, `verify_readback.py`.)
