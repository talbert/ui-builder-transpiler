# T8 path A (update set XML) result, prompt v1.2

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS, S not run, N PASS.
dev435256, UI Builder 30.1.12, admin. 2026-11-29, about 19:31 to 19:42 Denver.

## Pre-flight (read-only)
| # | Check | Result |
|---|---|---|
| 1 | UI Builder version | 30.1.12 |
| 2 | `itil` | `282bf1fac6112285017366cb5f867469` (no rewrite) |
| 3 | Path `uibm-v8` under `/now/` | only the T8/C row in `x_906694_uibm_v8` (no clash, ID-006!) |
| 4 | Incident layouts | 9 rows; none names the new config `e31e5abe…` |
| 5 | `action_name=uibm_v8_ping` | **Not empty:** one row `60c4227d…`, the T8/C assignment (scope `x_906694_uibm_v8`). The answer expects empty and gives no next step. I went on (see N and prompt problems) |

## Finish (export, splice, write)
- The answer names no exact source, only "a workspace made with Fluent `Workspace()`". Choice: the record page of T8/C, **`a2f7cc63f8ed42e0afacb1505d9a1e48`** (app config `021fe045…` > record route `a975bb0f…` > screen type `59f0bfdf…` > screen `a705c4e0…`), installed 8 minutes earlier. No client scripts.
- Export > XML compared with a `now-sdk query` read field by field (SHA-256): 45 of 45 equal. Saved as `export/record_page.xml` (+ empty `export/record_page_scripts.xml`), made by `tester/mk_unload.py`.
- `TOOLS=../../../../prompt/tools sh finish.sh export`: "copied page a2f7cc63… -> 59cadc857f964394bf23f686f802e2be (UIBM V8 Workspace Record Default)", 0 client scripts, 67 other sys_ids; "wrote uibm-v8-workspace.xml: 159448 bytes, 32 rows", check 0/0/53 notes, RESULT clean.

## I
Retrieved set `04828a3c1098371a26192daa58a38b02` "UIBM V8 Workspace". Preview: Inserted 32, Collisions 0, Total 32, 0 problems. Commit "Succeeded in 2 Seconds" (19:36:44). Local set `7e0c17a283b01b10d6401665eeaad3e5`, complete, 32 `sys_update_xml` rows, log 34 rows all Info.

## Q
`verify_readback.py records.json readback/ --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. This includes the three action rows the answer flagged (no printed path A template: `sys_ux_action_config`, `sys_ux_m2m_action_assignment_action_config`, `sys_ux_form_action_layout`) and the ACL defaults.

## R
- `/now/uibm-v8/home`: "You don't have any dashboards yet". `/now/uibm-v8/list`: "No lists available" (expected, WSP-033).
- INC0010134 "UIBM V8 test A" at `/now/uibm-v8/record/incident/1eb993e2…`: Save and **one** "UIBM V8 Ping". Click: info message "Ping" at the top of the form. (I used this incident, made before for both T8 runs, instead of a new "UIBM V8 ping test" one.)

## B
`/now/builder/ui/edit/experience/fe001246…/f26ca624…/2f9e82b3…`: "UIBM V8 Workspace Record Default" opened in under 30 s, no repair prompt, 2 warnings, Save disabled. No Save.

## N
| Case | Result |
|---|---|
| "Other V8 test" (INC0010135) in this workspace | no Ping, Save there. PASS |
| INC0010134 in Service Operations Workspace | no Ping in the bar or "More actions". PASS |
| INC0010134 in the T7/A workspace `/now/uibm-v7/...` | no Ping. PASS |
| INC0010134 in the T8/C workspace `/x/906694/uibm-v8/...` | one Ping only (the T8/C one). PASS |
| Access by impersonation | not run |

## The answer's untested guesses
| Guess | Result |
|---|---|
| The three action tables without a printed path A template | Import clean, read-back clean, button works. |
| `client_script` action + `experience_restricted` true | Works: shows only in this workspace. |
| `required_user_role_names` `snc_internal` | Admin sees it; non-admin not checked. |
| No `listConfigId` gives "No lists available" | Confirmed. |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | Pre-flight 5 expects no assignment with `action_name` `uibm_v8_ping`, but does not say what to do if one exists. Here the T8/C row had the same name; the two rows lived side by side with no clash (each workspace shows only its own). Say that a row in another scope with its own `experience_restricted` config is no blocker. | APPLY_STEPS pre-flight, ACT-005!/ACT-024 |
| 2 | Same as T7/A note 2: offer the `now-sdk query` read as an equal source to Export > XML. | 4.5, WSP-032 |
| 3 | Nit: `finish.sh` calls `to_update_set.py` without `--scope global` (the T7/A answer passes it). The output was Global anyway. | tools, 14.1 |

## sys_ids created
32 rows of `records.json` (page `59cadc857f964394bf23f686f802e2be`), retrieved set `04828a3c1098371a26192daa58a38b02`, local set `7e0c17a283b01b10d6401665eeaad3e5`. Files added: `export/`, `tester/`, `readback/`, `records.before-splice.json`, `uibm-v8-workspace.xml` (+ manifest); `records.json` changed by the splice.
