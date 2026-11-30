# T8 path A result (UIBM Q8 Workspace + form button, update set XML, prompt v1.1)

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS (note on the editor URL), N PASS, S not run. Pre-flight 3 and 4 found rows of T8/C (see below); I went on, as the test plan runs C before A.
dev435256, UI Builder 30.1.12, admin. 2026-11-29, about 15:12 to 15:20 Denver. Tester for T7/T8 (v1.1).

## Pre-flight (read-only)
| # | Check | Result |
|---|---|---|
| 1 | UI Builder version | 30.1.12 |
| 2 | `itil` | `282bf1fac6112285017366cb5f867469` |
| 3 | Path `uibm-q8` free | **1 row**: `aa71c99f…`, the T8/C registry in `x_906694_uibm_q8` (URL root `/x/906694/`). The answer expects "no row". No clash in fact (see R): the path is unique per URL root (v1.0 finding T-3). |
| 4 | Names free | `sys_ux_action_config` "UIBM Q8 Action Config" **exists** (T8/C, `efc0edd5…`); no app config "UIBM Q8"; no `uibm_q8_ping` assignment before T8/C. Same name, other sys_id: no clash at commit. |
| 5 | Source record page | No Global workspace of mine with `Q8`; **choice:** the T8/C `Workspace()` page "Record Default" `aebcb65f89e044a3a93d0763d1f87e85` (same as T7/A). No client scripts, no relays. |
| 6 | Platform ids | 4 rows (Workspace App Shell, List, Dashboards, Simple List). |

## Finishing steps
1. `{{itil_role_sys_id}}` replaced (one place); 0 left.
2. Export: same file as T7/A (`<unload>` of `aebcb65f…`, all 45 fields equal to the browser "Export > XML" by SHA-256; made from a `now-sdk query` read, see T7/A result). Saved as `record_page_export.xml`.
3. No client scripts on the source page (0 rows), so no script export.
4. `splice_record_page.py`: "copied page aebcb65f… -> e2a4d31093a94e6d86a4e3b056c50d38 (UIBM Q8 Workspace Record Default)", 0 scripts, 67 other ids.
5. `to_update_set.py … --scope global`: 32 rows, 0 errors, 0 warnings, 53 notes, **RESULT: clean**. `grep -c itil_role_sys_id` = 0.
6. Draft file deleted.

## I
Upload (`upload.do` with `sysparm_target=sys_remote_update_set`): retrieved set `bf9e5575ebe67fb9d8a0f76195fc6539`. Preview: "Succeeded in 2 Seconds", Collisions 0, Total 32, 0 problems. Commit: "Succeeded in 2 Seconds". Local set `0fa0a6ea8378d710d6401665eeaad30c`: 32 `sys_update_xml` rows; log 34 rows, all Info.

## Q
- ACL `c1d114f3…`: active, admin_overrides, allow; role row = itil.
- `sys_ux_form_action_layout` `table=incident`: the new "UIBM Q8 Incident Layout" `5569be03…` (action config `6c9c1d14…`, specificity 30, order -100, `use_layout_items_only` false) as written. The table also holds the T8/C layout with the same name and other old UIBM layouts.
- `verify_readback.py records.json readback/ --alias pdi`: 0 errors, 0 warnings, 0 notes, **RESULT: clean**.

## R
Incidents: INC0010109 "UIBM Q8 test A" (`f60e5e2a…`), INC0010110 "Other Q8 test" (`b20e5e2a…`) (made in T8/C).
- `/now/uibm-q8/home`: first load gave a white page at 6 s; the second load at 10 s showed "You don't have any dashboards yet". Side navigation: Home only (as the answer chose). "+" menu not opened.
- `/now/uibm-q8/record/incident/f60e5e2a…`: action bar "Save", "UIBM Q8 Ping". Click: info message "Ping".
- Check 12 (untested part), `/now/uibm-q8/list` with **no** `listConfigId`: the list menu says "No lists available. You can request list access from your admin."; the right side keeps a "Loading" spinner. No crash.
- The Global `/now/uibm-q8/` and the T8/C `/x/906694/uibm-q8/` both work side by side.

## N
- "Other Q8 test" in this workspace: Save and "…" only, no Ping.
- "UIBM Q8 test A" in Service Operations Workspace: no Ping (Save, Create incident task, Assign to me, Resolve).
- "UIBM Q8 test A" in the T7/A workspace `/now/uibm-q7/…`: Save only, no Ping.
- "UIBM Q8 test A" in the T8/C workspace `/x/906694/uibm-q8/…`: **one** "UIBM Q8 Ping" (that workspace's own button); the T8/A button does not add a second one.

## B
The answer's URL `…/52c26df3…/record/71dae035…` redirected to the overview (Global, Workspace App Shell, Roles "itil", 4 pages). With the route sys_id `/now/builder/ui/edit/experience/52c26df36bea4e5b8667eb5a5ebf797c/132f7491a6dd4ad6959a556ce6563adb/71dae035…` the page "UIBM Q8 Workspace Record Default" opened in about 30 s, no repair prompt, 2 warnings, Save disabled. No Save.

## S
Not run.

## The answer's untested guesses
| Guess | Result |
|---|---|
| Workspace with no `listConfigId` and no List item | Works; `/list` by hand shows "No lists available" and a spinner. |
| `client_script` + `experience_restricted` (path A) | Works: only in this workspace, only for "UIBM Q8" incidents. |
| Path A field lists of `sys_ux_action_config`, the m2m row and `sys_ux_form_action_layout` (A.6 fields + `description`) | Enough: the commit kept them and the button works. |
| `action_attributes` empty text | Works. |
| `use_layout_items_only` false: Save stays | Confirmed. |
| My layout is the only one in its action config, so other configs' layouts do not mix in | Confirmed: in this workspace only Save and Ping show, though 8 `incident` layouts exist. |
| Access as itil-only / canvas_user-only | Not run (no impersonation). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | Pre-flight 3 (`path=uibm-q8`) and 4 (`name STARTSWITH UIBM Q8`) do not look at the URL root or the scope, so a path C run of the same request makes them fail although nothing clashes. Filter the path check by root (`sys_scope=global` for `/now/`) and say that an equal name in another action config is fine. | 14.x pre-flight, ID-006, v1.0 T-3 |
| 2 | Editor URL with the route name redirects; needs the route sys_id. | 14.3 (check 11) |

## sys_ids created
All 32 rows of `records.json` (ids as written), plus retrieved set `bf9e5575ebe67fb9d8a0f76195fc6539`, local set `0fa0a6ea8378d710d6401665eeaad30c`.

## Files changed in this folder
`records.json` rewritten by finishing steps 1 and 4 (old one in `tester/records.before-finish.json`); added `record_page_export.xml`, `uibm_q8_workspace.xml` (+ manifest), `readback/`, `tester/mk_unload.py`; deleted the draft XML (step 6 of the answer).
