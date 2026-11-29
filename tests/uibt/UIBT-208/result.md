# UIBT-208: Data resources: Create Record output, call by API name, field ACLs, unit of `ttl` (result, sweep X3-clicks, 2026-11-28)

Status: **PARTIAL**. Letters run: Q (rows read back), R (runtime, network and console). B, S, I, F, N not run. Parts run: Create Record output path (record-write part) and the `ttl` unit. Parts not run: the call of a broker with an empty `api_name` by name, and the field ACL part (needs a test user; the brief forbids impersonation).

Page: p8 of "UIBM X3 Clicks" (path `uibm-x3c`; route `7a8122add9679983b99e8f7089d32c1d`, screen `0902a075e80215d62d32fda459a48e94`, macroponent `1d0caa716f2d711e516ddd35178b922a`, name "UIBM X3C p8 T208 default"). Written by the first X3 helper with the Table API (allowed: this is a class A test). This helper re-read the row (sys_mod_count 2, identical to `p8-rows-as-written.json`) and wrote the result from `raw-runtime-log.md`.

Files: `p8-rows-as-written.json` (macroponent and screen as written and read back), `raw-runtime-log.md` (network and event log of the runtime runs).

## What the page holds
- `data[]`: `create_record_1` (Create Record `beda4252770300108d070d74c810618f`, `GRAPHQL`, `EXPLICIT`, stored `inputValues` table "incident", templateFields "short_description=UIBM T208 created by Create Record…", useSetDisplayValue null) with handlers on `sn_uxf.DATA_OP_SUCCEEDED` and `sn_uxf.DATA_OP_FAILED` (client scripts "UIBM T208 create ok" / "create failed"); `lk_a`, `lk_b`, `lk_c` (Look up multiple records, incident, priority 1 / 2 / 3, `cachePolicy` `{"active":true,"policy":"CACHE_ONLY","ttl":N}`), each with a `DATA_FETCH_SUCCEEDED` counter script.
- Buttons: "create with inputs" (`DATABROKER_OP` `EXECUTE`, payload `{}`), "create with payload" (`EXECUTE` with `{"table":"incident","templateFields":"…","useSetDisplayValue":false}`), "refresh a b c" (three `REFRESH` operations).
- Client state `last`, `newid`, `n_a`, `n_b`, `n_c` shown in three headings.

## Results

### Create Record (record-write part)
1. `EXECUTE` with payload `{}`: the call went to `POST /api/now/uxf/databroker/exec` and returned `GlideRecord_Mutation: {insert_table_not_defined: null}`, status 200, no error. `DATA_OP_SUCCEEDED` (not `DATA_OP_FAILED`) fired. **No record was made.** So `EXECUTE` uses only the operation payload; the `inputValues` stored on the `data[]` entry are not used for a mutating resource.
2. `EXECUTE` with the inputs in the payload: incident INC0010101 (`b493d29a83b45710d6401665eeaad36b`) was created. `event.payload` = `{dataElemId:"create_record_1", operation:"EXECUTE", data:{output:{data:{GlideRecord_Mutation:{insert_incident:{sys_id:{value:"…"}, short_description:{value, displayValue}}}}}}, __uxfCompositionElId:"<screen sys_id>"}`. The script read `event.payload.data.output.data.GlideRecord_Mutation.insert_incident.sys_id.value` without error.
3. The three look-ups on the page were not refreshed after the create (no automatic refresh).

### `cachePolicy.ttl` unit (`CACHE_ONLY`)
- Run 1, ttl a = 5, b = 5000, c = 300000: b was served from cache 3 s and 4.2 s after its last fetch, and fetched again 5.7 s and 8 s after. c was served from cache 263 s after its last fetch and fetched again 434 s after. So 5000 ≈ 5 s and 300000 = between 263 s and 434 s (300 s fits): **the unit is milliseconds**.
- Run 2 (after a reload), ttl a = 20, b = 1000: b was cached 0.6 s after, fetched again 1.5 s after (1000 ms fits). The cache of c (from run 1, about 100 s old) survived the page reload.
- Anomaly: in run 1, a (5 ms) was also served from cache at 3 s and 4.2 s, and was always fetched together with b. In run 2, a (20 ms) behaved as expected. Not explained; possibly a minimum ttl or the entries are grouped. Treat very small values as unreliable.
- Every `REFRESH` fired `DATA_FETCH_SUCCEEDED` for all three look-ups, also when no server call was made (served from cache).

## Open points

| Tag | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| V-0161 (ch04 4.6.6) | A REFRESH inside the `ttl` sent no call; the unit was not measured. | Unit = milliseconds (5000 ≈ 5 s, 1000 ≈ 1 s, 300000 ≈ 300 s). Cache also survives a reload. `DATA_FETCH_SUCCEEDED` fires for cache hits too. | yes (one anomaly at 5 ms) |
| V-1023 (ch18 18.12 q69) | What is the unit of `cachePolicy.ttl`? | Milliseconds. | yes |
| V-0210 (ch05 5.8.3) | Create Record not tested; the path `data.output.data.GlideRecord_Mutation` not seen. | Seen: `event.payload.data.output.data.GlideRecord_Mutation.insert_<table>.sys_id.value`; each field is `{value, displayValue}`. | yes |
| V-0243 (ch06 6.19.4) | `EXECUTE` fires `DATA_OP_SUCCEEDED` with the result at `data.output` (transform tested). | Same for Create Record; deeper path as above. New: with an empty payload the call "succeeds" with `insert_table_not_defined: null` and makes nothing; stored `inputValues` are ignored by `EXECUTE`. | yes |
| V-0213 (ch05 5.8.7) | Cache after a hard reload not tested (row 5 of the table). | A `CACHE_ONLY` entry survived a page reload (soft reload in the same tab). Hard reload (cache bypass) not tested. | partly |
| V-1044 (ch18 18.12 q96) | Stored word of the policy "Network"; runtime effect of `renderStrategy` and `headers`. | Stored word is `NETWORK_ONLY` (see UIBS-41, page p3). Runtime effect of `renderStrategy` and `headers` not tested. | partly |
| V-0196 (ch05 5.3.3 and others) | What adds the `_2` ending to an `api_name`. | Not run. | no |
| V-0204, V-0591 (ch05 5.5.2; ch15 15.4.4, 15.4.12) | Field ACLs on a GraphQL data broker not tested. | Not run (needs a test user without the role; no impersonation allowed). | no |

## Statements proven wrong or changed
- None proven wrong. New facts: `EXECUTE` of a mutating data resource ignores the stored `inputValues`; an empty payload gives a "successful" no-op (`insert_table_not_defined`). `ttl` is in milliseconds and the cache outlives a page reload.

## Records created (by the first X3 helper, kept)
- Page p8 rows (macroponent `1d0caa716f2d711e516ddd35178b922a`, screen `0902a075e80215d62d32fda459a48e94`, route `7a8122add9679983b99e8f7089d32c1d`).
- `sys_ux_client_script` × 5: "UIBM T208 create ok" `56023f78cd0d4983edecf91a2b0617a3`, "UIBM T208 create failed" `0ecbfaa67fd1f6f40cc2c6f7533ef0d7`, "UIBM T208 count a" `14c03bc648ac3ccbb52f47679dbf94ab`, "count b" `b1c5f326ab33b152a64925fb9a5ade8d`, "count c" `34acfa4e2996f9e9565dff42bcf81caa`.
- `incident` INC0010101 `b493d29a83b45710d6401665eeaad36b` ("UIBM T208 created by Create Record (payload)").
