# T12 / C: "UIBM P12 Fluent" (Fluent SDK, new scope `x_906694_uibm_p12`)

**Status: PASS** for I (build + install), Q, R, B. No hand fix. S not run. N not run (owner step).
Tester run 2026-11-29, about 10:38 to 10:50 Denver, dev435256, SDK 4.14.3 (project's own `npx now-sdk`; the global `now-sdk` is 4.14.2 and was used only for reads).

## Pre-flight
Company code 906694; path `uibm-p12c` free; scope `x_906694_uibm_p12` free; `itil` exists; UI Builder 30.1.12 (via `sys_scope`).
Note: the request gave no title or path for the Fluent experience; the model asked and defaulted to "UIBM P12 Fluent" / `uibm-p12c`. That default was used.

## I
- `npm install` (warnings about install scripts not yet allowed for `@swc/core` and `@parcel/watcher`; harmless).
- `npx now-sdk build -a pdi`: "Build completed successfully"; `grep ERROR build.log` empty; `dist/app/author_elective_update/` missing (no deletes).
- `npx now-sdk install -a pdi`: "Installation completed". App `c7feddf25d4bba7dda50770f09939506`, rollback context `fe4169628330d710d6401665eeaad3ea`.
- `syslog` "Duplicate entry" in the last 15 minutes: none.

## Q
- `sys_metadata` in the scope: 14 rows = the 11 source rows + the ACL role row + **2 `sys_module` rows** (`.../bom.json`, `.../package.json`). The answer's check says "12 plus the application row"; the two `sys_module` rows are not mentioned (harmless, check text only).
- `verify_readback.py`: clean, 1 note V02 (ACL role row is `53b0a844c3894938bd7fa4c6ef2d934c`, made by `Acl()`, names `itil`). ACL `d0486ea57198a56e74d06ee37a369349` `x.906694.uibm-p12c.*`.
- `unique_name` of the page properties: `x_906694_uibm_p12.d18e4026450e7b8ec5a9a95628900f6c.root.global.chrome_header` / `chrome_footer` (as written).

## R (admin)
URL: `/x/906694/uibm-p12c/home`. Heading "Scope test P12", button "Say hello", click shows the info banner "Hello". No console error.

## B (no Save)
Editor `/now/builder/ui/edit/experience/d18e4026450e7b8ec5a9a95628900f6c/aa7269167fc4366f944e209f1c1b9dff/a5f779fad8a994a38c128865be28f73d`: banner "Different application scope. The page is in UIBM P12 Fluent." (read-only, "Edit in original scope" as the answer said, FLU-032), no repair prompt, Heading 1 + Button 1, client script "UIBM P12 Fluent Show Hello", Button clicked -> Execute - Client script "UIBM P12 Fluent Show Hello".

## N (owner step)
As a user with `itil`: `/x/906694/uibm-p12c/home` opens. As a user with only `canvas_user`: "Access Denied".

## sys_ids created
The 11 `$id` values in `answer.md` (unchanged) + ACL role row `53b0a844c3894938bd7fa4c6ef2d934c`, app `c7feddf25d4bba7dda50770f09939506`, two `sys_module` rows, rollback context `fe4169628330d710d6401665eeaad3ea`. Build artefacts left in `project/` (`node_modules/`, `dist/`, `build.log`, `install.log`).
