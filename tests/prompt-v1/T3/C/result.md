# T3/C result: UIBM P3 Incidents, path C (Fluent)

**Status: FAIL** (I, Q pass; R FAIL; B FAIL; S not run; N not run). dev435256, UI Builder 30.1.12, SDK 4.14.3, 2026-11-29 about 10:30 to 10:55 Denver time. Applied exactly as `answer.md` says (alias `pdi`).

| Letter | Status | What I saw |
|---|---|---|
| I | PASS | Pre-flight: company code 906694, scope free. `npm install` exit 0; build "Build completed successfully", no ERROR; no `author_elective_update` folder; install "Installation completed", rollback `e86025ea83fc9710d6401665eeaad3c9`. No "Duplicate entry" in `syslog`. `sys_metadata` of the scope: 18 rows. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 1 note (role row `c21a81294cf44dada85e16d7075808df` made by `Acl()`). |
| R | **FAIL** | `/x/906694/uibm-p3/home`: "No content available." (same cause as T3/A). `/x/906694/uibm-p3/detail/618c72de83f85710d6401665eeaad370`: "Number: INC0010102", "Short description: UIBM Z2 G-P02 updated by Update Record and form G-P07", "State: In Progress" (correct). |
| B | **FAIL** | No repair prompt; banner "Different application scope. The page is in UIBM P3 Fluent."; tree Body > Repeater 1 > Card Base Container 1 > Heading 1, Stylized text 1; 1 warning; stage "No content available" (repeater has no data array, as on path A). |
| S | NOT RUN | Read-only outside the app scope; a Save needs "Edit in original scope" (forbidden switch of the current application). |
| N | NOT RUN | Needs a login as a user without `itil`; not done. |

## Hand fix needed (FAIL for R and B)
Same as T3/A: `repeatWith` must be a top-level key of the REPEATER node, not inside `propertyValues` (the source writes it inside `propertyValues` in the `composition` template string of `sys_ux_macroponent` `09de44140ab34a9e86fd1bbfd61f344d`). Not applied on path C: the source must not be edited by the tester, and a Table API write into the app scope would also be overwritten by the next install. The fix was proven on path A (see `../A/result.md`): with it, the 10 cards show and a click opens the right detail page. The guessed parts are the same JSON as path A; on path C only the detail page could be checked (works).

## Deviations and notes
- Same `path` `uibm-p3` as T3/A; each URL serves its own page.
- Tester files: `../npm-install.log`, `project/build.log`, `project/install.log`, `project/node_modules/`, `project/dist/`.

## sys_ids created
| Table | sys_id |
|---|---|
| `sys_app` / scope `x_906694_uibm_p3` | `f3fc47b716b6f434344acb12a6fafe3d` |
| `sys_ux_app_config` | `79da2bfc0a604f348fb2b9b0fa0a5c6f` |
| `sys_ux_page_registry` | `ea3b601249c64bdc9539a9175018e272` |
| `sys_ux_page_property` | `52d29f442c7c4bd889047b6fc5e5834f`, `9a78c8b2c5fe4287b24f4f93d05aca2f` |
| `sys_ux_screen_type` | `c3dba2b5679a46f9ad2c92c816be3940`, `58c848f358264e9c83b687f1c803f6f5` |
| `sys_ux_app_route` | `f2f80b0b97ba44a59da9d98c6ebbdc22` (home), `83ce5ca6440e41ff807bd400ec7c7fa0` (detail) |
| `sys_ux_macroponent` | `09de44140ab34a9e86fd1bbfd61f344d` (Home), `c735ec3ad4d34b4e9e2b47b004d9f548` (Detail) |
| `sys_ux_screen` | `5f537f025cec4d908c6f81178a6bf96d`, `28174f47f64e40ed8c7880f87a25a91e` |
| `sys_uib_screen_test_values` | `c9706e95f816497eb8acbc7f4bb5a589`, `161c86f0589c42c98ea0bef6addaf2c6` |
| `sys_security_acl` | `08e4a6f3e1464935b40e11c1541ee38a` (`x.906694.uibm-p3.*`) |
| `sys_security_acl_role` | `c21a81294cf44dada85e16d7075808df` (made by `Acl()`) |
| `sys_rollback_context` | `e86025ea83fc9710d6401665eeaad3c9` |
