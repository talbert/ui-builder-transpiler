# Prompt v1.7 full rerun, test T4: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 13:17 to 13:27 Denver. Path A: upload, Preview, Commit in Chrome. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T4/A/result.md` and `T4/C/result.md`.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|---|
| T4/A | PASS | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | Modal shows the field (486x50) and Save (486x32); "UIBM N4 test A" made INC0010185 and the message shows the number; empty Save gives "Type a short description first." and no incident. |
| T4/C | PASS | PASS | PASS | PASS | PASS (note) | not run | PASS | **PASS** | Same modal sizes; "UIBM N4 test C" made INC0010182 and the message shows the number; empty Save: the broker answers `ok: false`, red message, no incident. |

B note (path C): the editor banner says "Private application scope. The page is in the UIBM N4 Fluent application scope and can't be edited." Both editors show 1 performance warning ("This data broker is not eligible for early evaluation"); no repair prompt.

## Compared with v1.0 to v1.6 (same test)

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| T4/A | FAIL (R) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | same as v1.1 to v1.6; better than v1.0 |
| T4/C | FAIL (R) | FAIL (R) | PASS (C2) | PASS | PASS | PASS | PASS | PASS | same as v1.2 to v1.6; better than v1.0 and v1.1 |

No regression. The v1.0 empty-modal fault (layout version) and the v1.1 helper-before-`handler` fault did not come back. The v1.7 pre-flight changes (free-scope reads for path C, `now-sdk -a pdi` read form for path A) worked as written.

## Hand fixes
None.

## Prompt problems found
None new.

## What the answers guessed and the instance confirmed
- Path A: Input `value` bound to client state clears the field after a create (the field was empty when the modal opened again).
- Path A: `sys_ux_event` rows with the Section 7.6 fields import clean and drive the modal open and close.
- Path A: a broker with `GlideRecordSecure` and `canCreate()` inserts for admin.
- Path C: `DATABROKER_OP` `EXECUTE` on a transform broker, with a `MAP_CONTAINER` payload that holds a `STATE_BINDING`, sends the typed text.
- Path C: a `critical` message with icon `circle-exclamation-outline` shows an icon.
- Both: an A row in Global and a C row in `x_906694_uibm_n4` on the same path `uibm-n4` do not clash (already known, ID-006!).

## New platform facts
None proved here that are not already in the prompt. Small observation: the `sys_created_on` of a retrieved update set after upload is the time written in the XML file, not the upload time.

## Not done (left to the final impersonation step)
Access checks by impersonation (A check 8, C check 7).

## Records left on the instance
T4/A: 18 rows, retrieved set `bd81f8587ce6ff062a719f5e99563e1f`, local set `b1cf47b283b49b10d6401665eeaad3b6`. T4/C: app `09c19e3baecb4689d504a143a1e52571` (18 rows). Incidents INC0010182 ("UIBM N4 test C"), INC0010185 ("UIBM N4 test A"). No record without the "UIBM N4" prefix was changed. The session's application (Global) and update set (Default [Global]) were not changed. One of my Chrome tabs (1788569045, the A editor) left my tab group when the group was reset by the shared session and could not be closed by me; the other two were closed. `node_modules` removed from `T4/C/project/`.
