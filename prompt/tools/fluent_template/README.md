# Fluent project skeleton (path C)

A clean starting point for a UI Builder page written as Fluent source. Copied from the skeleton files of
`tests/uibt/fluent-app3` (SDK 4.14.3, built and installed on dev435256 in test UIBT-226), with no
`node_modules`, no `keys.ts`, no `dist` and no `target`.

## Warnings (read first)

1. **Never copy `src/fluent/generated/keys.ts` from another project.** It maps names to sys_ids; a copied file
   reuses foreign ids (ledger FLU-001!). Give every `Record()` a 32-hex `Now.ID['<sys_id>']` key instead.
   `to_fluent.py` does this.
2. **Never write `"scopeId": "global"`.** A Fluent project is always an application with its own 32-hex
   `scopeId`, also for an app in global scope (`"scope": "global"` with a 32-hex `scopeId`; ch13 13.2.2).
   Run `npm run new-scope-id` once to make a new random id. Do not reuse the id of another application.
3. **The alias decides the instance.** `now-sdk install`, `query` and `transform` go to the instance of an auth alias.
   `npx now-sdk auth --list` shows the aliases on this computer. If you have one for the target, add `-a` and that
   alias name to each of these commands. If you leave `-a` out, as the steps below do, the SDK uses your default
   alias: check with `now-sdk auth --list` that the default is the target.
   Never type a placeholder such as `<alias>` or `YOUR_ALIAS` into a command or a saved command file.
   The build runs offline and needs no alias (the v1.2 reruns built clean with none). (Prompt v1.6: CHK-017, A8.)
   `package.json` has **no `deploy` script** (removed in prompt v1.8): an `npm run deploy` would run the install with
   no `-a` and so go to the default alias with no word about it. Install only with the command of step 5, where
   you can see the alias part.
4. **Check `syslog` after every install.** An install can drop a row (for example a second data broker with an
   `api_name` that exists) and still print "Installation completed" (ledger ID-004!, CHK-002!). Read the rows
   back and compare (`prompt/tools/verify_readback.py`).
5. A second install overwrites every field the source sets, also a field someone changed in UI Builder; run
   `now-sdk transform` first when the page was changed on the instance (FLU-011!). Removing a `Record()` from the
   source deletes the row on the next install (FLU-006!); read `dist/app/author_elective_update/` before each install.
6. An install makes an application install, not an update set (FLU-035).

## Steps

```sh
cp -R prompt/tools/fluent_template ~/work/my-uib-app && cd ~/work/my-uib-app
# These commands have no -a, so now-sdk uses your default alias (npx now-sdk auth --list shows it).
# To use another alias, add -a and its name to each now-sdk install, query and transform command.
# 1. set "scope" (x_<vendor>_<app>, at most 18 characters, or "global" for an app in global scope) and "name"
#    in now.config.json. Do not run new-scope-id yet: "scopeId" stays "RUN_npm_run_new-scope-id".
#    (A generator that builds the project for its own checks runs new-scope-id, then puts
#    "RUN_npm_run_new-scope-id" back and, before it hands the project over, removes what its build and
#    npm install wrote: dist/, target/, .now/ (they hold the temporary id), src/fluent/generated/keys.ts
#    (this template ships none; FLU-001!), node_modules/, package-lock.json (this template ships none) and
#    its logs. Your build makes keys.ts again and gives the same row count as the generator's build.)
npm install                           # @servicenow/sdk 4.14.3: npx needs it for the queries below
# 2. Pre-flight (FLU-043, read-only): both queries must return nothing.
npx now-sdk query sys_app -q "scope=<x_scope>^ORname=<app name>" -f sys_id,name,scope,version
npx now-sdk query sys_scope -q "scope=<x_scope>" -f sys_id,name,scope,version
#    Both empty: go on. A row found: read its scope and name fields.
#    One rule for a new value, in both cases below: try n = 2, then 3, 4 ...: the scope x_<vendor>_<app>_<n>
#    and the name "<app name> <n>", until both queries are empty. Never a bare digit after a digit
#    (x_<vendor>_abcd_m1 + 2 is x_<vendor>_abcd_m1_2, never x_<vendor>_abcd_m12, which reads as another app).
#    The new name is never the title of the experience; then take the next number.
#    At most 18 characters: when _<n> makes the scope longer, shorten the FIRST word of the app part (the
#    characters before its first _; keep its first character). Never cut the end of the app part, x_<vendor>_
#    or the number: a cut at the end can give the _<n> form of another app. Example with a 6-digit code:
#    x_<vendor>_abcd_j1n + _2 = 19 characters, so x_<vendor>_abc_j1n_2 (18), never x_<vendor>_abcd_j1_2.
#    Then run both queries with the result, and add the string without its _<n> to the sys_scope query
#    (^ORscope=x_<vendor>_abc_j1n): a row there means the result reads as a copy of that app; cut again.
#    (a) scope = <x_scope>: the scope is taken. This project is new, so the row is another app (a new
#        project's scopeId is not on the instance). Never reuse the scope. Use x_<vendor>_<app>_2 and
#        "<app name> 2". Change every value that holds the old scope string (search records.json for it),
#        then run to_fluent.py again.
#    (b) only name = <app name> (another scope): keep the scope. Use the name "<app name> 2" (the same
#        name as in (a)). Run both queries again.
npm run new-scope-id                  # after the pre-flight: writes a new random 32-hex scopeId (once)
# 3. write the source
python3 -I <repo>/prompt/tools/to_fluent.py records.json -o src/fluent/page.now.ts
# 4. build and read the log
npx now-sdk build 2>&1 | tee build.log   # offline; no alias needed
grep -n ERROR build.log               # the exit code is not enough (FLU-003!)
ls dist/app/author_elective_update/ 2>/dev/null || echo "none"   # rows the install will DELETE; missing on a first build
# 5. install
npx now-sdk install 2>&1 | tee install.log
# 6. after the install: syslog and read-back
npx now-sdk query syslog -q "messageLIKEDuplicate entry^sys_created_onRELATIVEGT@minute@ago@15" -f "sys_created_on,source,message"
python3 -I <repo>/prompt/tools/verify_readback.py records.json readback/   # add --alias and your alias, or leave it out for the default alias; prints the query commands first (absolute paths)
```

The route ACL of an `x_` scope is named `x.<company code>.<path>.*` (ACC-001!). UI Builder then shows
"Roles: No roles found", but the ACL works at run time (ACC-014!).
