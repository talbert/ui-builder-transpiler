# Prompt v1.2 rerun, test T4: results (2026-11-29)

dev435256, UI Builder 30.1.12, admin. T4/A run about 19:18 to 19:24 Denver time: upload, preview, commit. Q by `prompt/tools/verify_readback.py`. T4/C was done earlier (folder `T4/C2`, scope `x_906694_uibm_t4`) and was not run again here. Details in `T4/A/result.md` and `T4/C2/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T4/A | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | Modal shows the field (486x50) and Save (486x32); "UIBM V4 test A" made INC0010130 and the message shows the number; empty Save shows a red refusal and makes no incident. Editor URL from the answer opens the page directly. |
| T4/C (C2) | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | Earlier run (see `T4/C2/result.md`). |

## Compared with v1.0 and v1.1

| Run | v1.0 | v1.1 | v1.2 | Change |
|---|---|---|---|---|
| T4/A | FAIL (R): empty modal, no `version` in `overrides.layout` | PASS | PASS | **Same as v1.1** (better than v1.0). One small gain: the answer's editor URL now uses the route sys_id and opens the editor (v1.1 problem A-1 fixed). No regression. |
| T4/C | FAIL (R) | FAIL (R): helper function before `handler` | PASS (C2) | Better than v1.0 and v1.1. |

## Hand fixes
None.

## Notes
- N used the empty Save only. The "text without prefix" refusal check was not run, because the test-data rule allows only "UIBM V" short descriptions. The empty text goes through the same guard branch.
- Check 8 (access by impersonation) is left to the final single-tester step.
- Console: each Save gave one `TypeError: Cannot set properties of null (setting 'textContent')` from `/uxab/shell-bundle.jsdbx` (platform shell). The page worked. Not seen reported in v1.1, but v1.1 did not read the console after Save.

## New platform facts (proved here)
- A path A Global transform broker with `mutates_server_data` true, called by `DATABROKER_OP` `EXECUTE` with a `MAP_CONTAINER` payload bound to client state, gets the typed text and can return `{ok, number, sys_id, message}`; the data resource's own `sn_uxf.DATA_OP_SUCCEEDED` mapping hands it to a client script as `event.payload.data.output`.
- Notification `status` `critical` shows a red message on this version.

## Records left on the instance
T4/A: the 16 rows, retrieved set `b66f84c7ed6e01013995b0318659aca9`, local set `7738db6a83301b10d6401665eeaad3ab`, incident INC0010130 (`3598dbaa83301b10d6401665eeaad3bd`, "UIBM V4 test A"). No record without the "UIBM" prefix was changed.
