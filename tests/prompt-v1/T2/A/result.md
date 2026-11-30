# T2/A result: UIBM P2 Counter, path A (update set XML)

**Status: PASS** (I, Q, R, B, S pass; N not run). dev435256, UI Builder 30.1.12, 2026-11-29 about 10:27 to 10:55 Denver time. Applied exactly as `answer.md` says. No hand fix. **Left applied for T11.**

| Letter | Status | What I saw |
|---|---|---|
| I | PASS | Pre-flight as in T1/A (path free, `itil` id matches). Retrieved set "UIBM P2 Counter" `f3c24c2ebc7cfde8fd419fe20f28eabb`: Preview `previewed`, 0 preview problems; Commit "Succeeded in 0 Seconds". Local set `d7cf556a83fc9710d6401665eeaad39b` (complete): `sys_update_set_log` 15 rows, all `Info`; `sys_update_xml` 13 rows (expected 13). |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 0 notes (13 rows incl. two client scripts and the ACL pair). |
| R | PASS | `/now/uibm-p2/home`: H1 "0", buttons "+" and "−". `+` twice -> "2"; `−` three times -> "-1". No console error. |
| B | PASS | Experience page: `/now/uibm-p2/`, Global, Workspace App Shell, Roles "itil". Editor: no repair prompt; tree Body > Heading 1, Button 1, Button 2; client scripts "UIBM P2 Counter Add one" and "UIBM P2 Counter Take away one"; Button 1 > Events: "Button clicked" -> "Execute - Client script: UIBM P2 Counter Add one". |
| S | PASS (no write) | Selected Body (the page's main node): Save stays disabled, so nothing could be saved. `sys_ux_macroponent` `36937f33...` still `sys_mod_count` 0. |
| N | NOT RUN | Needs a login as a user without `itil`; not done. |

## Hand fixes
None.

## Deviations and notes
- Same `path` `uibm-p2` as T2/C (two registries); each URL serves its own page. See `../../results-T1-T3.md`.

## sys_ids created
| Table | sys_id |
|---|---|
| `sys_ux_app_config` | `7d6ec931516c4533a61f72f6682ceecc` |
| `sys_ux_page_registry` | `0ba4d4d05513487a9c3b02b737a6aba9` |
| `sys_ux_page_property` | `44b01bc8868842e1b559b80f1a875467`, `252afdc6cea64cf2b264d2bb22474f34` |
| `sys_ux_screen_type` | `e9fcabbbfc4b499b92804c07c446f8b3` |
| `sys_ux_app_route` | `09fb983c7ed64aad87ad4f44c97b7829` |
| `sys_ux_macroponent` | `36937f33daab4d92a7608f7f36720e41` |
| `sys_ux_client_script` | `a8994ff94b414d05b29e114e95567752`, `da841f0488e144d18da3267daa392a36` |
| `sys_ux_screen` | `41cb91ac72d64e02afab51d51924225d` |
| `sys_uib_screen_test_values` | `106e5e18f8054e0bb80885ffdf1042c6` |
| `sys_security_acl` | `a7ab81ec6444409495d95d723642c497` |
| `sys_security_acl_role` | `33800c41be494c629f352a8b8150a909` |
| `sys_remote_update_set` | `f3c24c2ebc7cfde8fd419fe20f28eabb` |
| `sys_update_set` | `d7cf556a83fc9710d6401665eeaad39b` |
