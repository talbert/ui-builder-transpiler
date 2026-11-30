# Prompt v1.9 full rerun, test T4: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 15:34 to 15:42 Denver. Path A: upload, Preview, Commit in Chrome (own tab). Path C: `npm install`, `npm run new-scope-id`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T4/A/result.md` and `T4/C/result.md`.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|---|
| T4/A | PASS | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | Field 486x50, Save 486x32; "UIBM H4 test A" made INC0010204 with the number in the message. All four strict N steps made no new incident; the field was empty at every open. |
| T4/C | PASS | PASS | PASS | PASS | PASS (note) | not run | PASS | **PASS** | Same sizes; "UIBM H4 test C" made INC0010205 with the number; modal closed by `api.emit` of the relay. All four strict N steps made no new incident; field empty at every open. |

B note (path C): banner "Different application scope. The page is in UIBM H4 Fluent." Both editors: no repair prompt, 1 warning badge.

Strict N (one page load per path): (1) Save with text: +1 incident; (2) reopen, empty Save: +0; (3) type, close with X, reopen, empty Save: +0; (4) reload, empty Save: +0. Incident counts: A 0,1,1,1,1; C 1,2,2,2,2 (INC0010204 is from A).

## Compared with v1.0 to v1.8 (same test)

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | v1.8 | v1.9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T4/A | FAIL (R) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | FAIL (N) | PASS | **better** than v1.8; same as v1.1 to v1.7, but now with the stricter N (4 steps) |
| T4/C | FAIL (R) | FAIL (R) | PASS (C2) | PASS | PASS | PASS | PASS | PASS | FAIL (N) | PASS | **better** than v1.8; same as v1.2 to v1.7, with the stricter N |

The v1.8 N failure (empty Save after a good Save repeated the old text) is fixed on both paths by STATE-006!: Input `value` bound to the state, state cleared after the create and when the modal opens. No regression. The v1.0 layout fault and the v1.1 helper-before-`handler` fault did not come back.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T4-9a | A repeated identical message re-uses the one alert element, so a second empty Save shows no visible change. The check text should say "close the red message before the next empty Save" (or count records only). | Section 7.6 (check text) | T4/A, T4/C |
| T4-9b | `DATA_OP_FAILED` for a transform broker, and how to reset a "saving" state after a failed call, are still not described (both answers flagged it). | P41, Section 7.6 | T4/A, T4/C |
| T4-9c | Section 7.6 does not say which modal form path C should use; the path C relay close from a script now has a test (below). | Section 7.6, P56, EVT-003! | T4/C |

## New platform facts (proved here, 30.1.12)
1. STATE-006! (c) works: a "Set client state parameter" `shortDescription` = "" as the first target of the open button, with the Input `value` bound to that state, gives an empty field and an empty state on every open, also after the user typed text and closed the modal with X. (Both paths.)
2. On path C, a client script that emits the page's custom relay `MODAL_SELECTED_RELAY_<page>` with `showModal` false (`api.emit`) closes the Custom modal.
3. A page message (`now-alert`) with the same text as the one already shown is not added again; the same element stays. (Both paths.)

## Records left on the instance
T4/A: 17 rows, retrieved set `1d17c402876f61aff87110fccbe4c2a5`, local set `4f7ea7f2837c9b10d6401665eeaad301`. T4/C: app `82db42fe057a50863c30300693c61732` (18 rows). Incidents INC0010204 "UIBM H4 test A", INC0010205 "UIBM H4 test C". The session's current application and update set (Global / Default) were not changed. `node_modules` deleted under both runs.
