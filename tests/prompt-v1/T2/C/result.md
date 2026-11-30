# T2/C result: UIBM P2 Counter, path C (Fluent)

**Status: PASS** (I, Q, R, B pass; S not run; N not run). dev435256, UI Builder 30.1.12, SDK 4.14.3, 2026-11-29 about 10:30 to 10:55 Denver time. Applied exactly as `answer.md` says (alias `pdi`). No hand fix. **Left installed for T11.**

| Letter | Status | What I saw |
|---|---|---|
| I | PASS | Pre-flight: company code 906694, scope free. `new-scope-id` already set; `npm install` exit 0; build "Build completed successfully", no ERROR; no `author_elective_update` folder; install "Installation completed", rollback `6a5021ea83fc9710d6401665eeaad3b7`. No "Duplicate entry" in `syslog`. `sys_metadata` of the scope: 15 rows. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 1 note (role row `aaf7a27607564405a7ac2eba2ab6a56b` made by `Acl()`). |
| R | PASS | `/x/906694/uibm-p2/home`: "0", `+` twice -> "2", `−` three times -> "-1". Resource URLs name the path C page `4ae42f9e...` and registry `6ba1e59b...`. No console error. |
| B | PASS | Experience page: URL path `/x/906694/uibm-p2/`, scope "UIBM P2 Fluent", **Roles "itil"** (the answer expected "No roles found" might show). Editor: no repair prompt; banner "Different application scope. The page is in UIBM P2 Fluent." with "Edit in original scope"; tree Body > Heading 1, Button 1, Button 2; both client scripts listed. |
| S | NOT RUN | The page is read-only in the Global session; a Save needs "Edit in original scope" (switches the current application), which the test rules forbid. |
| N | NOT RUN | Needs a login as a user without `itil`; not done. |

## Hand fixes
None.

## Deviations and notes
- ACC-014 in the prompt (UI Builder shows "No roles found" for an x_ experience) did not hold here: Roles "itil" is shown.
- Tester files: `../npm-install.log`, `project/build.log`, `project/install.log`, `project/node_modules/`, `project/dist/`.

## sys_ids created
| Table | sys_id |
|---|---|
| `sys_app` / scope `x_906694_uibm_p2` | `5badd2cb82aa25ea2fcdc2d34decfbb4` |
| `sys_ux_app_config` | `36caf6c184be469c9f9ed63edde842d8` |
| `sys_ux_page_registry` | `6ba1e59bef3245b0b016261b9051b2a4` |
| `sys_ux_page_property` | `aebae851b1fb4bf28684eeae310824d8`, `28425a1974ba4a4782157712f59f1e23` |
| `sys_ux_screen_type` | `18e9ae0b833f4225b597d0ad46017b46` |
| `sys_ux_app_route` | `85867a0551644d0f989579bb9ebc7ba9` |
| `sys_ux_macroponent` | `4ae42f9efe3845ab98abf7f30f2504de` |
| `sys_ux_client_script` | `685023d253b14d0f9745f0c9882fc16d`, `b73b29bc18404603aec39ec4aabc8c6b` |
| `sys_ux_screen` | `8d7cd4f8361e410aac29c91382844d7a` |
| `sys_uib_screen_test_values` | `3970a2af89054726abb7cf8d3653fc3b` |
| `sys_security_acl` | `ad26d4436ad8419ab1b2874a771b6da1` (`x.906694.uibm-p2.*`) |
| `sys_security_acl_role` | `aaf7a27607564405a7ac2eba2ab6a56b` (made by `Acl()`) |
| `sys_rollback_context` | `6a5021ea83fc9710d6401665eeaad3b7` |
