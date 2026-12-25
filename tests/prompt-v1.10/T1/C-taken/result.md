# T1 path C, negative case "scope taken", result

Tester run 2026-12-24, 23:16 to 23:28 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3 (project), always `-a pdi` (the answer's commands have it).

**Status: PASS.** The pre-flight found the scope taken, the answer's Case A gave a free scope, and that installed and works. Nothing was installed under `x_906694_uibm_h1`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight (step 2) | PASS | `sys_app` and `sys_scope` for `x_906694_uibm_h1`: one row, `947cf799457a8111adf73873e4c93717` "UIBM H1 Fluent". So Case A: the scope is taken. |
| Rename (Case A) | PASS | Ran the answer's two `sed` lines, `rm`, and `to_fluent.py` (RESULT clean). `diff` against the delivered project: only `scope` and `name` in `now.config.json`, the 2 `unique_name` values in `records.json`, and the same 2 in `page.now.ts`. New: `x_906694_uibm_h1_2` / "UIBM H1 Fluent 2". Both queries for the new values: empty. |
| Other reads (step 3) | PASS | Path `uibm-k1t`: no row; ACL `x.906694.uibm-k1t.*`: no row; `itil`: one row. |
| I | PASS | scopeId `f33f7cdab98f1b9291b15848100042d6`. Build: no ERROR, no delete, 12 files (answer: 12), `check_page.py` clean. Install completed at 23:19; rollback context `c2ae3032835ddb50d6401665eeaad37f`. syslog "Duplicate entry": none. `sys_metadata`: 12 rows. `sys_app` reads back with the new scope and name. |
| Q | PASS | 9 queries; 0 errors, 0 warnings, 1 note V02 (role row `7938b84be43242e695e0b1fc5a902dad`, bound to `itil`; the answer named this note). RESULT clean. ACL `65f8b1c755274e49ac7cef64e5c6ef49` active, `read`, one role `itil`. |
| R | PASS (second load) | `/x/906694/uibm-k1t/home`: the first load, about 23:25, was still white after 10 s. The answer names this ("wait and load again"). Second load: "Hello from K1" shows, with one uncaught exception in the platform's `ui-core-bundle` (stack: `connect`, `handshake`). Third load: heading shows, no console error. |
| B | PASS (second load) | Editor URL of the answer: also white after 16 s the first time. Second load: no repair prompt; tree Body > Heading 1; banner "Different application scope. The page is in UIBM H1 Fluent 2."; Save disabled. Not saved. |
| S | not run | |
| N | PASS for the negative case; access not run | The taken scope was found before any install. The impersonation checks are the plan's final step. |

The white first loads came while other testers used the same instance, and both pages (one of them the platform's own editor) loaded fully the next time. I did not find the cause; the page's own records are not it, because nothing changed between the loads.

## The answer's untested guesses
"A scope of this form with `_2` was installed in a test, but these exact names were not": they work. 12 files: true.

## v1.9 problems checked here
- The endless "cut again" loop is gone: Case A asks only for the new scope and the new name.
- The second rename is safe now: the answer says to replace the whole `x_906694_uibm_h1_2`, "or you get `_3_2`". Read only, not run.

## Hand fixes
None. I ran the commands in this run folder; `TOOLS` = `prompt/tools` (the answer says to change `TOOLS` when needed).

## Prompt problems found
Cosmetic: the page is named "Home" here, but "UIBM K1 Hello Home" in T1/A and T1/C, for the same request text. The models did not name the page the same way.

## Records on the instance
App `f33f7cdab98f1b9291b15848100042d6` "UIBM H1 Fluent 2" (`x_906694_uibm_h1_2`), 12 rows. Files changed by the answer's branch: `now.config.json`, `records.json`, `src/fluent/page.now.ts`. Added: `build.log`, `install.log`, `dist/`, `target/`, `.now/`, `package-lock.json`, `readback/`, `keys.ts`. `node_modules` removed.
