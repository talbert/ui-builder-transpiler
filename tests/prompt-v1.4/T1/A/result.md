# T1 path A (update set XML), result

Tester run 2026-11-30, about 01:48 to 01:51 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | `itil` = `282bf1fac6112285017366cb5f867469` (as in the file); no registry with path `uibm-x1`; no app config "UIBM X1 Hello". |
| I | PASS | Upload, Preview "Succeeded", Collisions 0, Total 10, 0 rows in `sys_update_preview_problem`; Commit "Succeeded in 1 Second". Local set complete, 10 `sys_update_xml` rows, log 12 rows, all Info. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean (10 rows). `bundles` `[]`, screen `event_mappings` `[]`, `heading_1.propertyValues` = `label`, `level` only. ACL `now.uibm-x1.*`: active, read, `admin_overrides` true, `decision_type` allow; one role row `itil`. |
| R | PASS | `/now/uibm-x1/home`: H1 "Hello from X1" (getBoundingClientRect 1512x30 at y 52) inside Unified Navigation; tab title "UIBM X1 Hello Home \| UIBM X1 Hello". No console error. |
| B | PASS | Editor URL from the answer opens, no repair prompt, tree Body > Heading 1, no extra group node, Save disabled. Not saved. |
| S | not run | Optional in the answer; no natural change. |
| N | not run | Needs impersonation (final step of the plan). |

## Notes
- The retrieved set "UIBM X1 Hello" (`826ae0675db5ba0895b2cd34df947b9d`) shows Loaded 01:23 Denver. That is the time in the file (generation time), not the upload time (known fact from v1.3).
- Local set `4c41b0f683fc1b10d6401665eeaad302`.
- The session's current application (Global) and update set (Default [Global]) were not changed.

## The answer's untested guesses
- "The `itil` sys_id is the base-system id; your instance must confirm it": confirmed, same id.

## Hand fixes
None.

## Prompt problems found
None.
