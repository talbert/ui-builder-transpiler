# T1 path C, negative case "scope taken", second round, result

Tester run 2026-12-25, 00:57 to 01:16 Denver. dev435256, UI Builder 30.1.12 (as given in the request), admin. now-sdk 4.14.3 (project), always `-a pdi` (the answer's commands have it).

**Status: PASS.** The pre-flight found the scope taken, the answer's way gave a free scope, and that installed and works. Nothing was installed under `x_906694_uibm_k1`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight (step 2) | PASS | `sys_app` and `sys_scope` for `x_906694_uibm_k1`: one row, `5d058a457315af5721bb74d9c03e0652` "UIBM K1 Fluent". So the scope is taken: both changes. |
| Rename | PASS | Ran the answer's scope change and name change as written. `diff` against the delivered project: only `scope` and `name` in `now.config.json`, 2 `unique_name` values in `records.json`, and the same 2 in `page.now.ts`. New: `x_906694_uibm_k1_2` / "UIBM K1 Fluent 2". Both queries for the new values: empty. |
| Other reads (step 3) | PASS | Path `uibm-l1t`: no row; ACL `x.906694.uibm-l1t.*`: no row; `itil`: one row; company code 906694. |
| I | PASS | scopeId `bdd04fb655cae4542ba52947b1393472`. Build: no ERROR, no delete, 12 files (answer: 12), `check_page.py` clean. Install completed at 01:03; rollback context `1a669d7283911f50d6401665eeaad356`. syslog "Duplicate entry": none. `sys_metadata`: 12 rows. `sys_app` reads back with the new scope and name. |
| Q | PASS | 9 queries; 0 errors, 0 warnings, 1 note V02 (role row `ac342c043aa0477babc9fbb0fcd90c79`, bound to `itil`; the answer named this note). RESULT clean. |
| R | PASS | `/x/906694/uibm-l1t/home`, first load: "Hello from L1". No console error. |
| B | PASS | Editor URL of the answer, first load: no repair prompt; tree Body > Heading 1; Padding 16px; banner "Different application scope. The page is in UIBM K1 Fluent 2."; Save disabled. Not saved. |
| S | not run | |
| N | PASS for the negative case; access not run | The taken scope was found before any install. The impersonation checks are the plan's last step. Read as admin: ACL active, `read`, allow. |

## Sizes and placement
Heading at x 16, y 68: 16 px at the left and at the top, in a window of 1070 px and in a frame of 500 px.

## The answer's untested guesses
12 files and 12 rows: true. The way for a second rename (`_3`) was read, not run.

## Hand fixes
None. `T` = `prompt/tools`.

## Prompt problems found
None. The page is now named "UIBM L1 Hello Home" in T1/A, T1/C and here (in the first round the names differed).

## Records on the instance
App `bdd04fb655cae4542ba52947b1393472` "UIBM K1 Fluent 2" (`x_906694_uibm_k1_2`), 12 rows. Files changed by the answer's own way: `now.config.json`, `records.json`, `src/fluent/page.now.ts`. Added: `build.log`, `install.log`, `dist/`, `target/`, `.now/`, `package-lock.json`, `readback/`, `readback.sh`, `keys.ts`. `node_modules` removed.
