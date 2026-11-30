# Z2-G-P03: Delete Record written by hand (pattern P42)

**Status: PASS.** Run on the same page as G-P02 (`/now/uibm-z2/gp02`). Full result, JSON and sys_ids: `tests/uibt/Z2-G-P02/result.md` and `tests/uibt/Z2-G-P02/key-json.json`.

## Summary
- Data entry: `{"definition":{"id":"00cd9b8353211010cbc2ddeeff7b1205","type":"GRAPHQL"},"elementId":"delete_record_1","elementLabel":"Delete Record 1","eventMappings":[<DATA_OP_SUCCEEDED and DATA_OP_FAILED to a client script>],"inputValues":{"recordId":{"type":"JSON_LITERAL","value":""},"table":{"type":"JSON_LITERAL","value":""}},"readEvaluationMode":"EXPLICIT"}`.
- Button target: `{"type":"DATABROKER_OP","targetId":"gp03_t_delete","operation":{"dataBrokerId":"00cd9b8353211010cbc2ddeeff7b1205","operationName":"EXECUTE","parentResourceId":"delete_record_1","payload":{"type":"MAP_CONTAINER","container":{"table":{"type":"JSON_LITERAL","value":"incident"},"recordId":{"type":"JSON_LITERAL","value":"<sys_id>"}}}},"broker":null,"clientScript":null,"conditional":null,"declarativeAction":null,"event":null}`.
- R: the test incident INC0010103 ("UIBM Z2 G-P03 delete target", made by the test) is gone (now-sdk returns 0 rows). `DATA_OP_SUCCEEDED` payload: `{"dataElemId":"delete_record_1","operation":"EXECUTE","data":{"output":{"data":{"GlideRecord_Mutation":{"delete_incident":{"modified_count":1}}}}},"__uxfCompositionElId":"<sys_ux_screen sys_id>"}`.
- B: opens; one Performance warning for Delete Record 1 (EXPLICIT), no error.
- Deviation from PATTERNS.md P42: Delete Record is now `[T]`; payload keys `table`, `recordId`; output `GlideRecord_Mutation.delete_<table>.modified_count`. The page look-up does not refresh by itself.
