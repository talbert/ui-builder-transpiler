# T2 path A (update set XML), result

Tester run 2026-11-30, about 13:35 to 13:38 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | 0.1 version 30.1.12. 0.2 registry `uibm-n2`: no row. 0.3 `itil` = `282bf1fa...` (no rebuild). 0.4 app config "UIBM N2 Counter" in Global: none. 0.5 ACL `now.uibm-n2.*`: none. |
| I | PASS | Retrieved set `fe7341f028c6f9f21b1ceef4558efa2b`. Preview "Succeeded", Collisions 0, Total 12, 0 preview problems. Commit "Succeeded in 1 Second". Local set `9b135b3e83f49b10d6401665eeaad326` complete: 12 `sys_update_xml` rows, 14 log rows, all Info. |
| Q | PASS | `--urls` printed 10 URLs (as the answer says). Run with the answer's `--global --alias pdi` option (global `now-sdk` 4.14.2): 10 commands, all `-a pdi`, run from `/tmp`; RESULT clean (0/0/0). The page's `sys_update_xml` has `payload_hash` 249280633 and `update_guid` `dc824926e4432a5df7c5a5c8c377daab`, the pair the T11/A answer expects. |
| R | PASS | `/now/uibm-n2/home`: `0`, "+" and "−" stacked. "+" x2 = 2; "−" x3 = -1. One uncaught `handshake` exception from `ui-core-bundle` at page load (platform shell, not the page; the same was seen on T1/C on a first load and went away on reload). No error on the clicks. |
| B | PASS | Editor: no repair prompt; Body > Heading 1, Button 1, Button 2; no extra group node; client scripts "UIBM N2 Counter Add one" and "Take one" listed. Save disabled; nothing saved. |
| S | not run | no natural change |
| N | not run | impersonation is the final step |

## The answer's untested guesses
- U+2212 "−" as a button label: renders as "−".
- Count below 0: works (-1).
- `itil` base-system id: true.
- Buttons stacked (default P3): they stack.

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
The 12 rows of `records.json`. Retrieved set `fe7341f028c6f9f21b1ceef4558efa2b`, local set `9b135b3e83f49b10d6401665eeaad326`. Added: `readback/`.
