# T11 path A (update set XML, change of T2/A), result

Tester run 2026-11-30, about 12:00 to 12:03 Denver. dev435256, UI Builder 30.1.12, admin. Applied on top of T2/A (committed 11:56).

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | UI Builder 30.1.12. Newest `sys_update_xml` of `sys_ux_macroponent_1f7901bc22f54572a2990df2a9d9ab5a`: `update_guid` `b944e8e9190e9d7f681ffffb41537f5e`, `payload_hash` `-1113743830`, set `8b4cf636...` (the T2/A set): the pair the answer expects, so nobody saved the page. |
| I | PASS | Retrieved set "UIBM M2 Counter Reset" `853d5b84d7004d3575b3b6aa951cd7ab`. Preview: Inserted 1, Updated 1, Collisions 0, Total 2. Commit at 12:01:53: "Succeeded". Local set `658d76ba83f09b10d6401665eeaad3d1` complete; `sys_update_xml` 2 rows (page, new script), as the answer says; log 4 rows, all Info. |
| Q | PASS | `verify_commands.txt` (2 commands, `-a pdi`), `verify_readback.py`: 0 errors, 0 warnings, 0 notes, clean. **Other T2 rows unchanged:** I read the 10 T2 read-back files again after T11 and compared them byte by byte with the copy from before T11 (`T2/A/readback-before-T11/`): only `sys_ux_macroponent.json` changed, and in it only `composition`, `layout` and `required_translations`. The two old client scripts, the screen, route, registry, app config, page properties, screen collection and the ACL pair are the same. The new script `6da91bf7f2d649b8b2f147d442b43f20` is the only new row. `button_3`: `label` only. |
| R | PASS | `/now/uibm-m2/home`: 0 and buttons "+", "−", "Reset" in a column. "+" x3 = 3; Reset = 0; "−" = -1; Reset = 0. No console error. |
| B | PASS | Editor URL from the answer: no repair prompt; tree Heading 1, Button 1, Button 2, Button 3; no extra group node. Save disabled. Not saved. |
| S | not run | no natural change |
| N | not run | final step of the plan |

## The answer's untested guesses
- "Nobody saved the page since the T2 commit": true; the pre-flight proved it by the guid/hash pair.
- Button 3 with only `label` (default secondary): renders outlined like the other two.

## Hand fixes
None.

## Prompt problems found
None. (Check 3 uses the relative path `prompt/tools/...` from the repository root; it works from there. Note only.)

## Records on the instance
Page row `1f7901bc...` changed, new client script `6da91bf7...`. Retrieved set `853d5b84d7004d3575b3b6aa951cd7ab`, local set `658d76ba83f09b10d6401665eeaad3d1`. Files added: `readback/`.
