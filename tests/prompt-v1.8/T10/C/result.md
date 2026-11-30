# T10 path C (Fluent), result

**Status: PASS (admin checks).** N runs later in the shared impersonation step.

Tester run 2026-11-30, about 14:29 to 14:40 Denver. dev435256, UI Builder 30.1.12, admin. `npm install`, pre-flight, `npm run new-scope-id`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi` (14:35), in `project/`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Build "completed successfully"; `grep ERROR build.log` empty; no `author_elective_update` folder; `check_page.py` on the built records: 0/0/0, clean; 17 files in `dist/app/update`. Install "Installation completed", app `7a3a1df75bf115348604bc36f7d1dc79`, rollback context `70906f7e83b89b10d6401665eeaad30f`. syslog "Duplicate entry" (15 min): empty. `sys_metadata` in the scope: 17 rows. |
| Q | PASS | `verify_readback.py ... --alias pdi`: 0 errors, 0 warnings, 1 note (V02 on the ACL role row, expected by the answer), RESULT clean. Rows below. |
| R | PASS (admin) | `/x/906694/uibm-j10/home`: tab title "UIBM J10 Restricted Home", H1 "Agent view" (1512x30 at y 52). No console error. This is the heading the answer says admin gets. |
| B | PASS | Both editor URLs open read-only, no repair prompt, tree Body > Heading 1, Save greyed. Agent variant canvas "Agent view". Default variant: first open showed the tree with Heading 1 and the banner; a second open stayed on "Loading..." for more than 70 s (shared instance under load), so its canvas text was not seen. Save not pressed. |
| S | not run | Path C: no Save. Banner: **"Different application scope. The page is in UIBM J10 Fluent."** with the button "Edit in original scope". |
| N | later | Shared impersonation step. |

## Pre-flight (answer steps 3 and 4)
- Step 0: `sys_app` scope `x_906694_uibm_j10` or name "UIBM J10 Fluent": empty. `sys_scope`: empty. Scope and name free.
- Path `uibm-j10`: one row, `5a8ebd78291d4a56b48af1090bb934c7`, scope global (the path A run). The answer says a Global row is no clash. Right: install and page worked.
- ACL `x.906694.uibm-j10.*`: empty. Role `x_906694_uibm_j10.viewer`: empty. `itil`: one row. Audience "UIBM J10 Agents": one row in global (path A); the answer says another scope is no clash. Right. UI Builder 30.1.12.

## Q details
- `sys_user_role` `4b6aa7ab4e0e4198a55d9470e5c5fea4` `x_906694_uibm_j10.viewer`, suffix `viewer`, scope = the app. Not dropped (FLU-042 check).
- `sys_security_acl` `9fb3aeee6aa541ebafe81af2302b03cc`: `x.906694.uibm-j10.*`, `ux_route`, read, active, admin_overrides true, allow, scope = the app.
- `sys_security_acl_role` `6720a03467bd42b286eb2c574e30881a` (not the `records.json` id `e9782a4a...`, as the answer says, V02): role `4b6aa7ab4e0e4198a55d9470e5c5fea4`.
- `sys_ux_screen`: `bf4279edbf544c1eb81db66f50293d42` Agent order 100; `4a41f05dc9da44cda7539b2e92b6f7dc` default order 200; both active.
- `sys_ux_applicability` `904d7e9618d94cf3a7bb26d118937a4d`: `role_names` `itil`, **`api_name` `x_906694_uibm_j10.UIBM J10 Agents` stored as written**, active, scope = the app.
- `sys_ux_applicability_m2m_screen` `9b5523151e954e5ba7be667c8e60be10`: screen = Agent variant, order 0, active.
- The answer checks the route ACL rows (CHECKS 5) and says to read the rows, not the UI Builder Roles field (ACC-014!). Good.

## For the N step
| What | Value |
|---|---|
| Role | `x_906694_uibm_j10.viewer` (`4b6aa7ab4e0e4198a55d9470e5c5fea4`) |
| Page URL | `https://dev435256.service-now.com/x/906694/uibm-j10/home` |
| `x_906694_uibm_j10.viewer` only | "Viewer view" |
| `x_906694_uibm_j10.viewer` + `itil` | "Agent view" |
| `itil` only | Access Denied (tab title "Access Denied", "Security constraints prevent access to requested page") |
| path A role only | Access Denied |
| admin | "Agent view" (seen) |

## The answer's untested guesses and how they came out
- Role name in the scope-prefixed form `x_906694_uibm_j10.viewer` with `suffix` `viewer`: stored as written, bound to the ACL by name. Works.
- `sys_ux_applicability_m2m_screen` with four fields: installed, variant chosen. Works.
- Admin sees "Agent view": confirmed.

## Hand fixes
None.

## Commands and saved files
- I added `-a pdi` to `npx now-sdk build` (the answer leaves `-a` out for the offline build); this is the test rule, not a hand fix.
- Saved command file: the tester wrote the commands printed by `verify_readback.py` to `readback_cmds.sh`; 12 of 12 hold `-a pdi`. The project has no other saved command file. No placeholder, no invented alias (`project/README.md` names `<alias>` only in a warning not to use it).

## Prompt problems found
None new. The answer's role name in the `x_` form is a guess the prompt does not print (Section 3.8 prints only the path A form); it worked again, so the prompt could print it as tested.

## sys_ids created
App `7a3a1df75bf115348604bc36f7d1dc79` "UIBM J10 Fluent" (17 rows: 14 `Record()` rows, ACL, ACL role row `6720a03467bd42b286eb2c574e30881a`, 2 `sys_module`). Added: `preflight.log`, `readback/`, `readback_cmds.txt`, `readback_cmds.sh`, `project/build.log`, `project/install.log`, `project/dist`, `project/target`; `now.config.json` now has scopeId `7a3a1df75bf115348604bc36f7d1dc79`.

## Generator notes, read after the results
- Note 1 (role name in an `x_` app not printed in the prompt): the guess `name` `x_906694_uibm_j10.viewer`, `suffix` `viewer` worked (stored, bound, page opens). The prompt can now print this form as tested.
- Note 2 (ACL role reference for a role made in the same set): empty `value` plus name worked; `Acl()` bound the project's own role sys_id.
- Note 7 (path check gives a `sys_scope` sys_id, not a string): for a Global row the query returns the string `global`, so the user can tell at once; for an `x_` row it is a 32-hex id and needs one more read. Here the only row was Global.
- The generator could not run `verify_readback.py` (permission classifier); the tester ran it, clean.
