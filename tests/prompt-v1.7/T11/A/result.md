# T11 path A (change of the T2/A page), result

Tester run 2026-11-30, about 13:39 to 13:42 Denver. dev435256, UI Builder 30.1.12, admin. Run on top of T2/A of this rerun.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 1: newest `sys_update_xml` of `sys_ux_macroponent_499ea342...` with an update set: one row, `update_guid` `dc824926e4432a5df7c5a5c8c377daab`, `payload_hash` 249280633, set `9b135b3e...` (T2/A). The file is right: go on. Step 2: client script "UIBM N2 Counter Reset" in Global: none. I closed my UI Builder tab before the import. |
| I | PASS | Retrieved set `c1fdec1195d9002081f4ae43789a3ff0`. Preview "Succeeded": Inserted 1, Updated 1, Collisions 0, Total 2, 0 preview problems. Commit "Succeeded in 0 Seconds". Local set `7d14db3283389b10d6401665eeaad360` complete: 2 `sys_update_xml` rows, 4 log rows, all Info. Page row: `sys_created_on` kept from T2 (20:02:56 UTC, the file time), `sys_mod_count` 1, as the answer says. |
| Q | PASS | `--urls` printed the 2 URLs the answer names. Run with `--global --alias pdi`: 2 commands, `-a pdi`; RESULT clean (0/0/0). **Other rows unchanged:** I read the 12 T2/A rows again (`readback-t2rows/`) and compared with T2/A `records.json`: the only differences are in the page row (`composition`, `layout`, `required_translations`); the other 11 rows are as written by T2. |
| R | PASS | `/now/uibm-n2/home`: `0`, "+", "−", "Reset" (stacked). "+" x3 = 3; Reset = 0; "−" = -1; Reset = 0. No console error. |
| B | PASS | Editor: no repair prompt; Body > Heading 1, Button 1, Button 2, Button 3; Button 3 Events: "Button clicked" > "Execute - Client script, UIBM N2 Counter Reset". Client scripts list shows the new script. No extra group node. Save disabled; nothing saved. |
| S | not run | no natural change |
| N | not run | not asked for T11 |

## The answer's untested guesses
- Nobody saved the page after the T2 commit: true (guid/hash pair matches).
- Re-import with `update_guid_history` from `--previous`: no collision, page updated.
- New button with default variant: renders like the other two.

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
Page `499ea3422ce44b9d96d3056beb976616` changed; new client script `ee83da61711b4467bc60450ea665f435`. Retrieved set `c1fdec1195d9002081f4ae43789a3ff0`, local set `7d14db3283389b10d6401665eeaad360`. Added: `readback/`, `readback-t2rows/`.
