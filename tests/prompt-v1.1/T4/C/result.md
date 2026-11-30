# T4 path C result (UIBM Q4 Create, Fluent, prompt v1.1)

**Status: FAIL (R).** I PASS, Q PASS, R FAIL (Save does nothing; fixed by hand to learn), B PASS, N PASS (no incident), S not run.
dev435256, UI Builder 30.1.12, admin, 2026-11-29 about 15:03 to 15:14 Denver. Tester for T4 (v1.1).

## Pre-flight (answer's table, all reads)
| # | Check | Result |
|---|---|---|
| 1 | `sys_scope` `scope=sn_ui_builder` | `30.1.12` |
| 2 | `glide.appcreator.company.code` | `906694` |
| 3 | registry path `uibm-q4` | no row |
| 4 | broker `api_name` / name | no row |
| 5 | role `itil` | one row, Global, `282bf1fac6112285017366cb5f867469` |
| 6 | `sys_db_object` `name=incident` | `create_access` true, but `access` is **empty** (not "public" as expected), `caller_access` empty. The dictionary default of `access` is "public". I went on, because the answer's check 11 covers a refused write; the write later worked. |
| 7 | scope `x_906694_uibm_q4` | no row |
| 8 | the three components | 3 rows |

## I (install)
In `project/`: `npm install` (fine), `npx now-sdk build -a pdi`: "Build completed successfully"; `grep ERROR build.log`: nothing; no `dist/app/author_elective_update/`; 19 files in `dist/app/update`; `xml_to_records.py` + `check_page.py built.json`: 0 errors, 0 warnings, 1 note (P17 overlay), RESULT clean.
`npx now-sdk install -a pdi` (15:04): "Installation completed"; rollback context `04cdda2a83f4d710d6401665eeaad389`.
Check 2: `syslog` "Duplicate entry" in the last 30 min: none. Check 3: `sys_metadata` `sys_scope=f87070c997e263590b1d2b4ce20f0636`: **19** rows (13 records + 2 ACLs + 2 ACL role rows + 2 `sys_module`) = expected.

## Q (rows as written)
`verify_readback.py tests/prompt-v1.1/T4/C/records.json tests/prompt-v1.1/T4/C/readback --alias pdi`: 0 errors, 0 warnings, 2 notes (V02: the two ACL role rows have the `Acl()` sys_ids `a3ddd4d4...` and `39a0dfd6...` and name `itil`, as the answer said), **RESULT: clean**.
Checks 5 and 6: both ACLs active, `admin_overrides` true, allow; `x.906694.uibm-q4.*` read and `415f8152...` execute; both role rows `itil`.

## R (runtime, admin)
- `/x/906694/uibm-q4/home`: one button "New incident"; no console error.
- Click "New incident": modal "New incident" with "Short description *" and "Save". Sizes: `input_1` 486x50, `button_2` 486x32 (not 0x0). The relay row and the screen mapping work.
- **Save does nothing.** Typed `UIBM Q4 test C`, clicked outside, clicked Save: no message, the modal stayed open, no server call result, no incident (query `short_descriptionSTARTSWITHUIBM Q4` still showed only INC0010111 of path A). Empty Save: also no message (the script should show a warning). No console error at all. **R = FAIL.**
- Cause: each of the three `sys_ux_client_script` rows begins with a top-level helper `function note(api, id, status, icon, text) {...}` and only then `function handler(...)`:

  ```js
  function note(api, id, status, icon, text) { api.emit('NOW_UXF_PAGE#ADD_NOTIFICATIONS', ...); }
  function handler({api, event, helpers, imports}) { ... }
  ```
  The runtime does not run `handler` in this form; the script fails with no message (the next target of the mapping still runs, as SCR-001! says for a failing script target).

### Hand fixes (for learning, after the FAIL)
Table API PATCH with `sysparm_transaction_scope=f87070c997e263590b1d2b4ce20f0636`, field `script`: the helper `note` moved **inside** `handler`, nothing else changed.

| # | Row | Before | After |
|---|---|---|---|
| 1 | `sys_ux_client_script` `12f47685eaa24bd7919d757280fc7caa` "Save incident" | helper before `handler` (mod count 0) | helper inside `handler` (mod count 1, 15:12) |
| 2 | `sys_ux_client_script` `6b32955295b443ce9e238fa02c14cb08` "Show new number" | same | same fix (15:13) |
| 3 | `sys_ux_client_script` `18e1aa279ac7406b89dccc276a997109` "Show failure" | same | same fix (15:13) |

The platform put the three changes into a new update set "Default" of the application (`627f92a68378d710d6401665eeaad335`, in progress). The session's current application (Global) and update set (Default [Global]) did not change.

Results after each fix (this proves the cause two times):
- After fix 1 only: empty Save shows the warning 'The short description must start with "UIBM Q4". Type it, then click Save.' (yellow, with icon). `UIBM Q4 test C` + Save: the modal closes and incident **INC0010112** (`939f9aa68378d710d6401665eeaad3cd`) is made, but **no** success message shows, because "Show new number" still had the helper first.
- After fixes 2 and 3: `UIBM Q4 test C2` + Save: modal closes, message "Incident INC0010113 was created." (neutral outlined, check icon).
- The cross-scope insert from `x_906694_uibm_q4` into Global `incident` works; the platform made three `sys_scope_privilege` rows (incident create, `GlideRecord.setValue`, `GlideRecord.insert`), all "allowed".

## N (negative)
Empty Save before the fix: no incident (the script did not run at all). After fix 1: the warning shows and no incident. N = PASS for "empty Save makes no incident"; the warning message needed fix 1.
Check 10 (text without the prefix) not run (test-data rule).

## B (editor, read-only)
- The answer's URL with route name `home` (`.../31b95b2dde154b80af2ea8371b15fa91/home/8932d5bb...`) is the same problem as T4/A (goes to the overview). Opened with the route sys_id: `/now/builder/ui/edit/experience/31b95b2dde154b80af2ea8371b15fa91/a194364fe741437fbc0dcb5592538a5c/8932d5bb90b745f381248e91fa47193b` (after the hand fixes; they change only script text).
- No repair prompt; banner "Different application scope. The page is in UIBM Q4 Fluent." with "Edit in original scope"; Save disabled; warning badge "1". Tree: Overlays > Modals > Custom modal 1 > Input 1 and Button 2; Body > Button 1; **no extra group node**. Data resources: UIBM Q4 Create incident 1; client scripts listed. No Save pressed. B = PASS.

## S
Not run (the answer says skip S on path C).

## The answer's untested guesses
| Guess | Result |
|---|---|
| 1. Relay `sys_ux_event.props` (ten 7-key entries) and the screen mapping wrapper | Works: the modal opens and closes. |
| 2. Cross-scope insert into `incident` (DATA-028) | Works for admin; 3 `sys_scope_privilege` rows "allowed" are made on first use. Pre-flight 6 expected `access` = public, but it is empty on this instance. |
| 3. Close the modal on `DATA_OP_SUCCEEDED` | Works (it also ran while the result script was still broken). |
| 4. `VALUE_SET` on blur | Works with a click outside before Save. |
| 5. `Acl()` with `description` | Builds and installs clean; rows as expected. |
| 6. 10-key event targets with `clientTransformScript` "" and `interaction` null | Run (button_1, input_1, data mappings work). |
| Input not cleared after Save | Not checked. |
| Access as `itil`-only / no-role user (check 13) | Not run (no impersonation). |

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| C-1 | **A page client script must not start with another function before `handler`.** The prompt (Section 3 `sys_ux_client_script` table, SCR-002!, Appendix G) shows only `function handler(...) {...}` but never says that a top-level helper before it breaks the script. The model wrote a shared helper `note()` above `handler` in all three scripts; the click then does nothing, with no console error. Fix: add to SCR-002! "the script is one `function handler` and nothing else at top level; put helpers inside `handler` or in a client script include (P18)", and make `check_page.py` flag any script text that does not start (after comments) with `function handler`. | 3 (client script table), SCR-002!, Appendix G, P18, tools (`check_page.py`, `to_fluent.py` page checks) |
| C-2 | Editor URL `<route>` must be the route sys_id, not the route name (same as A-1). | 14.3, 14.4, EXP-015 |
| C-3 | Pre-flight 6 expects `sys_db_object.access` = "public" for `incident`; it is empty on this instance and the cross-scope create still works. Say "public or empty". | 10 (cross-scope), DATA-028, 14.5 |

## sys_ids created
All rows of `dist/app/update` (19, sys_ids as built), plus:
| What | sys_id |
|---|---|
| app `x_906694_uibm_q4` | `f87070c997e263590b1d2b4ce20f0636` |
| rollback context | `04cdda2a83f4d710d6401665eeaad389` |
| update set "Default" of the app (hand fixes) | `627f92a68378d710d6401665eeaad335` |
| `sys_scope_privilege` x3 | made by the platform on the first insert |
| `incident` | `939f9aa68378d710d6401665eeaad3cd` (INC0010112, "UIBM Q4 test C", after fix 1), INC0010113 ("UIBM Q4 test C2", after fixes 2 and 3) |

Added in this folder: `readback/`, and in `project/`: `node_modules/`, a new `build.log`, `install.log`, `dist/`, `built.json` (rebuilt).
