# T11 path A (update set XML, change of T2/A), result

Tester run 2026-11-30, about 14:41 to 14:46 Denver. dev435256, UI Builder 30.1.12, admin. On top of T2/A of this rerun.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | New script `6d861e50aaaaa0ca7289614c7d8261af`: no row. Newest local version of the page `sys_ux_macroponent_6f9970f3...`: `update_guid` `c599936d2ee2fdab47fd652988476492`, `payload_hash` 2072215930, in the T2/A local set: exactly the pair the answer expects (case 2a). So the file was right; no Export needed. |
| I | PASS | Upload: retrieved set `08f3993e51624fc301f53697de54a478`. Preview "Succeeded", Collisions 0, Total 2. Commit. Local set `3a326b7a83f89b10d6401665eeaad319` complete: 2 rows (the client script and the page), 4 log rows, all Info. |
| Q | PASS | `readback_commands.sh` (2 commands, `-a pdi`), `verify_readback.py records.json readback`: 0 errors, 0 warnings, 0 notes, clean. **Other T2 rows unchanged:** I read all 10 T2/A tables again (`T2/A/readback-after-T11/`) and compared with the T2 read-back from before T11: only the page `6f9970f3...` changed (`composition`, `layout`, `required_translations`); every other T2 row is the same. The page keeps `sys_created_on` (21:07:32 UTC, from the T2 file). |
| R | PASS | `/now/uibm-j2/home`: "0", then "+", "−", "Reset" in a column. "+" x3 = 3, Reset = 0, "−" = -1, Reset = 0. No console error. |
| B | PASS | Editor URL: no repair prompt; Body > Heading 1, Button 1, Button 2, Button 3; Button 3 Events: "Button clicked" > "Execute - Client script" "UIBM J2 Counter Reset". Save disabled; nothing saved. |
| S | not run | no natural change |
| N | not run | access unchanged (ACL rows not in the file); plan's final step |

## Checks for this group
- Heading `level` written; all three Buttons only `label` (H.3); `bundles` `[]`.
- Saved files: `readback_commands.sh` (`-a pdi`), `readback_urls.txt` (host filled). No placeholder.
- Step 2b of the answer says "Use **Export to XML**" in the browser. I did not need it (case 2a). If a user needs 2b, that step is a browser download (testers must build the file from a `now-sdk` read instead).

## The answer's untested guesses
- Nobody saved the T2 page since the import: true (guid/hash pair as written).
- 2 rows, log 4 rows: true.

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
New `sys_ux_client_script` `6d861e50aaaaa0ca7289614c7d8261af`; page `6f9970f3...` updated (`sys_mod_count` 1). Retrieved set `08f3993e51624fc301f53697de54a478`, local set `3a326b7a83f89b10d6401665eeaad319`. Files added: `readback/`.
