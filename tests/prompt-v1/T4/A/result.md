# T4 path A result (UIBM P4 Create, update set XML)

**Status: FAIL (R).** I PASS, Q PASS, R FAIL (needed one hand fix), B PASS with a note, N PASS (after the hand fix), S not run.
dev435256, UI Builder 30.1.12, admin, 2026-11-29 about 10:30 to 11:10 Denver. Tester for T4 to T6.

## Pre-flight (reads)
- Path free: no `sys_ux_page_registry` row with path `uibm-p4` before the import.
- `api_name` free: no `sys_ux_data_broker` row like "UIBM P4".
- Role: `sys_user_role` `itil` = `282bf1fac6112285017366cb5f867469` (the default in the answer is right).
- Version: `sys_store_app` is 403 to the now-sdk query (Table API ACL); not read. Taken as 30.1.12 from earlier tests.

## I
Upload of `tests/prompt-v1/T4/A/uibm_p4_create.xml` (upload.do, retrieved set `d586b2b864e49ac7da928c9d2c064839`), Preview: Succeeded, 0 `sys_update_preview_problem` rows, Total 16. Commit: "Succeeded in 1 Second". Local update set `a750a1ea83fc9710d6401665eeaad3c9` (complete): 16 `sys_update_xml` rows; `sys_update_set_log` 18 rows, all status Info, none Error.

## Q
Ran the answer's read-back commands (alias `pdi`) into `readback/`, then `python3 -I prompt/tools/verify_readback.py tests/prompt-v1/T4/A/records.json tests/prompt-v1/T4/A/readback/ --alias pdi`: 0 errors, 0 warnings, RESULT clean.

## R
`/now/uibm-p4/home`: the button "New incident" shows; no console error.
- Click "New incident": a modal with the header "New incident" opens (the relay `MODAL_SELECTED_RELAY_<page>` and the screen mapping work), **but the modal body is empty**. DOM: `now-input` (input_1) and `now-button` (button_2) exist inside the hoisted `sn-layout`, both 0x0 px. Save cannot be clicked. **R = FAIL.**
- Cause (found by comparing with UIBT-35, the tested modal): the Custom modal node's `overrides.layout` has no `"version": "3.1.0"`. UIBT-35 had it.
- **Hand fix 1** (for learning, after the FAIL): Table API PATCH of `sys_ux_macroponent` `4c8e1bada33fd15ec7d2d9814e66415a`, field `composition`: added `"version": "3.1.0"` to `custom_modal_1.overrides.layout`. Nothing else changed. (Global, written into the session's current update set; `sys_mod_count` 0 -> 1.)
- After the fix: the modal shows the field "Short description *" and the button "Save". Typed `UIBM P4 test A1`, clicked Save: the modal closes and a message "Incident INC0010105 was created." shows (it appears about 1 to 2 seconds after the click). `incident` `INC0010105` (`fd4121a28330d710d6401665eeaad35a`), short description `UIBM P4 test A1`, exists. The message has a neutral (outlined) look, not green as the answer said.

## N (after hand fix 1)
Opened the modal again, left the field empty, clicked Save: the field shows "Field is required" (from `required`), the modal closes, and a red message "No incident was created: the short description is empty" shows. No new incident.

## B (on the unfixed row)
Editor `/now/builder/ui/edit/experience/93b883e1cb91273f52cfd8d13d6bba3c/b264d1097daa2dad45082ab7f2f5f69e/2c56db132187c4dfa19ad931b3d22e6f`: opens, no repair prompt, Save disabled. Tree: Overlays > Modals > Custom modal 1 > **"input_1" > Input 1** (with its slots) and **"button_2" > Button 2**; Body > Button 1. Data resources: Create Incident 1. Client scripts: both. The extra group nodes "input_1" and "button_2" are the same symptom as the runtime failure (the editor reads a layout with no `version` differently). The header shows a warning badge "1" (not opened). No Save pressed.

## S
Not run. With no change, Save in UI Builder stays disabled; I made no editor change, so no Save diff.

## The answer's untested guesses
| Guess | Result |
|---|---|
| Relay `sys_ux_event` row with ten props of chosen types | Worked: modal opens and closes. |
| Screen `event_mappings` relay -> `sn_canvas_core.MODAL_SELECTED` from the words of F.3 | Worked. |
| Custom modal node with only `size` | Opens; body empty until `overrides.layout.version` was added (the missing key, not the missing props, was the cause). |
| Input `label` and `required` | Worked (label shown, required marker and "Field is required"). |
| `NOW_INPUT#VALUE_SET` on blur, before the Save click | Worked: the click on Save sent the typed value. |
| Mutating transform broker for the number | Worked; number in `event.payload.data.output`. |
| `sn_uxf.DATA_OP_FAILED` for failure | Not seen (no broker failure happened); the `ok:false` path showed the error message from the success handler. |
| Two targets on Save (EXECUTE then close relay) | Worked. |

## Prompt findings
- LAY-003! / Section 13.3 item 11 say "always write `version` in `layout`" but are read as the page `layout` only. A node's `overrides.layout` without `version` renders the children 0x0 (modal and Container). The rule and the check tool must cover `overrides.layout` too; Section 7.x has no printed container/modal `overrides.layout` example (see G10, G24).
- `check_page.py` / `check_update_set.py` did not flag the missing `overrides.layout.version`.

## sys_ids created
All rows of the plan table in `answer.md` (16 rows, the sys_ids as written) plus:
| Table | sys_id |
|---|---|
| `sys_remote_update_set` | `d586b2b864e49ac7da928c9d2c064839` |
| `sys_update_set` | `a750a1ea83fc9710d6401665eeaad3c9` |
| `incident` | `fd4121a28330d710d6401665eeaad35a` (INC0010105, "UIBM P4 test A1") |

## Deviations from the answer's steps
- Version pre-flight not readable (403 on `sys_store_app` by API).
- Access checks as itil-only / canvas_user-only users not run (no impersonation allowed).
