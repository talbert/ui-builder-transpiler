# UIBT-108: transform data broker: empty `api_name`, the `_2` ending, empty `props`

**Status: PASS.** Letters I, Q, R; Table API and classic form for the side cases. B, S, F not run.
dev435256, UI Builder 30.1.12, 2026-11-28 about 15:32 to 15:40 Denver, batch K-backlog2, user `admin`.

## What was written
`gen_t108.py`:
- `out/uibm-t108.xml` (14 rows): three `sys_ux_data_broker_transform` rows with an EMPTY `api_name` element: X1 "UIBM T108 Empty Api", X2 and X3 both named "UIBM T108 Same"; one `ux_data_broker` ACL (`execute`, role `canvas_user`) for X1; a page (copy of "UIBM Gen C" without client script, path `uibm-t108`) with one data resource `{"definition":{"id":<X1>,"type":"TRANSFORM"}, "inputValues":{"who":...}, "readEvaluationMode":"EAGER"}` and a heading bound to `["t108_x1","output","text"]`.
- `records-api.json`: three Table API bodies with no `api_name`: A1 and A2 both named "UIBM T108 Api Same"; A3 "UIBM T108 Api Empty Props" with `props` = `""`.
- Classic form (`sys_ux_data_broker_transform.do?sys_id=-1`): F1 "UIBM T108 Form Empty Props" with the Properties field left empty; F2 a second row named "UIBM T108 Api Same". Both submitted with the form's own Submit action (`gsftSubmit(..., 'sysverb_insert')`).

## Results
| Case | Result |
|---|---|
| Commit of the file | Preview 0 problems, committed. Retrieved set `591c9c93c2b3c3b34ab3d9b3dbae48bc`, local set `0cd99d1683781710d6401665eeaad37a`. |
| X1, X2, X3 after the commit | `api_name` is empty on all three. No `_2`. Two rows with one name and an empty `api_name` live side by side. |
| Page `/now/uibm-t108/home` | Heading "X1: T108 broker X1 ran for the T108 page". The broker with the empty `api_name` runs; the page binds it by sys_id. (The text came a moment after the first paint.) |
| A1 (Table API) | 201, `api_name` = `global.UIBM T108 Api Same`. |
| A2 (Table API, same name) | **403** "Operation Failed / Error during insert of sys_ux_data_broker_transform (UIBM T108 Api Same)". No row. No `_2`. |
| A3 (Table API, `props` `""`) | 201, `props` stored empty, `api_name` filled. |
| F1 (form, empty Properties) | Saved. `props` empty, `api_name` = `global.UIBM T108 Form Empty Props`. No error message. |
| F2 (form, same name as A1) | No row was made (the list still has only A1). The form went back with no row; I did not catch the message text. |

Why A2 and F2 fail: `sys_dictionary` has `unique` = `true` for `sys_ux_data_broker.api_name`. The rule "Calculate Data Broker API Name" (before, insert and update, condition `nameVALCHANGES`) writes `<scope>.<name>` and adds no number. So the second row gets the same `api_name` and the unique index refuses it. A commit does not run the rule, so empty values pass.

The rules on `sys_ux_data_broker` (read from `sys_script`): "Calculate Data Broker API Name"; "Databroker Definition Validator" (it parses `props` and `output_schema` only `if (jsonToParse)`, so an empty field is skipped); "Abort insert of duplicate properties" (it calls `JSON.parse(current.props)` with no check). The insert with empty `props` still went through on both paths.

## Open points settled
| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch16 16.3.6 and ch18 18.2.1 ("No page called the broker, so the runtime effect of an empty `api_name` is not known." / "A broker with an empty `api_name` is still not tested at runtime."); also the copies in ch05 5.3, ch13, ch14 14.17, ch18 18.12 (U-0211) | as quoted | A page that binds the broker by its sys_id gets the output. An empty `api_name` did not stop the broker. Not tested: a call by api name from a script. | yes (for a page binding) |
| ch05 5.15 ("Our write test used `props` `[]`, not an empty field ... We did not test an empty field through a form save.") U-0242 | as quoted | A form save and a Table API insert with an empty `props` both work. | yes |
| ch18 18.7 ("114 of 229 exported broker rows have such a suffix. The business rule does not add it. What adds it is not known.") U-1089 | as quoted | Confirmed that the rule adds nothing. New: `api_name` is unique, so a second broker with the same name in one scope is refused on the Table API (403) and on the form. A commit takes two such rows when `api_name` is empty. What writes `_2` is still not known (not the Table API, not the form, not a commit). | partly |

## sys_ids
X1 `fe569000dbb3286dae9b580a2cdf3c24`, X2 `c0c16fb1f4ce0951e02c1c5fd1641b9e`, X3 `83efebe000aeacc47a7a7aee7bd09c4c`; ACL `93c3b5002e366de2c1d7d01fd7d7f0a2`; A1 `87e710f29f073036a2f57cb5e6c812cf`; A3 `1a34f7581100fcfb17eb1a7331941334`; F1 `690a559683781710d6401665eeaad3a7`. Page ids: `ids.json` and `out/uibm-t108.manifest.json`. Rows read back: `rows-brokers-after.json`.
