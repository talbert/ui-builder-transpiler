# Prompt v1.8 full rerun, test T4: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 14:22 to 14:32 Denver. Path A: upload, Preview, Commit in Chrome (own tab). Path C: `npm install`, `npm run new-scope-id`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T4/A/result.md` and `T4/C/result.md`.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|---|
| T4/A | PASS | PASS | PASS | PASS | PASS | not run | **FAIL** | **FAIL (N)** | Modal shows the field (486x50) and Save (486x32); "UIBM J4 test A" made INC0010193 with the number in the message. But the answer's empty Save (after a save) made INC0010194 with the old text. |
| T4/C | PASS | PASS | PASS | PASS | PASS (note) | not run | **FAIL** | **FAIL (N)** | Same modal sizes; "UIBM J4 test C" made INC0010197 with the number. The empty Save after it made INC0010198 with the old text. |

Cause of both N failures: the Input writes its text to the client state `shortDescription` (P43), and nothing clears the state after a create. When the modal opens again, the Input is empty, so the user cannot "clear" it; no `VALUE_SET` fires and the next Save sends the old text. On a freshly loaded page the empty Save works in both runs (red message, no incident). Fix proved on T4/A (then put back): `api.setState('shortDescription', '')` in the success script; after it, the empty Save gives the red message and makes no incident.

B note (path C): banner "Different application scope. The page is in UIBM J4 Fluent." with "Edit in original scope". Both editors: no repair prompt, 1 warning badge.

## Compared with v1.0 to v1.7 (same test)

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | v1.8 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| T4/A | FAIL (R) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | FAIL (N) | **regression** against v1.1 to v1.7 |
| T4/C | FAIL (R) | FAIL (R) | PASS (C2) | PASS | PASS | PASS | PASS | PASS | FAIL (N) | **regression** against v1.2 to v1.7 |

Regression detail: the v1.7 T4/A answer bound the Input `value` to the state and cleared it after the create (its tester saw an empty field and an empty Save refused). The v1.8 answers dropped that, and both answers' own checks run the empty Save after a successful save, so they now fail. Note: earlier testers may have run the empty Save on a fresh page; with that order, v1.8 would also pass. So part of the change can be the test order, but the v1.8 answers' own check steps ask for this order, and the behaviour is a real bug for a user (a second "empty" Save makes a duplicate incident). The v1.0 layout fault and the v1.1 helper-before-`handler` fault did not come back. The v1.8 pre-flight (instance host, free names, free scope) worked as written.

## Hand fixes
None applied to pass. One fix tried to learn on T4/A (`sys_ux_client_script` `8760ccf0f22546e5aef4f79d99a32d89`, `script`, added `api.setState('shortDescription', '');` after `if (out.ok) {`), then put back. Both PATCHes went to the Global update set "Default" `0f069bb055b703102ca070799200e85d`. The session's current application and update set were not changed.

## Prompt problems found
| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T4-8a | A create form in a modal that keeps its Input text in client state must reset that state after success (or bind the Input `value` to the state and clear it). Without it, the next Save with an empty field repeats the last text. Make the reset part of the pattern and of the check. | P43, P56, Section 7.6 | T4/A, T4/C |
| T4-8b | Both answers guessed that the modal Input keeps its text after a close. It does not: it is empty on reopen. State this as a tested fact. | P56 | T4/A, T4/C |

## New platform fact (proved here)
On 30.1.12, a Custom modal (`sn_canvas_core.MODAL_SELECTED`) that is closed and opened again shows its child Input (`sn_input`, no `value` binding) empty, while a client state set from that Input's `NOW_INPUT#VALUE_SET` keeps the last text. Clearing the empty field, or typing a character and deleting it before blur, sends no `VALUE_SET`, so the state stays old. (Seen on both paths: INC0010194, INC0010196, INC0010198.)

## Records left on the instance
T4/A: 17 rows, retrieved set `4401d4d7002e23872c08cf505f5aa519`, local set `c11ed3f683789b10d6401665eeaad3c2`. T4/C: app `b8846c307974d1a7c16ef76a8e272ae3` (18 rows). Incidents INC0010193, INC0010194, INC0010195, INC0010196, INC0010197, INC0010198, INC0010203 (all "UIBM J4 ..."). `node_modules` deleted under both runs.
