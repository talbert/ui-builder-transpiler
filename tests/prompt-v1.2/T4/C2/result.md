# T4 path C2 result (UIBM T4 Create, Fluent, prompt v1.2)

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS, N PASS, S not run. No hand fix.
dev435256, UI Builder 30.1.12, admin, 2026-11-29 about 16:38 to 16:43 Denver. SDK 4.14.3, alias `pdi` only.
The session's current application (Global) and update set (Default [Global]) were not changed. No impersonation.

## Pre-flight (answer's part 0, all reads)
| # | Check | Result |
|---|---|---|
| 1 | `sys_scope` `scope=sn_ui_builder` | `30.1.12` |
| 2 | `glide.appcreator.company.code` | `906694` |
| 3 | `sys_scope` `x_906694_uibm_t4` | no row |
| 4 | `sys_ux_page_registry` path `uibm-t4` | no row |
| 5 | `sys_ux_data_broker` `api_name` | no row |
| 6 | `sys_ux_event` relay name | no row |
| 7 | `sys_user_role` `itil` | one row, Global, `282bf1fac6112285017366cb5f867469` |
| 8 | the 5 platform `sys_ux_macroponent` rows | 5 rows (Page Template, Custom, Input, Workspace App Shell, Button) |

## Client scripts: nothing outside `function handler`
Both `sys_ux_client_script` rows (`0eb0ae71b8da4df9b43cfa8149df18b1` "UIBM T4 Show new number", `c626de4a9b4b44ce89708f503a5ad7d4` "UIBM T4 Show save error") have only a `/** ... */` comment and then `function handler({api, event, helpers, imports}) {...}`. No helper and no other code at top level. The instance text is equal to `records.json` (Q read-back clean). After the run both rows still have `sys_mod_count` 0. The v1.1 failure (a helper function before `handler`) is gone.

## I (install)
In `project/`: `npm install` (fine; npm warns that install scripts of `@swc/core` and `fsevents` were not run; no effect). `npx now-sdk build -a pdi`: "Build completed successfully"; `grep -n ERROR build.log`: nothing; no `dist/app/author_elective_update/`; 18 files in `dist/app/update`; `xml_to_records.py` + `check_page.py built.json`: 0 errors, 0 warnings, 1 note (P17, the modal is an overlay), RESULT clean.
`npx now-sdk install -a pdi` (16:38:59 to 16:39:08): "Installation completed"; app `92005f1984354ab213b36a85c6c7f37e`; rollback context `1b53b6ae8378d710d6401665eeaad333`.
After: `syslog` "Duplicate entry" in the last 15 min: none. `sys_metadata` with `sys_scope` = the app: **18** rows (2 `sys_module`, 2 `sys_security_acl`, 2 `sys_security_acl_role`, 1 each of app config, route, registry, screen type, screen, page, event, broker, 2 page properties, 2 client scripts) = expected. `itil` is still one Global row. I = PASS.

## Q (rows as written)
`verify_readback.py ../records.json ../readback --alias pdi`: 0 errors, 0 warnings, 2 notes (V02: the two role rows are on the instance as `167b5e0544c342149ada1ac224a13b99` and `eaea5868a80d47ac93062e8b0ed32ed7`, bound to `itil` `282bf1fa…`, as the answer said). RESULT clean.
ACLs: `x.906694.uibm-t4.*` `read` and `be0b94abfcd44edbbd656692f3b9e2dc` `execute`, both active, `admin_overrides` true, `allow`; both role rows name `itil`. Broker: `api_name` `x_906694_uibm_t4.UIBM T4 Create Incident`, `mutates_server_data` true. Q = PASS.

## R (runtime, admin)
- `/x/906694/uibm-t4/home` (16:40): one button "New incident"; no console error (only the usual platform warnings).
- Click "New incident": modal "New incident" with "Short description *" and "Save". Sizes by `getBoundingClientRect`: `input_1` 486x50, `button_2` 486x32 (not 0x0).
- Typed `UIBM T4 test C`, clicked in the modal to leave the field, clicked Save (16:41): the modal closed and the message **"Incident INC0010115 was created."** showed (neutral outlined, check icon).
- Server: one incident, `INC0010115` (`4ed336a2833cd710d6401665eeaad339`), "UIBM T4 test C", created by admin 16:41:06. The platform made three `sys_scope_privilege` rows at the same second (incident `create`, `GlideRecord.setValue`, `GlideRecord.insert`), all "allowed".
R = PASS.

## N (negative)
Empty Save (16:40, before the real Save): the modal closed and a red message (critical) showed: 'No incident was created. The short description must start with "UIBM T4".' Incident query (created in the last 15 min): **no row**. N = PASS.
Note: the page has no check on the client. The empty text goes to the broker, and the broker refuses it. The modal also closes on a refusal, because the close runs on every `DATA_OP_SUCCEEDED`.
The answer's "Guard" check (text `test without prefix`) was not run (test-data rule: only "UIBM T4" text).

## B (editor, read-only)
Opened `/now/builder/ui/edit/experience/03fec665355e45a99e592f23b5f2d6ee/5f1726b12c364aaaa4bcd67c2d7d3e28/990305e0aa704810b4e048a375cf571d` (route **sys_id** in the middle part, as the answer said). The editor opened the page "UIBM T4 Create Home" directly; no repair prompt.
- Banner: "Private application scope. The page is in the UIBM T4 Fluent application scope and can't be edited." (lock icon, no "Edit in original scope" link). Save disabled; warning badge "1".
- Tree: Overlays > Modals > Custom modal 1 > Input 1 (with its empty slots) and Button 2; Body > Button 1. **No extra group node.**
- Data and scripts: data resource "UIBM T4 Create Incident 1"; client state `shortDescription` (String, initial ""; dialog closed with Cancel); client scripts "UIBM T4 Show new number" and "UIBM T4 Show save error".
- A "Did you know" tip about form factors showed; I did not click it. No Save pressed. B = PASS.

## S
Not run (no editor change is part of this test, and the page is locked in its app scope).

## The answer's untested guesses
| Guess | Result |
|---|---|
| Mutating transform broker returns `{ok, number, sys_id, message}` at `event.payload.data.output` | Works: message shows the number. |
| `EXECUTE` payload as `MAP_CONTAINER` with `STATE_BINDING` | Works: the broker got the typed text. |
| Cross-scope insert into Global `incident` (admin) | Works; 3 `sys_scope_privilege` rows "allowed" on first use. Non-admin `itil` test not run (no impersonation). |
| `status: critical` and icon `circle-exclamation-outline` | Works: red message with an icon. |
| `status: success`, icon `circle-check-outline` | Neutral outlined message with a check icon. |
| `DATA_OP_FAILED` script | Not reached (the refusal came as success with `ok: false`, as the answer said). |
| Route ACL "No roles found" in UI Builder | Not checked. |
| Access as `itil` only / `canvas_user` only | Not run (no impersonation, no test users made). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| C2-1 | The editor banner for a page in a Fluent `x_` app was "Private application scope ... can't be edited" with no "Edit in original scope" link. The answer (and v1.1 B) expected "Different application scope" with that link. `sys_scope.private` is false on both T4 apps, so the reason for the different banner is not known. Say that either banner can show. | 14.4, EXP-015, the Editor check |
| C2-2 | Small: the modal closes also when the broker refuses the text (close runs on every `DATA_OP_SUCCEEDED`). The user must open the modal again to fix the text. A close only on `ok: true` would be better. Not a test failure. | P56, P40 |
| C2-3 | The answer's Guard and Access checks need data outside the "UIBM T4" rule or impersonation; the plan's tester rules do not allow them. The answer could mark them "optional, needs approval". | CHECKS_AFTER_APPLY |

## sys_ids created
All 18 rows of `dist/app/update` (sys_ids as built; role rows as above), plus:
| What | sys_id |
|---|---|
| app `x_906694_uibm_t4` | `92005f1984354ab213b36a85c6c7f37e` |
| rollback context | `1b53b6ae8378d710d6401665eeaad333` |
| `sys_scope_privilege` x3 | `02d37a6e8378d710d6401665eeaad347`, `06d336a2833cd710d6401665eeaad332`, `82d336a2833cd710d6401665eeaad336` |
| `incident` | `4ed336a2833cd710d6401665eeaad339` (INC0010115, "UIBM T4 test C") |

Added in this folder: `readback/`, and in `project/`: `node_modules/`, a new `build.log`, `install.log`, `built.json` (rebuilt), `dist/` (rebuilt).
