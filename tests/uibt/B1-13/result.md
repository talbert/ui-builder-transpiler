# B1-13 Scripted values: result

Status: **PASS**. Run 2026-11-28, about 14:41 to 14:43 Denver time, dev435256, UI Builder 30.1.12.

Page: route `b113`, page `sys_ux_macroponent` `eb43179bf70a15ed29ac1e41b279b4aa`, screen `e30c74bc6aa9cdc86f1c3d1f94d1f41e`. One Button (`button_1`).
Reads: `mp-01-scripted.json`, `client-scripts-01.json`, `client-scripts-all-today-01.json` (before the delete); `mp-02-after-delete.json`, `client-scripts-02-after-delete.json`, `client-script-by-id-02.json`, `metadata-delete-02.json` (after).

## Steps
1. Label: hover the field, click the second icon (dynamic data), switch the dialog "Bind data to Label" to script mode (`<>`, "Use script"), Apply with the template script.
2. Tooltip label: same dialog, tab Formulas, CONCAT, first operand typed as `"Tip"`, Apply. (The second operand stayed empty. Typing `Tip` without quotes made the editor insert the formula TRIM.)
3. Events > Add handler > Set client state parameter > Continue > switch "Form" to "Script" > Add with the template script.
4. Save. Read.
5. Content tree > Button 1 > menu > Delete. Save. Read.

## When `inlineScript`, when `scriptSysId`
| Where the script is | Stored as | Details |
|---|---|---|
| A component property ("Use script") | **`scriptSysId`** | `propertyValues.label` = `{"type":"CLIENT_TRANSFORM_SCRIPT","script":{"apiVersion":"2.0.0","controllerElementId":null,"inlineScript":null,"scriptSysId":"aeae419683b41710d6401665eeaad351","target":null}}`. The Save inserts one `sys_ux_client_script` row: `type` `transform`, `target` `macroponent`, `macroponent` = the page, **`name` = `button_1/now_default/label`**, that is `<elementId>/<queryId>/<property>` with `now_default` for the default breakpoint. The script is `function evaluateProperty({api, helpers}) { return 'Button'; }` with a JSDoc header. |
| A handler payload (Script mode) | **`inlineScript`** | `event.payload` = `{"type":"CLIENT_TRANSFORM_SCRIPT","script":{"apiVersion":"1.0.0","controllerElementId":null,"inlineScript":"<the function evaluateEvent>","scriptSysId":null,"target":null}}`. No `sys_ux_client_script` row. The target also gets `clientTransformScript` = `"javascript(" + the same script text + ")"` (in form mode this key is `""`). |
| A formula | neither | `propertyValues.tooltipContent` = `{"type":"CLIENT_TRANSFORM","transform":{"operator":"CONCAT","operands":{"type":"LIST_CONTAINER","container":[{"type":"JSON_LITERAL","value":"Tip"}]}}}`. The empty second operand was not saved. No row. |

## Is the script row deleted with the component?
**Yes.** After Delete and Save:
- `composition` is `[]` and `required_translations` is `[]`;
- the row `aeae419683b41710d6401665eeaad351` is gone from `sys_ux_client_script` (query by sys_id and by page: 0 rows);
- `sys_metadata_delete` has a new row `0395fbc4370d46b0908798f71a68f510` (`sys_db_object` `sys_ux_client_script`, `sys_name` `button_1/now_default/label`, created in the same second as the page update).
So no ownerless transform script stays behind. The inline payload script went away with the node.

## Not tested
- A scripted property at a custom breakpoint (the name would then carry the other `queryId`).
- Whether a page-level client script (type `default`) is deleted when its only handler goes. It has no owner component; the row "UIBM S07 script 1" of B1-07 is still there with its handler.
- Check R (runtime).
