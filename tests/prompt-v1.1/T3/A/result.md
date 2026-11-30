# T3/A result: UIBM Q3 Incidents, path A (update set XML), prompt v1.1

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS (with a note on the editor URL), S not run, N not run.
dev435256, UI Builder 30.1.12, admin, 2026-11-29 about 15:03 to 15:30 Denver time. Tester for T3 (v1.1). Applied as `answer.md` says. No hand fix.

| Letter | Status | What I saw |
|---|---|---|
| I | PASS | Retrieved set "UIBM Q3 Incidents" `1e903dfc54d26f46535c7230cfe9a387`: Preview `previewed`, 0 `sys_update_preview_problem` rows; Commit at 15:10. Local set `a80f5e228378d710d6401665eeaad335` (complete): `sys_update_set_log` 16 rows, all `Info`; `sys_update_xml` 14 rows (expected 14). |
| Q | PASS | `verify_readback.py` over 10 read-back files: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-q3.*`: active true, admin_overrides true, decision_type allow; role row `fe7b860a84494c68b565746ced785e48` -> `itil` `282bf1fac6112285017366cb5f867469`. |
| R | PASS | See below. |
| B | PASS (note) | Both pages open with no repair prompt and the trees the answer says. The answer's editor URLs do not open the editor (see note). |
| S | not run | No natural change. Save stayed disabled; nothing pressed. |
| N | not run | Needs a login as a user without `itil`; no impersonation allowed. |

## Pre-flight (all read-only)
1. `sys_user_role` `name=itil`: one row, `282bf1fac6112285017366cb5f867469` (same as the file; no change needed).
2. `sys_ux_page_registry` `path=uibm-q3^ORpathSTARTSWITHuibm-q3/`: 0 rows.
3. `sys_scope` `scope=sn_ui_builder`: version 30.1.12 (this form works through `now-sdk query`; the v1.0 `sys_store_app` form gave 403).
4. Components: 5 rows (Heading, Stylized text, Card Base Container, Page Template, Workspace App Shell).
5. Active incidents: many.

## I (apply)
- Upload: I first used the URL in the test rules, `upload.do?sysparm_referring_url=sys_remote_update_set_list.do`. That page is the generic upload page: the message said "File uibm_q3_incidents.xml uploaded", and **no retrieved set was made** (no `sys_remote_update_set` row, no `sys_attachment` row). With `&sysparm_target=sys_remote_update_set` added (the form the platform's "Import Update Set from XML" link uses), the set loaded. This is a test-harness note, not a fault of the answer: the answer says "Retrieved Update Sets > Import Update Set from XML", which is the right link.
- Preview and Commit in my own tab. Nothing else changed.

## R
`/now/uibm-q3/home` (admin): heading "UIBM Q3 Incidents" and **10 cards** (`now-card` x 10). Each card: number as a heading, short description as stylized text. The data came in a few seconds after the page (first look: heading only; 5 s later: 10 cards). No console error.
- Order at 15:12: INC0010111, 0110, 0108, 0109, 0107, 0106, 0105, 0104, 0102, 0101. This is the same set as `incident` `active=true^ORDERBYDESCsys_created_on` limit 10 (INC0010111 was made by another tester a minute before; INC0010108 and INC0010109 have the same `sys_created_on` second, so their order is not fixed).
- Card 1: click on INC0010105 -> `/now/uibm-q3/detail/fd4121a28330d710d6401665eeaad35a`; page shows "INC0010105", "Short description: UIBM P4 test A1", "State: New". Correct for that record.
- Card 2: click on INC0010102 -> `/now/uibm-q3/detail/618c72de83f85710d6401665eeaad370`; page shows "INC0010102", "Short description: UIBM Z2 G-P02 updated by Update Record and form G-P07", "State: In Progress". Correct (state 2).
- The detail page shows the number with no "Number:" label (the answer said "the number as heading"; as designed).

## B
- The answer's URL `/now/builder/ui/edit/experience/0d3ccde824e34370a085c293acb0b8ae/home/881bdb28e9b440e680a4bf9727c45db5` (route **name** `home`) does **not** open the page editor: UI Builder goes to the experience page `/now/builder/ui/experience/0d3ccde8...` (same on path C, tried 2 times). The experience page itself is fine: `/now/uibm-q3/`, scope Global, Workspace App Shell, Roles `itil`, pages Home `/home/` (Landing) and Detail `/detail/{sysId}`.
- With the route **sys_id** in the middle (`.../0d3ccde8.../99b8294f1e854474b8aa92216037ed71/881bdb28...`, which is also the URL UI Builder writes when you click a variant), the editor opens:
  - Home: no repair prompt; tree Body > Heading 1, Repeater 1 > Card Base Container 1 > Heading 2, Stylized text 1; **no extra group node**; data resource "Look Up Records 1"; stage shows the cards; 1 warning (Accessibility: "Provide a concise description ... Card Base Container"); Save disabled.
  - Detail (`.../8a9f96842ee24ceab18085b6264eb565/51e54a79...`): Heading 1, Stylized text 1, Stylized text 2; "Look Up Records 1"; "Test values (1)" and "Missing test values for URL parameters", as the answer said.
- B counts as PASS because the pages open with no repair and the trees match; the wrong URL form is a prompt problem (P-1 below).

## The answer's untested guesses
| Guess | Result |
|---|---|
| Whole shape (repeater of cards, card click to a detail page that reads `sysId` from the URL), "proved by PV1-T3 after its fix" | Worked with no fix. |
| `CONCAT` of `JSON_LITERAL` + `DATA_OUTPUT_BINDING` `results[0]` for the labels | Worked ("Short description: ...", "State: ..."). |
| Stylized text `text` bound to data | Worked (card short description, detail lines). |
| Event targets with 10 keys | Worked (navigation fires). |
| `bundles` and screen `event_mappings` as `[]` | Worked (import clean, page runs, editor opens). |
| No `sys_uib_screen_test_values` row | Editor shows only the "Missing test values" notice; no harm. |
| `admin_overrides` true lets admin through | Admin opened both pages. Refusal for a user without `itil`: not tested (N not run). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| P-1 | The editor URL `/now/builder/ui/edit/experience/<registry>/<route>/<screen>` does not say what `<route>` is. Both answers put the route **name** (`home`, `detail`). With a name, UI Builder 30.1.12 does not open the page; it goes to the experience page. The `<route>` part must be the `sys_ux_app_route` sys_id. Also, the experience page `/now/builder/ui/experience/<registry sys_id>` opens fine (the prompt says `<app config>` there stays blank; with the registry sys_id it works). | 14.3 check table (Editor row, line 1892), EXP-015 |
| P-2 | The answer's check 3 gives the `--urls` browser path for read-back; the tool's `--alias` form also works for path A and is faster. Small. | 14.3 |

## sys_ids created
All 14 rows of `records.json` (ids as written), plus:
| Table | sys_id |
|---|---|
| `sys_remote_update_set` | `1e903dfc54d26f46535c7230cfe9a387` |
| `sys_update_set` (local) | `a80f5e228378d710d6401665eeaad335` |

## Files added in this folder
`readback/` (10 JSON files).
