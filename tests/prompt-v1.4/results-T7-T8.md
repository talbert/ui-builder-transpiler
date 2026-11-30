# Prompt v1.4 full rerun: results of T7 and T8 (2026-11-30)

dev435256, UI Builder 30.1.12, admin. About 01:38 to 01:57 Denver. Order: T7/C and T8/C first (install), then T7/A and T8/A. Path C: `npx now-sdk build`, `npx now-sdk install -a pdi` (`node_modules` was already there). Path A: upload, Preview, Commit. Q by `prompt/tools/verify_readback.py`. Details in `T7/A`, `T7/C`, `T8/A`, `T8/C` `result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T7/C | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 32 rows; "UIBM X7 Incidents" > "UIBM X7 Active incidents"; a row click opens the record page. |
| T8/C | PASS | PASS | PASS | PASS (note) | not run | PASS | **PASS** | 36 rows; "UIBM X8 Ping" only on "UIBM X8" incidents and only in this workspace; click shows "Ping". First editor open stayed blank over 90 s; a reload opened it. |
| T7/A | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | Record page spliced from the T7/C page; 30 rows; list and row click work. |
| T8/A | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | Record page spliced from the T8/C page; 32 rows; button, condition and restriction work; `/list` says "No lists available". |

No hand fix in any run. S was not run (no natural change). On path C the editor banner says "Different application scope. The page is in UIBM X7 Fluent." (or X8) with "Edit in original scope". Access by impersonation is left to the final N step (PLAN.md).

## Compared with v1.0 to v1.3

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | Change |
|---|---|---|---|---|---|---|
| T7/A | FAIL (I: export could not be spliced) | PASS | PASS | PASS | PASS | same as v1.1 to v1.3; better than v1.0 |
| T7/C | PASS | not rerun | PASS | PASS | PASS | same |
| T8/A | FAIL (I: R21) | PASS | PASS | PASS | PASS | same as v1.1 to v1.3; better than v1.0 |
| T8/C | FAIL (I: `client_action: ''`, literal values) | PASS | PASS | PASS | PASS | same as v1.1 to v1.3; better than v1.0 |

**No regression.** The v1.4 changes (templates A.1, A.2, `check_page.py`, `event_mappings` `[]` on screens) built, imported and installed clean in all four runs. v1.4 improvement seen: the T7/A answer now splices with `-o records.spliced.json` (the v1.3 problem T7A-1 is fixed).

## Choices I made
- Source record page for path A: T7/A used the T7/C page `cd69cf27681844379155ce0b4df0925d`; T8/A used the T8/C page `82629caf7ed6484aa49f2761088f485e`. Both are customer-owned `Workspace()` pages with no client scripts. Neither answer names a page that does not exist; both ask for "a workspace you made".
- Export > XML: the browser tool cannot save a 71 KB download. I fetched the real export text in the browser and made each file from a `now-sdk` read plus the 12 short lines the read lacks. Every field's text has the same SHA-256 as in the browser export. The files are 78 characters shorter only because reference fields have no `display_value` attributes (the splice tool does not read them). v1.3 reached a byte-for-byte match; mine is field-for-field.
- Test incidents (made through the Table API): INC0010159 "UIBM X7 test C", INC0010160 "UIBM X7 test A", INC0010161 "UIBM X8 test C", INC0010162 "UIBM X8 test A", INC0010163 "Other X8 test".
- T8/C Q: the saved `verify_commands.txt` has `<alias>` in it; I made the commands again with `--alias pdi`, as the answer's text says.

## T8 button checks (both paths)
| Where | "UIBM X8" incident | "Other X8 test" |
|---|---|---|
| T8/C workspace `/x/906694/uibm-x8` | one Ping (the C one); click shows "Ping" | none, Save is there |
| T8/A workspace `/now/uibm-x8` | one Ping (the A one); click shows "Ping" | none, Save is there |
| T7/C workspace `/x/906694/uibm-x7` | none | - |
| T7/A workspace `/now/uibm-x7` | none | - |
| Service Operations Workspace | none; Save, Create incident task, Assign to me, Resolve | - |

## Prompt problems found
| # | Problem | Section | Runs |
|---|---|---|---|
| T7A-1 (minor) | The answer counts the stand-in row twice: "30 rows, 31 after the splice", "expect 31 rows". The splice fills the stand-in; the real count is 30 (log 32). | 4.5, 15.2 | T7/A |
| T8C-1 (minor) | The saved `verify_commands.txt` holds the literal `<alias>`, so the file cannot be run as it is. | 14.3, CHK-002!, tools | T8/C |

## Platform facts seen (not new)
- Two experience-restricted declarative actions with the same `action_name` (`uibm_x8_ping`), one in Global and one in `x_906694_uibm_x8`, each in its own action config: each workspace shows exactly one button (as v1.2 and v1.3).
- The first UI Builder or workspace open can hang (blank or spinner over 90 s) while other testers use the instance; a reload fixed it (as v1.3).
- The stock List page opens on the "My Lists" tab when the admin has a personal list; the list menu lists are on the "Lists" tab.
No new platform fact was proved in this group.

## Environment note
The Mac disk was full for a few minutes during the run (121 MB free, then 4 GB): one read-back command failed with "No space left on device" and was run again. No result depends on the failed run.

The session's application (Global) and update set (Default [Global]) were not changed by these runs (banner seen the same at start and end).

## Records left on the instance
T7/C: app `fc4d077feb847ea7ffe2e88a41d00c69` (32 rows). T8/C: app `fddd40f3fda002f66304f168809bfa99` (36 rows). T7/A: 30 rows, retrieved set `3c2ea629d9ed3beb5b4a04e6b5953b6a`, local set `7c717cf683fc1b10d6401665eeaad3d1`. T8/A: 32 rows, retrieved set `81970b908d4d3c711c8e679da17b6739`, local set `50d178ba83fc1b10d6401665eeaad37f`. The 5 incidents above. No record without the "UIBM" or "Other X8" prefix was changed.
