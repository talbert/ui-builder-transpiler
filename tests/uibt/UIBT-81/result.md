# UIBT-81: set D as `Record()` with `api_name` set in the source

Status: **PASS**. Letters run: build, install, Q, and R as an extra (through the page of UIBT-82). Not run: I, B alone, S, N.
Source as installed: `tests/uibt/UIBT-83/src-0-installed/fluent/t81.now.ts`. Install 20:14 MST, rollback context `c891dd8e83b49310d6401665eeaad31b`.

## Rows
| Table | sys_id | Note |
|---|---|---|
| `sys_ux_data_broker_transform` | `f45050af98c41401941f8ba9a7e570a0` | "UIBM T81 Transform", one prop `who` |
| `sys_security_acl` | `067c5af7fa9cab20a42649fb2050979c` | type `ux_data_broker`, operation `execute`, name = the broker sys_id |
| `sys_security_acl_role` | `8c1fd45653394b72ae3b5b904a40288a` | `canvas_user` |

## Q
- `api_name` = `x_906694_uibm_tf.UIBM T81 Transform` is on the instance as written. An author can fill the field that the business rule would fill.
- `props`, `required_translations` and `script` are the same as the source. `sys_mod_count` 0.
- The instance filled `batch_exclude` = `false`, `sys_name`, and on the ACL `local_or_existing` = `Existing`.
- `sys_security_acl_role.sys_user_role`: found by name, as in UIBT-80.

## R (extra)
The page `/x/906694/uibm-t82/uibm-extra` calls the broker with `who` = "T82 page" and shows
"T81 says hello to T82 page from x_906694_uibm_tf | 27". So the broker runs for admin, the input reaches the script, and the script text
is intact (27 is the length of the test string with `${`, `<`, `>`, `&`). UI Builder lists the data resource "UIBM T81 Transform 1".

## How the SDK stores the script
The script is an inline template string with `\\s` (a backslash), `\${` and `<b> & "q"`.
- Built XML: plain element text, no CDATA. `<b> &` became `&lt;b&gt; &amp;`. `\\s` became `\s`. `\${` became `${`.
- Instance: the script text as meant.
- After `now-sdk transform` the source keeps the same escapes.

## Deviations and SDK facts
- `Acl({ dataBroker: t81Broker })` fails the build: "Type 'Record<"sys_ux_data_broker_transform">' is not assignable to type
  'string | Record<"sys_ux_data_broker">'". `dataBroker: t81Broker.$id` fails too. The sys_id string works, which needs the literal id of UIBT-80.
  Section 13.8.4 says `dataBroker` takes a `Record<'sys_ux_data_broker'>`; a row of the child table is not accepted.
- `now-sdk build` runs the TypeScript check with unused names as errors: an unused import stopped the build (TS6133).
- 18.6.4 says "After our Fluent install the field was empty": true only when the source leaves `api_name` out.
