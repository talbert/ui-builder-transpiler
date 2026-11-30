# T6 path C (Fluent), prompt v1.2: result

**Status: PASS** (I, Q, R, B pass; S not run; N not part of T6). No hand fix.

Tester run 2026-11-29, about 19:18 to 19:36 Denver. dev435256, UI Builder 30.1.12, now-sdk 4.14.3 with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`; `npx now-sdk build -a pdi`: "Build completed successfully", no ERROR line, 16 files in `dist/app/update/`, no `author_elective_update` folder; `xml_to_records.py` + `check_page.py` on the build: clean. `npx now-sdk install -a pdi` (19:21): "Installation completed". `syslog` "Duplicate entry" in the last 15 minutes: 0 rows. `sys_metadata` in scope `8817bef54847596e72b2b02f66038495`: 16 rows (as the answer said). |
| Q | PASS | `verify_readback.py ../records.json ../readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02: the role row is under `2198f7452f0f477a8dcaa0015cd6a03c`, made by `Acl()`, bound to `itil` `282bf1fa...`; the answer predicted this). RESULT clean. |
| R | PASS | `/x/906694/uibm-v6/home`: both tabs switch both ways. Overview shows "Overview text" (H2 1512 x 30). Details shows "Active incidents: 166"; live count at 19:25 = 166. Equal. Data loads only after the Details click. No console error. |
| B | PASS (note) | Home by the answer's URL: banner "Different application scope. The page is in UIBM V6 Fluent." with "Edit in original scope"; no repair prompt; tree Body > Tabs 1 > Container 1 > Heading 1; Container 2 > Viewport 1; no extra group node; Save disabled. Sub-page by the answer's URL: lands on the experience overview (not the editor). With the `/params/...` suffix the sub-page editor opens: same banner, Heading 1, Look Up Records 1, no repair prompt. Nothing saved. |
| S | not run | Path C; the answer says skip. Editor banner recorded above. |
| N | n/a | No negative case in T6; access is the final step's job. |

## Pre-flight (all as expected)
UI Builder 30.1.12; no registry with path `uibm-v6`; `itil` exists (`282bf1fac6112285017366cb5f867469`); company code 906694; the answer's sys_ids and the app `x_906694_uibm_v6` did not exist before.

## R details: true count and load timing
- **Count**: `results.length` of the look-up with `limit` 1000. 166 = live 166 (above 10 and above the 100 default page size). True up to 1000 rows only.
- **Timing** (hook on `window.fetch` set after the page load, before the click): before the click, no `/api/now/v1/batch` call and no Details heading in the DOM; the page load had 7 small `graphql` calls (47 to 992 bytes). The click on Details came at about 13,350 ms page time; one `/api/now/v1/batch` call started at 13,373 ms (26,526 bytes) and the count showed. A second click on Details made no new call.

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Count capped at `limit` 1000 | Correct; equal to live count at 166. |
| Load fires when the Details tab first opens (MACROPONENT_READY + tab mount) | Correct. |
| Role row made by `Acl()` under its own sys_id, bound to `itil` by name | Correct (`2198f745...`). |
| 16 rows after install | Correct. |
| Sub-page editor URL `.../804930a7.../fa2c1cc7.../64423d27...` | **Wrong**: lands on the experience overview. Needs `/params/is-headless-viewport/true/parent-screen-id/fae11a090ae9450fa0fdec95061d853f/parent-element-id/viewport_1`. |
| Access by a non-admin user (FLU-012!, check 8) | Not run here (no impersonation; final step does it). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Prompt section |
|---|---|---|
| T6v2-1 | Sub-page editor URL needs the `/params/is-headless-viewport/true/parent-screen-id/<parent screen>/parent-element-id/<viewport id>` suffix. | EXP-015!, 14.3 / 14.4, P63 / OVL-001! |
| T6v2-2 | The look-up data call is `/api/now/v1/batch`, not `graphql`. | P28/P30, CMP-018 |

## Session state
Current application and update set not changed. My Chrome tab was closed.

## Records left on the instance
App "UIBM V6 Fluent" `8817bef54847596e72b2b02f66038495` (16 rows), rollback context `897817aa83301b10d6401665eeaad3d5`. No incident written. Added in this folder: `readback/`, `project/node_modules`, `project/build.log`, `project/install.log`, `project/built.json` (rewritten by the check).
