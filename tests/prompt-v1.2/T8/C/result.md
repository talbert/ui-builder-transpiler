# T8 path C (Fluent) result, prompt v1.2

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS, S not run (banner recorded), N PASS.
dev435256, UI Builder 30.1.12, admin. 2026-11-29, about 19:22 to 19:31 Denver. SDK 4.14.3, alias `pdi`.

## Pre-flight (read-only)
| Check | Result |
|---|---|
| UI Builder version | 30.1.12 |
| Company code | 906694 |
| Path `uibm-v8` free | no row |
| Role `itil` | one row |
| Scope `x_906694_uibm_v8` free | no row |
| Names free (`UIBM V8 Action Config`, `UIBM V8 Workspace`) | no row |
| Test data | **none** existed. As the answer says ("make one if none"), I made INC0010133 "UIBM V8 test C", INC0010134 "UIBM V8 test A" and INC0010135 "Other V8 test" (REST insert as admin, 19:26) |

## I (install)
`npm install`; `npx now-sdk build -a pdi`: success, no `ERROR`, 36 files, no `author_elective_update`. `check_page.py ../built.json --copied a2f7cc63f8ed42e0afacb1505d9a1e48`: RESULT clean, 53 notes (the answer said 53). `npx now-sdk install -a pdi` (19:24:14 to 19:24:24): "Installation completed", app `24e5dcb919f4c522f8f9ee2feb0343e8`, rollback `283953ee83301b10d6401665eeaad356`. No "Duplicate entry" in `syslog`. `sys_metadata` in the app: 36 rows (= files).

## Q
`verify_readback.py built.json readback/ --alias pdi`: 0 errors, 0 warnings, 8 notes (V02 ACL role bound by name to `itil`; 7 x V06 `order` 1000 FILLED on the `Workspace()` page properties), RESULT clean.
Route ACL `e874b11b…` `x.906694.uibm-v8.*`: ux_route, read, active true, admin_overrides true, allow; one role row to `itil`. Registry `0a69d1db…` (path `uibm-v8`, admin_panel `021fe045…`) is the id the answer wrote into the `actionConfigId` property, so the literal from the first build (WSP-019, FLU-040) held.

## R
- `/x/906694/uibm-v8/record/incident/<INC0010133>`: action bar shows **Save** and **UIBM V8 Ping**.
- Click "UIBM V8 Ping": a blue info message "Ping" shows at the top of the form.

## B
`/now/builder/ui/edit/experience/0a69d1db…/a975bb0f…/a705c4e0…`: "Record Default" opened in under 30 s, no repair prompt, 2 warnings, Save disabled. No Save.

## S
Not run (path C). Banner: "Different application scope. The page is in UIBM V8 Fluent." with "Edit in original scope".

## N
| Case | Result |
|---|---|
| "Other V8 test" (INC0010135) in this workspace | No Ping button; Save still there. PASS |
| UIBM V8 incident in Service Operations Workspace (`/now/sow/record/incident/<INC0010133>`) | No Ping in the bar or in "More actions"; bar unchanged (Save, Create incident task, Assign to me, Resolve). PASS |
| UIBM V8 incident in the T7/C workspace `/x/906694/uibm-v7/...` | No Ping (bar or More actions). PASS |
| After T8/A was installed: INC0010134 in this workspace | exactly **one** "UIBM V8 Ping" (the T8/A button did not join). PASS |
| Access by impersonation | not run (testers do not impersonate) |

## The answer's untested guesses
| Guess | Result |
|---|---|
| Client-script form button as a Fluent install (rows of the path A button + path C restriction) | Works: shows, runs, restricted. |
| Empty action fields left to dictionary defaults | Works. |
| `use_layout_items_only` false keeps stock actions (Save) with no link row | Confirmed: Save stays. |
| `g_form.addInfoMessage` shows a form message, not a toast | Confirmed: a blue info bar at the top of the form, with a close x. |

## Hand fixes
None.

## Prompt problems found
None new. Small: the pre-flight "Test data" row should come with a ready query/insert line (the user must make the incidents).

## sys_ids
App `24e5dcb919f4c522f8f9ee2feb0343e8` (36 rows, ids in `built.json`; action rows as in the answer). Test incidents listed above.
