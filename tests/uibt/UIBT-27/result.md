# UIBT-27: transform data broker with ACL (set D) on a page

**Status: PASS.** Letters I, Q, R and both N cases ran, as `admin` and as two test users. B, S, F not run.
Run on 2026-11-28 about 02:20 to 03:00 Denver time on dev435256 (UI Builder 30.1.12), batch F-access. Impersonation: `POST /api/now/ui/impersonate/<sys_id>` from the test tab; every run ended with `POST /api/now/ui/impersonate/<admin sys_id>` and a check that `gs.getUserID()` is `admin` again (it was, each time).

## What was imported (I)
`gen_t27.py` wrote `out/uibm-t27.xml` (16 rows, 57 505 bytes): experience "UIBM T27" (path `uibm-t27`, copy of Gen C without the client script), and
| Broker (`sys_ux_data_broker_transform`) | sys_id | ACL in the file |
|---|---|---|
| "UIBM T27 Broker A" | `8a6a554a7204ff711cf5d685108d59ef` | `sys_security_acl` `928bc7c118bece802dc62e55f4d92ae7`: type `ux_data_broker`, operation **`execute`**, name = broker sys_id; role `uibm_t27_role` (`22e9c93e585cc18c764ae0ec3f8bae30`) |
| "UIBM T27 Broker B" | `c1c07abbbc3716e6d0ca0535165533fe` | **none** |
| "UIBM T27 Broker C" | `c3b575478ab14904e654276421a7f182` | `sys_security_acl` `5f7e2331482d86a3c877065c97d560cf`: operation **`read`**; role `uibm_t27_role` (`6e9c88a7c6fc77ab6e5316f2adf5a18f`) |
Each broker: `api_name` = `global.<name>` written in the payload, one prop `who` (7 keys as in 18.6.4), `required_translations` with `message`/`code`/`comment`, script `function transform(input) { return { text: 'T27 broker X ran for ' + input.who + ' as ' + gs.getUserName() }; }`.
Page: `data` has three entries `{"definition":{"id":<broker>,"type":"TRANSFORM"},"dependencies":{},"elementId":"t27_a_1",...,"inputValues":{"who":{"type":"JSON_LITERAL","value":"the T27 page"}},"readEvaluationMode":"EAGER"}`. Three headings, each `CONCAT("A: ", DATA_OUTPUT_BINDING ["t27_a_1","output","text"])`.
Preview: Succeeded, 0 problems. Commit: Succeeded. Retrieved set `0dbf9c24d376222712dd5cd30fc3cbc1`, local set `6b57aa8683b0d310d6401665eeaad341`. All sys_ids: `out/uibm-t27.manifest.json`.

## Q
Brokers as stored: `rows-brokers-after-commit.json`. `api_name` is as written. Both ACLs are active with the operation as written.

## R and N: `/now/uibm-t27/home`
The page brokers do not run through `/api/now/uxf/databroker/exec`. They run in ONE call `POST /api/now/uxf/databroker/exec/macroponent`. Its HTTP status is 200 in every case. The body is multipart (`--NOW_Multipart_Mixed_Boundary_..._DEFAULT`, one JSON part per data resource). The refusal is inside the part. (`/api/now/uxf/databroker/exec` is the app shell's own call for page properties; it answers 200 with `uxPropertiesAndAuthRoutes`.)

Body parts, as `admin` (verbatim):
```
{"pipelineId":"t27_a_1","evaluationId":"PrHRx","evaluation":[{"executionResult":{"output":{"text":"T27 broker A ran for the T27 page as admin"}},"errors":[],"status":200,"parentResourceId":null,"executionTime":1,"sysId":"8a6a554a7204ff711cf5d685108d59ef"}]}
{"pipelineId":"t27_b_1","evaluationId":"FfBCs","evaluation":[{"executionResult":{},"errors":["ACL failed for data_broker with no defined failure result."],"status":403,"parentResourceId":null,"executionTime":0,"sysId":"c1c07abbbc3716e6d0ca0535165533fe"}]}
{"pipelineId":"t27_c_1","evaluationId":"rAyAd","evaluation":[{"executionResult":{},"errors":["ACL failed for data_broker with no defined failure result."],"status":403,"parentResourceId":null,"executionTime":0,"sysId":"c3b575478ab14904e654276421a7f182"}]}
```
| User | A (ACL `execute`, `uibm_t27_role`) | B (no ACL) | C (ACL `read`) | Headings on the page |
|---|---|---|---|---|
| `admin` | 200, text "...as admin" | **403** "ACL failed for data_broker with no defined failure result." | **403**, same error | "A: T27 broker A ran for the T27 page as admin", "B:", "C:" |
| `uibm.t27.with` (`uibm_t27_role` + `canvas_user`) | 200, text "...as uibm.t27.with" | 403, same error | 403, same error | "A: T27 broker A ran for the T27 page as uibm.t27.with", "B:", "C:" |
| `uibm.t07.without` (`canvas_user`, no `uibm_t27_role`) | **403**, same error | 403 | 403 | "A:", "B:", "C:" |
A refused broker gives an empty output; the page shows no error message to the user.

## What this proves
- Set D works when written outside Fluent and imported by update set: broker + `execute` ACL + role, bound on a page.
- A transform broker with NO ACL fails for everyone, **also for admin**. `admin_overrides` cannot help where no ACL row exists.
- An ACL with operation `read` in place of `execute` fails for everyone, also for admin and for a user with the role. This confirms the video note in 18.6.4.
- The error text is "ACL failed for data_broker with no defined failure result." with a per-resource status 403 inside an HTTP 200 answer. The text names the field `acl_failure_result`.
- The broker script runs as the session user (`gs.getUserName()`).

## Not working / not tested
- The "Refresh" button (event mapping with three `DATABROKER_OP` `REFRESH` targets) sent no request when clicked. Not looked into. The eager load is what the table shows.
- B (UI Builder) not run.
