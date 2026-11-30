# T12 path A, scoped app ("UIBM M12 Scoped"): result

**Status: PASS** (I, Q, R, B pass; S not run; N later by the final step). No hand fix.

Tester run 2026-11-30, about 11:49 to 11:58 Denver. dev435256, UI Builder 30.1.12, admin. The session's current application (Global) and update set (Default [Global]) were the same before and after.

## Pre-flight (as the answer says, all with `-a pdi`)
| # | Check | Result |
|---|---|---|
| 0.1 | UI Builder version | 30.1.12 |
| 0.2 | app `6388e0404f5e45199962da3ba184869c` (required) | exists (read at 11:49, before the import): "UIBM Scope Test A", scope `x_906694_uibm_a`, source `x_906694_uibm_a`, version 0.0.1. Matches the file; no rebuild |
| 0.3 | `itil` sys_id | `282bf1fac6112285017366cb5f867469`, matches |
| 0.4 | company code | 906694 |
| 0.5 | path `uibm-m12a` free | yes |
| 0.6 | app config name free in the app | yes |
| 0.7 | ACL `x.906694.uibm-m12a.*` free | yes |

## Letters
| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set `c947107c0a92489b13553492163a3a0d` (application = the app). Preview: Inserted 11, Collisions 0, Total 11; 0 preview problems. Commit at 11:52:26. Local set `4b5b3a7e83b09b10d6401665eeaad317` (complete, application = the app): 11 `sys_update_xml` rows, 13 log rows, all Info |
| Q | PASS | `verify_readback.py`: 0/0/0, RESULT clean. ACL `bfcbfe485a7e4d82895cc6d4c7d9d56b` `x.906694.uibm-m12a.*`: active, read, ux_route, admin_overrides, allow; one role row `itil`. Right application: registry, app config, page, ACL and role row have `sys_scope` = `sys_package` = `6388e0404f5e45199962da3ba184869c` |
| R | PASS | `/x/906694/uibm-m12a/home`: heading "Scope test M12", button "Say hello" (default `secondary`, outlined; inner button 97x32). Click: light blue info banner "Hello", info icon, X, top centre. No console error |
| B | PASS | Opens with no repair prompt; tree Body > Heading 1, Button 1, no extra group node; client script "UIBM M12 Scoped Show hello". Banner "Different application scope. The page is in UIBM Scope Test A." with "Edit in original scope"; Save disabled. As the answer said (check 6). Not saved |
| S | not run | No natural change |
| N | later | For the final N step |

Page URL for N: `https://dev435256.service-now.com/x/906694/uibm-m12a/home`

## Answer's untested guesses and how they came out
- App version `0.0.1` (assumed): matched.
- `itil` sys_id and company code 906694: matched.
- ACL name `x.906694.uibm-m12a.*` (ACC-001!, partly tested when company code differs): the code is the same here; the ACL reads back as written. Refusal for non-`itil` users: N step.
- `unique_name` prefix `x_906694_uibm_a.`: read back as written.
- Button left at the default `secondary`: shows outlined.
- Manifest: the answer names `uibm_m12_scoped.manifest.json` from the tool's `manifest:` line; that file is in the folder.

## Hand fixes
None.

## Prompt problems found
None that caused a failure. No default button label (15.1 P6, P13).

## Records left
The 11 rows (sys_ids as in `records.json`), retrieved set `c947107c0a92489b13553492163a3a0d`, local set `4b5b3a7e83b09b10d6401665eeaad317`. No incident changed. Added `readback/`.
