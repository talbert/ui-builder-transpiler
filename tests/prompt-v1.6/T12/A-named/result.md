# T12 path A, named global app ("UIBM M12 Named"): result

**Status: PASS** (I, Q, R, B pass; S not run; N later by the final step). No hand fix.

Tester run 2026-11-30, about 11:49 to 11:58 Denver. dev435256, UI Builder 30.1.12, admin. The session's current application (Global) and update set (Default [Global]) were the same before and after.

## Pre-flight (as the answer says, all with `-a pdi`)
| # | Check | Result |
|---|---|---|
| 0.1 | app `e50fc91ae89342c9bb1e4b6cf36f6751` (required) | exists (read at 11:49, before the import): name "UIBM Scope Test B GlobalApp", scope `global`, source `global`, version 0.0.1 |
| 0.2 | `itil` sys_id (required) | `282bf1fac6112285017366cb5f867469`, matches |
| 0.3 | path `uibm-m12b` free | yes |
| 0.4 | app config name free in the app | yes |
| 0.5 | UI Builder version | 30.1.12 |

Action from the answer's table: row "0.1 `version`: any value: rebuild with it". The file was written with an empty `application_version`, so the tester ran the answer's own rebuild command with `--scope-version 0.0.1` (11:50). Output: `wrote uibm_m12_named.xml: 36693 bytes, 11 rows`, `manifest: uibm_m12_named.manifest.json`, check 0/0/1 (U13), clean. The only change in the file: `<application_version>0.0.1</application_version>` (and new set sys_id/dates). This is a step the answer asks for, not a hand fix. Source `global` matched, so no `sed`.

## Letters
| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set `b30f60e1c344e393ad3e87e616fe5254` (application = the app). Preview: Inserted 11, Collisions 0, Total 11; 0 preview problems. Commit at 11:51:58. Local set `204bb23e83b09b10d6401665eeaad3df` (complete, application = the app): 11 `sys_update_xml` rows, 13 log rows, all Info |
| Q | PASS | `verify_readback.py` (the 10 commands of `verify_commands.txt`, all with `-a pdi`): 0/0/0, RESULT clean. ACL `1be7bbe3caba4bacbfde902d98ade601` `now.uibm-m12b.*`: active, read, ux_route, admin_overrides, allow; one role row `itil`. Right application: registry, app config, page, ACL and role row have `sys_scope` = `sys_package` = `e50fc91ae89342c9bb1e4b6cf36f6751` |
| R | PASS | `/now/uibm-m12b/home`: heading "Scope test M12", button "Show message" (default variant, outlined; inner button 138x32). Click: light blue info banner "Hello", info icon, X, top centre. No console error |
| B | PASS | Opens with no repair prompt; tree Body > Heading 1, Button 1, no extra group node; client script "UIBM M12 Named Show hello". Banner "Different application scope. The page is in UIBM Scope Test B GlobalApp." with "Edit in original scope"; Save disabled. As the answer said (check 6, ID-026). Not saved |
| S | not run | No natural change |
| N | later | For the final N step |

Page URL for N: `https://dev435256.service-now.com/now/uibm-m12b/home`

## Answer's untested guesses and how they came out
- Empty `application_version` "also committed for a named global app (ENV-006)": not tested here, because the answer's own table says to rebuild with the read version, and the tester followed it. With 0.0.1 it committed clean.
- `unique_name` source `global`: matched (`sys_app.source` = `global`); read back as written.
- `itil` sys_id: matched.
- Scope banner in the editor: shown, as predicted.
- The answer names its manifest `uibm_m12_named.manifest.json`, the name the tool printed (also on the rebuild).
- Saved `verify_commands.txt`: every `now-sdk` line has `-a pdi`; no placeholder.
- Access by impersonation (check 7): left for the N step.

## Hand fixes
None.

## Prompt problems found
- **Always a rebuild step for a named global app** (1.2, CHK-002!, ID-019, 15.3). The answer wrote an empty version on purpose and then told the user to rebuild for "any value". So every user must run a rebuild before the import. In v1.2 to v1.5 the A-named answers wrote 0.0.1 and needed no rebuild. Not a failure, but one more user step. The prompt should say: write the best-guess version (0.0.1 for a new app) and rebuild only on a mismatch.
- No default button label (15.1 P6, P13).

## Records left
The 11 rows (sys_ids as in `records.json`), retrieved set `b30f60e1c344e393ad3e87e616fe5254`, local set `204bb23e83b09b10d6401665eeaad3df`. No incident changed. `uibm_m12_named.xml` and the manifest were rewritten by the answer's rebuild command. Added `readback/`.
