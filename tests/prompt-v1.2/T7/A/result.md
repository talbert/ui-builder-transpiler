# T7 path A (update set XML) result, prompt v1.2

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS, S not run, N not asked.
dev435256, UI Builder 30.1.12, admin. 2026-11-29, about 19:31 to 19:41 Denver.

## Pre-flight (read-only)
| # | Check | Result |
|---|---|---|
| 1 | `itil` sys_id | `282bf1fac6112285017366cb5f867469` (as written; no rewrite needed) |
| 2 | Path `uibm-v7` free under `/now/` | Only the T7/C row in `x_906694_uibm_v7` (`/x/906694/`), which the answer says is no clash (ID-006!). No path `uibm`. OK |
| 3 | Names `UIBM V7` free | **Not empty:** `sys_ux_app_config` "UIBM V7 Workspace" and `sys_ux_applicability` "UIBM V7 Agents" exist, both in the T7/C app scope. The check does not say what to do then. I went on, because they are rows of another scope with other sys_ids (see prompt problems) |

## Step 0 (source page, export, splice)
- Option A of the answer. The registry query found the T7/C workspace (`789a7b44…`, app config `18cca48d…`, made by `Workspace()` 8 minutes earlier). Route query: record route `5c315e3b…`, screen type `3571fcdd…`. Screen query: page **`197bfdb8b0e846cd98e54be04b03e194`** ("Record Default", scope `x_906694_uibm_v7`). Client scripts of that page: 0 rows (the browser export is an empty `<unload/>`).
- Export > XML: in the browser, `sys_ux_macroponent_list.do?UNL&sysparm_query=sys_id=197bfdb8…` gave an `<unload>` file of 71,381 characters with 45 fields. The browser tool cannot save a file that big, so I wrote the same `<unload>` file from a `now-sdk query` read of the row (`tester/mk_unload.py`, `sys_tags` left out as the browser export does) and compared **every field by SHA-256 and length with the browser export: all 45 equal**. Saved as `export/record-page.xml` (71,229 bytes; the byte difference is only XML escaping) and `export/record-page-scripts.xml` (empty unload).
- `splice_record_page.py records.json --export export/`: exit 0, "copied page 197bfdb8… -> fb8e8ebc50b34661aa12894e4189a829 (UIBM V7 Workspace Record Default)", 0 client scripts, 67 other sys_ids named (same instance).
- `check_page.py records.json`: 0 errors, 0 warnings, 52 notes, RESULT clean.
- `to_update_set.py … --scope global`: "wrote UIBM V7 Workspace.xml: 155325 bytes, 30 rows", check 0/0/53 notes, RESULT clean. (The first run hung for minutes on an iCloud-evicted `prompt/tools/__pycache__/check_page.cpython-314.pyc`; after `brctl download` it ran in seconds. Not an answer problem.)

## I
Upload by `/upload.do?...&sysparm_target=sys_remote_update_set`: retrieved set `3d292356954b1a2c2961b83064dcf5c8` "UIBM V7 Workspace", Loaded. Preview: Previewed, Inserted 30, Collisions 0, Total 30, 0 `sys_update_preview_problem` rows. Commit (19:36:09): committed. Local set `5aeb9b6283b01b10d6401665eeaad378`, state complete, 30 `sys_update_xml` rows, `sys_update_set_log` 32 rows, all Info.

## Q
`verify_readback.py records.json readback/ --alias pdi` (the `now-sdk` form the answer allows): 0 errors, 0 warnings, 0 notes, RESULT clean (ACL defaults included).

## R (admin)
- `/now/uibm-v7/home`: "You don't have any dashboards yet"; Home and List.
- `/now/uibm-v7/list`: opened on "My Lists" (remembered); tab "Lists" shows **one** category "UIBM V7 Incidents" > "UIBM V7 Active incidents" (so the Global workspace shows its own list menu, not the T7/C one with the same names). The list "UIBM V7 Incidents - UIBM V7 Active incidents": 169 rows.
- Click on INC0010134: tab at `/now/uibm-v7/record/incident/1eb993e283701b10d6401665eeaad3ca` with the full form and Save; no console error. No "UIBM V8 Ping" here (T8 negative).

## B
`/now/builder/ui/edit/experience/43b820a1…/1cdfe1eb…/709a74ab…`: "UIBM V7 Workspace Record Default" opened in under 30 s, Global, no scope banner, no repair prompt, 2 warnings, Save disabled. No Save.

## S, N
S not run (no natural change). N not asked. Access checks (itil user, canvas_user user) not run: no impersonation.

## The answer's untested guesses
| Guess | Result |
|---|---|
| Source page from a `Workspace()` install works | Yes (a page of the T7/C install). |
| `chrome_tab` with an empty `newTabMenu` | Imports clean; the tab bar shows **no "+"** button (the T7/C workspace, with one "New incident" entry, shows "+"). Works as meant. |
| ~60 stock sys_ids named by the page | 67 named; all exist (same instance); page works. |
| Non-admin `itil` list (G-P26) | Not run. |
| `<sys_policy/>` empty | Fine (read-back clean). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | Pre-flight 3 ("names free") is not scope-aware: rows of a Fluent app with the same names make it fail, and the answer does not say whether that blocks. Here it did not matter. Say "in Global" or name the scope in the query (`^sys_scope=global`). | 15.1 pre-flight, APPLY_STEPS |
| 2 | "Export > XML" still means a 70 KB browser download. The `now-sdk query` read of the row is an equal source (proved again: 45 of 45 fields equal). Offer it as a second way. (Same as v1.1 note 2.) | 4.5, WSP-032 |
| 3 | Nit: the answer names the manifest `UIBM V7 Workspace.xml.manifest.json`; the tool writes `UIBM V7 Workspace.manifest.json`. | 14.1 / tools README |

## sys_ids created
All 30 rows of `records.json` (ids as written; page `fb8e8ebc50b34661aa12894e4189a829`), retrieved set `3d292356954b1a2c2961b83064dcf5c8`, local set `5aeb9b6283b01b10d6401665eeaad378`.
Files added: `export/`, `tester/` (`mk_unload.py`, `records.before-splice.json`, `to_update_set.log`), `readback/`, `UIBM V7 Workspace.xml`, `UIBM V7 Workspace.manifest.json`; `records.json` was changed by the splice (the answer's design).
