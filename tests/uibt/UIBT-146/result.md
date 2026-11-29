# UIBT-146: Workspace client script API (read parts only)

- Date: 2026-11-28. Instance: dev435256. Batch: M-readonly.
- Status: **PARTIAL**. The batch is read-only. The declarative client script action and the UI action of the backlog entry were NOT written, and no button was clicked.
- Letters: Q only (reads). R, B, S, I, F, N not run.
- Tool: `now-sdk query ... -a pdi`. Nothing was written to the instance.
- Method: read every shipped workspace client script and look for the calls that the videos narrate. A shipped script shows the call form that ServiceNow uses. It does not show the object that a callback gets at run time, except where the script itself reads that object.
- Tag for all answers: [PDI].

## Rows read

| File in `reads/` | Query | Rows |
|---|---|---|
| `ui_action_v2.json` | `sys_ui_action`, `client_script_v2ISNOTEMPTY` | 967. Of these, 924 hold only the empty template `function onClick(g_form) {}`; 43 hold code |
| `da_client_script.json` | `sys_declarative_action_assignment`, `client_scriptISNOTEMPTY` | 438 (435 of class `sys_declarative_action_assignment`, 3 of `sys_row_action_assignment`) |

Counts of rows that hold a call:

| Call | `sys_ui_action.client_script_v2` | `sys_declarative_action_assignment.client_script` |
|---|---|---|
| `g_modal.showFields` | 2 | 3 |
| reads `updatedFields` | 2 | 3 |
| `g_modal.confirm` | 3 | 0 |
| `g_form.addInfoMessage` | 6 | 7 |
| `g_form.addErrorMessage` | 7 | 4 |
| `g_form.setValue` | 7 | 0 |
| `g_form.save()` | 6 | 0 |
| plain `alert(` | 1 | 1 |
| arrow function, `const` or `let` | 0 | 2 (both in a scoped application) |

## Open points

### U-0394
- Statement in the monograph: `ch10-actions.md`, section 10.5.3 "Client Script": "`alert()` works in a client script action. `g_form.setValue(...)` and `g_form.save()` work too. One speaker saw no mark for unsaved changes after `g_form.setValue`."
- What the read showed: Shipped scripts use all three. `sys_ui_action` "Close" `4d5a4a29873013002ae97e2526cb0b18` (table `interaction`): `g_form.setValue('state', 'closed_complete'); g_form.save();`. "End Chat" `9dd8a44867103300a0bd35e643415a8b` does the same. `alert(` is in the declarative action "Add Groups" `4433a4b4437d21101f6d73e60db8f2b5` (scope `sn_sub_man`) and in the UI action "Copy" `951a0121c3212100c8b837659bba8ffd` (`getMessage('…', alert)`). No declarative client script on the instance calls `g_form.setValue` or `g_form.save` (0 of 438); the 7 and 6 rows are all `sys_ui_action.client_script_v2`.
- settled: **partly**. The calls exist in shipped workspace code. The missing mark for unsaved changes can be seen only at run time.

### U-0395
- Statement in the monograph: `ch10-actions.md`, section 10.5.3: "The `.then` function gets an object. The value of the first field is in `updatedFields[0].value`. Both code samples come from speech, not from a record."
- What the read showed: Now there are records. Declarative action "Link Documents" `1820e736a34201104daa21be36fcda74` (table `ds_document`, global): `g_modal.showFields({title, fields, size: 'lg'}).then(function(fieldValues) { var selectedDocumentSysId = fieldValues.updatedFields[0].value; …`. Declarative action "Reopen" `05194d0f533152102e4bddeeff7b1298` (scope `sn_sow_inc`): `fieldValues.updatedFields.forEach(function(field) { updatedFields[field.name] = field.value; });`. So the object has an array `updatedFields`, and each entry has `name` and `value`.
- settled: **yes**.

### U-0396
- Statement in the monograph: `ch10-actions.md`, section 10.5.3, the code sample after U-0395 (`g_modal.showFields({ title, fields: [{ type: 'string', name: 'message', label: 'Message', mandatory: true }] }).then(function(response) { … })`), tagged [VID ktoBZ_GBg3I 74:15] [UNSURE].
- What the read showed: The shape matches the shipped scripts. Keys of the options object seen in records: `title`, `size`, `fields`, `cancelTitle`, `confirmTitle`, `cancelType`, `confirmType`, `instruction`, `resizableConfig` (`enableResizable`, `resizableMinWidth`, `resizableMinHeight`). Keys of a field seen in records: `type` (`textarea`, `reference`, `boolean`, `choice`), `name`, `label`, `mandatory`, `value`, `reference`, `referringTable`, `referringRecordId`, `query`, `choices` (`displayValue`, `value`). No shipped script uses the field type `string`.
- settled: **partly**. The call form and the answer object are confirmed by records. The field type `string` of the sample is not in any record.

### U-0397
- Statement in the monograph: `ch10-actions.md`, section 10.5.3: "In a scoped application, modern JavaScript syntax works in these scripts."
- What the read showed: Two shipped declarative client scripts use it, both in scoped applications. "Launch Process Mining" `ccbdfef80b7302107594f61cf777b2d3` (scope `sn_po`, model List): `const safeGetListProp = (fn, fallback) => { try { return fn() ?? fallback; } …`, and a template literal. "Unmark as Duplicate" `794333c23b51e61077a2dfd0c5e45a86` (scope `sn_km_center`, model List): `.map(id => { const parts = id.split("@"); … })`. No global declarative client script and no `sys_ui_action.client_script_v2` (0 of 967) uses an arrow function, `const`, `let` or a template literal.
- settled: **partly**. ServiceNow ships such scripts in scoped applications, so it works there. The records cannot show that it fails in global scope; they only show that no global row does it.

### U-0407
- Statement in the monograph: `ch10-actions.md`, section 10.10.2 "Workspace client code": "`g_modal.confirm(title, message, callback, {cancelTitle, confirmTitle})`. The callback gets true or false. The option names come from speech."
- What the read showed: `sys_ui_action` "Merge with similar licenses" `9c7f57ffdf021100a9e78b6c3df26348` (table `alm_license`): `g_modal.confirm(title, msg, function (response) { if (response) { merge(); } }, { cancelTitle: cancelLabel, confirmTitle: okLabel, });`. "Close" `4d5a4a29…` uses three arguments: `g_modal.confirm(getMessage("Confirmation"), msg, function (confirmed) { if (confirmed) {…} });`.
- settled: **yes** for the signature and the two option names. That the value is exactly `true` or `false` is how the scripts use it; it was not logged.

### U-0408
- Statement in the monograph: `ch10-actions.md`, section 10.10.2, the code sample `function onClick(g_form) { g_modal.confirm("Confirm", "…", doCancel, { cancelTitle: "Cancel", confirmTitle: "Confirm" }); … }`, tagged [VID Y8gfGxmj-zM 158:12] [UNSURE].
- What the read showed: Same record as U-0407. The sample has the form of the shipped script: `onClick(g_form)`, four arguments, callback with one truthy or falsy argument, then `GlideAjax` and `g_form.reload()`.
- settled: **yes** for the form. The sample itself is still not a record.

### U-0409
- Statement in the monograph: `ch10-actions.md`, section 10.10.2: "The form style of a classic button did not carry over to the workspace in one video. On one stream `g_form.addInfoMessage` did not work in a workspace client script."
- What the read showed: 13 shipped workspace scripts call `g_form.addInfoMessage` (6 `sys_ui_action.client_script_v2`, 7 declarative). Examples: "Reopen" `05194d0f…`: `g_form.reload(); g_form.addInfoMessage(responseObj.message);`; "Merge with similar licenses" `9c7f57ff…`: `g_form.addInfoMessage('License merging in progress.');`. So the call is in normal use. The form style point cannot be read from a row.
- settled: **partly**. The stream's failure is not the general rule. Why it failed there, and the form style point, need a click test.

## Monograph statements proven wrong or incomplete

1. ch10 section 10.5.3: "Both code samples come from speech, not from a record" — the records "Link Documents" and "Reopen" now show the same answer object.
2. ch10 section 10.10.2: "The option names come from speech" — `cancelTitle` and `confirmTitle` are in the shipped UI action "Merge with similar licenses".

## Confirmed

- ch10 section 10.5.3: the client objects `g_form`, `g_modal`, `g_list`, `GlideAjax`, `getMessages`; the "Reopen" script as described.
- ch10 section 10.5.3: `updatedFields[0].value`.
- ch10 section 10.5.3: modern syntax in scoped declarative client scripts (two shipped rows).
- ch10 section 10.10.2: `g_modal.confirm(title, message, callback, {cancelTitle, confirmTitle})`.

## Not done (needs writes and clicks)

The two test actions of the backlog entry; the unsaved-changes mark; modern syntax in a global script; the object that each callback gets, logged.
