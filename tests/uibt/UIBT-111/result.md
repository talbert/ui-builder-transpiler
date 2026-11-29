# UIBT-111: data resource events and refresh; why the "Refresh" button of UIBT-27 "sent no request"

**Status: PASS.** Letters I, R (and Table API copies for the UIBT-27 question). B, S, F not run.
dev435256, UI Builder 30.1.12, 2026-11-28 about 15:52 to 16:10 Denver, batch K-backlog2, user `admin`.

## What was written
`gen_t111.py` -> `out/uibm-t111.xml` (50 rows, one update set; preview 0 problems, committed; retrieved set `fece6be15dc4f7293f261de7298059f6`):
- Two `sys_ux_data_broker_transform` rows with `execute` ACLs (role `canvas_user`): "UIBM T111 Read" (`mutates_server_data` false) and "UIBM T111 Mutate" (`mutates_server_data` true). Both return `{text: <input who> + ' @' + <server time in ms>}`, so each run gives a new text.
- Page `uibm-t111` (copy of "UIBM Gen C") with six data resources:

| `elementId` | Kind | Input | Mode |
|---|---|---|---|
| `lk` | Look Up Records (`COMPOSITE`) | `encodedQuery` = literal `active=true` | EAGER |
| `lkf` | Look Up Records | `encodedQuery` = `CONCAT("active=true^priority=", state prio)` (state INSIDE the condition) | EAGER |
| `lkw` | Look Up Records | `encodedQuery` = `STATE_BINDING` `query` (WHOLE condition from state) | EAGER |
| `trc` | transform "Read" | `who` = literal | EAGER |
| `trs` | transform "Read" | `who` = `STATE_BINDING` `who` | EAGER |
| `mu` | transform "Mutate" | `who` = `STATE_BINDING` `who` | EXPLICIT |

- Every data resource has five event mappings, each with a `CLIENT_SCRIPT` target that adds 1 to its own client state counter: `sn_uxf.DATA_FETCH_INITIATED`, `sn_uxf.DATA_FETCH_SUCCEEDED`, `sn_uxf.DATA_FETCH_FAILED`, `sn_uxf.DATA_OP_SUCCEEDED`, `sn_uxf.DATA_OP_FAILED`. The two "succeeded" scripts also store `JSON.stringify(event.payload)` in the state `last`.
- Seven headings show the outputs and counters. Twelve buttons: `DATABROKER_OP` `REFRESH` and `EXECUTE` targets, `api.data.<id>.refresh()` / `.execute()` in scripts, and three buttons that only change client state.

## R: `/now/uibm-t111/home`
On load: every EAGER resource fired `DATA_FETCH_INITIATED` once and `DATA_FETCH_SUCCEEDED` once. `mu` (EXPLICIT) fired nothing and has no output.

| Click | Counters and outputs that changed |
|---|---|
| `REFRESH` on `lk` (look-up) | `lk`: FETCH_INITIATED +1, FETCH_SUCCEEDED +1. `DATA_OP_SUCCEEDED` stays 0. |
| `REFRESH` on `trc` (read transform, constant input) | `trc`: new text, FETCH_INITIATED +1, FETCH_SUCCEEDED +1. OP stays 0. |
| `REFRESH` on `trs` | same for `trs`. |
| script `api.data.trc.refresh()` | same as the `REFRESH` target. |
| `EXECUTE` on `trc` (read transform) | Nothing: no new text, no event. |
| two targets on one click: `REFRESH` `trc`, `REFRESH` `lk` | Both ran; both FETCH_SUCCEEDED +1. |
| `EXECUTE` on `mu` (mutating transform), payload `{who:"exec"}` | `mu`: **`DATA_OP_SUCCEEDED` +1**. FETCH_INITIATED and FETCH_SUCCEEDED stay 0. The output binding `["mu","output","text"]` stays EMPTY on the page. |
| script `api.data.mu.execute({who:'script'})` | `DATA_OP_SUCCEEDED` +1 again. |
| `REFRESH` on `mu` | Nothing. |
| state `who` changes (bound input of `trs`; `mu` is EXPLICIT) | `trs` ran again by itself: new text with the new value, FETCH_SUCCEEDED +1. `mu` did not run. |
| state `prio` changes (used inside the `CONCAT` of `lkf`) | **`lkf` did NOT run again.** Count and FETCH_SUCCEEDED unchanged (2 tries). |
| state `query` changes (whole `encodedQuery` of `lkw`) | `lkw` ran again by itself: 17 -> 6 -> 17 rows, FETCH_SUCCEEDED +1 each time. |

Event payloads (state `last`, verbatim start):
- `DATA_FETCH_SUCCEEDED`: `{"dataElemId":"lk","__uxfCompositionElId":"<sys_ux_screen sys_id>","options":{}}`. No data in the payload.
- `DATA_OP_SUCCEEDED`: `{"dataElemId":"mu","operation":"EXECUTE","data":{"output":{"text":"mutate exec @1795905567529"}},"__uxfCompositionElId":"..."}`. The result is at `event.payload.data.output`.

## The "Refresh" button of UIBT-27
Finding: **the button works. The click does send a request.** Two things hid it:
1. The request is not `/api/now/uxf/databroker/exec`. The three `REFRESH` targets of one click go out as ONE `POST /api/now/v1/batch` (the REST batch API), status 200. I wrapped `window.fetch` on `/now/uibm-t27/home`, clicked "Refresh" and read the answer of that call: it holds the output of broker A ("T27 broker A ran ...") and the text "ACL failed" for brokers B and C. `read_network_requests` shows the same call. (`sys_ux_data_broker.batch_exclude` is `false` on these brokers.)
2. Broker A returns the same text on every run, so nothing changes on the page.

Checks that led there (`gen_t111v.py`, `records-v.json`, copies of the UIBT-27 experience by Table API, paths `uibm-t111v1` to `v4`): an exact copy, a copy with only target A, a copy with only resource A, and a copy with B and C in EXPLICIT mode all behaved like UIBT-27. Then I pointed the copy `v3` at the broker "UIBM T111 Read": the heading changed from "A: the T27 page @...72527" to "@...78548" after the click. So the refresh ran all the time.

Warning for later tests: the browser's resource timing list (`performance.getEntriesByType('resource')`) missed several of these calls. Use a changing output, or wrap `fetch`, to prove a refresh.

## Open points settled
| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch04 4.19.11 ("Steps 5 and 6 rest on one point that we did not test. We expect `sn_uxf.DATA_FETCH_SUCCEEDED` after a `REFRESH`.") U-0209 | as quoted | Proven with counters, for a look-up and for a read transform, by handler target and by `api.data.<id>.refresh()`. `DATA_FETCH_INITIATED` fires too. `DATA_OP_SUCCEEDED` does not. (UIBT-100 had shown it indirectly.) | yes |
| ch05 5.8.7 ("We did not test these cases. A transpiler test should cover each one.") U-0232 | table of seven statements | Row 1 (a bound input change runs the resource again): confirmed for a transform input and for a whole `encodedQuery`. Row 2 (state bound INSIDE the Conditions input does not run it again; add a Refresh handler): confirmed with a `CONCAT` formula. Row 3 (a whole Conditions input bound to state refreshes by itself): confirmed. Rows 4 to 7 (sub page with new route parameters, cache after hard reload, live demo): not tested. | partly |
| ch06 6.19.4 ("The script runs on the data resource's `sn_uxf.DATA_OP_SUCCEEDED` event. That link is an inference from the payload path.") U-0278 | as quoted | `EXECUTE` fires `DATA_OP_SUCCEEDED` and its payload has `data.output` (for a transform). Tested with a mutating transform, not with Create Record, so the deeper path `data.output.data.GlideRecord_Mutation` was not seen. | partly |
| ch15 15.9 and ch18 18.6.4, 18.12 ("The test page has a 'Refresh' button with three `DATABROKER_OP` `REFRESH` targets. A click sent no request. The cause is not known.") U-0659 | as quoted | Wrong observation. The click sends `POST /api/now/v1/batch` with the three calls; A answers 200 with its text, B and C answer "ACL failed". The output of A is constant, so the page does not change. | yes |

## New facts for the monograph
- `EXECUTE` on a read transform (`mutates_server_data` false) does nothing. `REFRESH` on a mutating transform in EXPLICIT mode does nothing. Neither shows an error.
- After `EXECUTE` the output of a mutating transform is NOT available through `DATA_OUTPUT_BINDING`; it comes only in the event payload.
- Several data calls of one click are sent together through `/api/now/v1/batch`.

## Records
`ids.json`, `ids-v.json`, `out/uibm-t111.manifest.json`. Brokers: Read `fd81b57382e05f77d9c4e04fd6a5eec7`, Mutate: see `ids.json`. The copy `uibm-t111v3` was changed twice by PATCH (an event mapping on its data resource; then its broker id set to "UIBM T111 Read"). No row of UIBT-27 was changed.
