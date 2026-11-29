# UIBT-128: data broker ACL variants

**Status: PASS (I, R as admin and 4 users).** Batch N-access2, 2026-11-28. Rows: `tests/uibt/UIBT-112/gen_t112.py` (same update set as UIBT-112). Page `/now/uibm-t128/home` binds nine data resources.
All answers come in ONE `POST /api/now/uxf/databroker/exec/macroponent`, HTTP 200; the status below is per data resource.

| Broker | Type, ACL (`ux_data_broker`, `execute`) | admin | a (has the role) | canvas / b (no role) |
|---|---|---|---|---|
| A | transform, ACL role `uibm_t1_a` | 200 output | 200 output | **403** "ACL failed for data_broker with no defined failure result." |
| D | transform, ACL with NO role, no script | 200 | 200 | **200 output** |
| E | transform, ACL role a, `acl_failure_result` = `{"text":"T128 E failure result"}` | 200 output | 200 output | **200**, `executionResult` = `{"text":"T128 E failure result"}`, no error |
| F | transform, NO ACL, `acl_failure_result` filled | 200 failure result | 200 failure result | 200 failure result |
| G | GraphQL (`incident`), no ACL | 200 rows | 200 `_results: []` | 200 `_results: []` |
| G2 | GraphQL, ACL role a | 200 rows | 200 `[]` | 200 `[]` (not refused) |
| H | composite around A, no ACL of its own | 200 `{"inner":{"text":…}}` | 200 | **500** with the error of A |
| H2 | composite around F, no ACL | 200 `{"inner":"T128 F failure result"}` | same | same |
| H3 | composite around D, own ACL role a | 200 | 200 | **200** (own ACL not checked) |
User a+b with `itil`: G and G2 return incident rows (INC0000002 …).

- An ACL with no role, script or condition lets every logged-in user run the broker.
- `acl_failure_result` replaces the 403: status 200, no error, and the JSON is the `executionResult` itself (the successful shape is `{"output":{…}}`, so a binding to `output.text` stays empty). With no ACL at all the failure result comes back for everyone, also for `admin`.
- GraphQL and composite brokers need no `ux_data_broker` ACL, and an ACL on them is not enforced. The data of a GraphQL broker is cut by the table ACLs. A composite fails (500) when an inner transform broker refuses.

## Open points
| Statement in the monograph | What the test showed | settled |
|---|---|---|
| U-0219 / U-0653 (ch05 5.x; ch15 15.5): "table ACLs and field ACLs protect the data of GraphQL data brokers. We did not prove it." | Proven for table ACLs: users without `itil` get an empty list, a user with `itil` gets rows. Field ACLs not tested. | partly |
| U-0220 (ch05): "application authors ship GraphQL and composite data brokers with no execute ACL. We did not run those applications." | Such brokers run for every user; an ACL on them changes nothing. | yes |
| U-0221 (ch05): `acl_failure_result` help text; "With an empty field the output is empty, and the error is 'ACL failed …'" | Confirmed, and the filled case is shown above. | yes |
| U-0654 (ch15): "One row has no role, no security attribute, no script and no condition. … The notes do not say how the platform decides for that row." | It passes for every logged-in user. | yes |
| U-0655 (ch15): "It is not sure that the ACL needs a role." | It does not. Without a role the broker is open to all users who reach the page. | yes |

## Records
Brokers A `27ca7649…`, D `240a4f38…`, E `26cdb0e5…`, F `d21eae8c…`, G `23971768…`, G2 `b3d55d62…`, H `a3f92f39…`, H2 `e9d2c5a4…`, H3 `aaaf3691…`; ACLs A `8162fa42…`, D `512c8ada…`, E `1e8f8aca…`, G2 `e3192d1c…`, H3 `b8d30e08…`; experience registry `6be1bb726c2e88cc74af07342c455c33`. Full ids: `tests/uibt/UIBT-112/out/uibm-t112-global.manifest.json`.
