# T11 path A (update set XML, on top of T2/A), result

**Status: PASS** (I, Q, R, B pass; S and N not run).

Tester run 2026-11-29, about 19:38 to 19:44 Denver. dev435256, UI Builder 30.1.12, admin. Done exactly as `answer.md` says. No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | P-1 matched (see below). Retrieved set "UIBM V2 Counter Reset" `854a76298b11aa20c2035788285d3ac4`. Preview: "Succeeded", Collisions 0, Total 2, no "local update is newer" problem. Commit: "Succeeded in 0 Seconds". Local set `208cd36683b01b10d6401665eeaad3d3` (complete): 2 `sys_update_xml` rows; log 4 rows, all Info. |
| Q | PASS | `verify_readback.py records.json readback/`: 0/0/0, clean (page + new script). Other T2 rows unchanged: the T2/A record list read again after T11 (`T2/A/readback-after-T11/`) shows CHANGED only for the page `9523962c...` in `composition`, `layout`, `required_translations` (the three planned changes). The other 11 rows equal T2 and keep `sys_mod_count` 0. The page keeps `sys_created_on` 2026-11-30 01:56:49 (T2 value), `sys_mod_count` 1. The local page row keeps `update_guid_history` `09b64ab0...:-815507575,dd4bae6c...:-1809624819`. |
| R | PASS | `/now/uibm-v2/home`: "0", buttons "+", "−", "Reset". "+" x3: 3. Reset: 0. "−": -1. Reset: 0. No console error. |
| B | PASS | Editor opens, no repair prompt. Tree: Heading 1, Button 1, Button 2, Button 3 at the root, no group node. Button 3 Events: "Button clicked" > "Execute - Client script" "UIBM V2 Counter Reset". Save stayed disabled. (I clicked the "Button 3" title by mistake; it opened the rename box; I pressed Cancel. Nothing changed.) |
| S | not run | No natural change. |
| N | not run | Access is unchanged by this file; final impersonation step. |

## Pre-flight
- P-1: newest `sys_update_xml` for `sys_ux_macroponent_9523962c5cf8450c987d5e40f790e8fe` = `update_guid` `dd4bae6cacbb1cd99e5d7904ab4e7c30`, `payload_hash` `-1809624819` (local set of T2/A). Matches.
- P-3: 30.1.12. P-4: no row with `0d6f2b77dbc54e74964f7a6c944b1cb8`.
- Every UI Builder tab of mine was closed before the import (my tab was on `upload.do`).

## The answer's untested guesses and how they came out
- Default "nobody saved the page since T2": true, P-1 proved it.
- `update_guid_history` built with `--previous`: accepted, no collision.
- Page keeps the T2 `sys_created_on`: yes (v1.0 problem 3 is gone).

## Hand fixes
None.

## Prompt problems found
None.

## Records left on the instance
Page `9523962c5cf8450c987d5e40f790e8fe` (changed), new script `0d6f2b77dbc54e74964f7a6c944b1cb8`, retrieved set `854a76298b11aa20c2035788285d3ac4`, local set `208cd36683b01b10d6401665eeaad3d3`. Added: `readback/`.
