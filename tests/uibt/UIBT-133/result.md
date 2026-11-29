# UIBT-133: `Acl()` without `name`, and broker script fields

Status: **PASS**. Letters: build, install, Q, R. Not run: I, B, S, N. Date 2026-11-28, batch O-fluent2, project `tests/uibt/fluent-app2`
(scope `x_906694_uibm_tg`), install 1 at 15:21 Denver time. Source: `fluent-app2/src/fluent/t133.now.ts` (now in the form after `transform`;
the installed form is `UIBT-153/src-0-installed/fluent/t133.now.ts`), `t133/transform.server.js`, `t133/scriptlet.js`.

## 1. `Acl()` of type `ux_route` with `table` and `field`, no `name`
Source: `Acl({ $id, type: 'ux_route', operation: 'read', table: 'now', field: 'uibm-t133.*', roles: ['canvas_user'] })`.
- Build: one warning, no error (`build-acl-warning.log`): `warning TS11: The 'table' and 'field' properties are deprecated for 'ux_route' ACLs and will be ignored. Use the 'name' property instead.`
- Built XML: `<name>now.uibm-t133.*</name>`, `<sys_name>now.uibm-t133.*</sys_name>`.
- Instance, `sys_security_acl` `1d5f0508970e1682648f47b7f7224cd6`: `name` = `now.uibm-t133.*`, type `ux_route`, operation `read`; the instance filled `local_or_existing` = `Existing`.
  `sys_security_acl_role` `741711956e2f4dcd953bb9fa7f86d1a3`: `canvas_user` (found by name, as in UIBT-80).
- `now-sdk transform` rewrote the call to `localOrExisting: 'Existing', name: 'now.uibm-t133.*'` and removed `table` and `field`.
So `table` and `field` are NOT ignored: with no `name` the ACL name is `<table>.<field>`. The warning text is wrong for this SDK.
The effect of the ACL on access was not tested (only `admin`).

## 2. Script fields of `sys_ux_data_broker_transform` and `sys_ux_data_broker_scriptlet`
Four `Record()` rows, each with `api_name` set in the source and the same test line `var marks = '${not_a_template} <b> & "q" \`tick\`'` (34 characters):
| Row | sys_id | Script source | Built XML | Instance |
|---|---|---|---|---|
| UIBM T133 Transform inline | `20a7789de3737913b27da1caae9f2990` | template string | plain element text, `<`, `>`, `&` as entities, `\\s` -> `\s`, `\${` -> `${`, `` \` `` -> `` ` `` | the text as meant |
| UIBM T133 Transform include | `f88a1cda391acb1d3e6dd09d24e0eeac` | `Now.include('./t133/transform.server.js')` | `<![CDATA[ … ]]>`, the file text | the file text (with its last line break) |
| UIBM T133 Scriptlet inline | `470323fc4992737a8b1cd38d22478499` | template string | plain element text, as row 1 | the text as meant |
| UIBM T133 Scriptlet include | `688cab66001f140f518e2003b46893a9` | `Now.include('./t133/scriptlet.js')` | CDATA, the file text | the file text |
No field of the four rows differs from the built XML. The instance filled only `batch_exclude` = false and `sys_name`. `api_name`, `props`,
`required_translations` stay as written. A file name `*.server.js` and a plain `*.js` both work with `Now.include`.
After `transform` the four calls keep their form (template string or `Now.include`); `transform` only added `batch_exclude: 'false'` and `sys_name`.

R: the page `/x/906694/uibm-t132/uibm-extra` (a `Record()` page of UIBT-132) calls all four with `who` = "inline" or "include" and shows:
"T133 transform inline says hello to inline from x_906694_uibm_tg | 34", "T133 transform include says hello to include from x_906694_uibm_tg | 34",
"T133 scriptlet inline says hello to inline | 34", "T133 scriptlet include says hello to include | 34". No console error.
The two transform brokers have execute ACLs through `Acl({ dataBroker: '<sys_id>' })` (`6e046d3503ae4e97bb8afa1a83953a93`, `57bb00703599487e83dfca1eeccda5e3`).
The data definition type for a scriptlet in the page `data` field is `"type":"SCRIPTLET"`.

What the "special handling" in the record plugin is: the set is named `CommonNowUnitScriptTables` in `sdk-build-plugins/dist/record-plugin.js`. Its comment says
the tables carry scripts "that NowUnit extracts and tests", and that for every other table `sys_name` is dropped from `data`. It does not change how the
script field is written: the script goes out like any other string field (entities for inline text, CDATA for `Now.include`).

## Open points
| Id | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| U-0569 | ch13 13.8.3: "The naming code still reads `table` and `field` when `name` is absent. So we do not know if "will be ignored" is exactly true." | Not true. The ACL name is `now.uibm-t133.*` in the build and on the instance. | yes |
| U-0656 | ch15 15.4.7: ""will be ignored" may not be exact." | Same result. | yes |
| U-0247 | ch05 5.15.6: "The SDK has script handling for `sys_ux_data_broker_transform` and `sys_ux_data_broker_scriptlet` … We do not know the exact effect." | No effect on the script text. Inline and `Now.include` both arrive unchanged and run. The set only keeps `sys_name` in `data` for NowUnit. | yes |
| U-0573 | ch13 13.10.3: "the plugin handles script fields of four UX tables in a special way. We do not know the exact effect." | Same result (tested for 2 of the 4 tables here; `sys_ux_client_script` in UIBT-80). `sys_ux_client_script_include` not tested. | yes |
