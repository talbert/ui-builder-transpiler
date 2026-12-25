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
3. **The alias decides the instance.** `now-sdk install`, `query`, `transform` and `dependencies` go to the instance of
   an auth alias. With no `-a` they go to your default alias, which can be another instance. So the steps below
   set the alias once, in the shell variable `ALIAS`, and each command stops when it is empty (prompt v1.10).
   `npx now-sdk auth --list` shows the aliases on this computer; `*` marks the default. To use the default alias,
   write its name too. The build runs offline and needs no alias. (CHK-017, A8.)
   `package.json` has no script that reaches an instance (`deploy` removed in prompt v1.8, `transform` and `types` in
   v1.10): run these commands yourself, with `-a "$ALIAS"`.
4. **Check `syslog` after every install.** An install can drop a row (for example a second data broker with an
   `api_name` that exists) and still print "Installation completed" (ledger ID-004!, CHK-002!). Read the rows
   back and compare (`prompt/tools/verify_readback.py`).
5. A second install overwrites every field the source sets, also a field someone changed in UI Builder; run
   `npx now-sdk transform -a "$ALIAS"` first, in a copy of the project, when the page was changed on the instance
   (FLU-011!). Removing a `Record()` from the source deletes the row on the next install (FLU-006!); search `dist/app`
   for `action="DELETE"` before each install (step 4).
6. An install makes an application install, not an update set (FLU-035).
7. `records.json` stands in this folder, next to `now.config.json`: every command below runs here. Keep one copy only.
8. A row that `Record()` cannot write goes into `metadata/update/` as an XML file (FLU-036). Another folder needs the
   line `metadataDir` in `now.config.json`; without it the build leaves the files out and says nothing.

## Steps

```sh
cp -R prompt/tools/fluent_template ~/work/my-uib-app && cd ~/work/my-uib-app
# 1. set "scope" (x_<vendor>_<app>, at most 18 characters, or "global" for an app in global scope) and "name"
#    in now.config.json. Do not run new-scope-id yet: "scopeId" stays "RUN_npm_run_new-scope-id".
#    (A generator that builds the project for its own checks runs new-scope-id, then puts
#    "RUN_npm_run_new-scope-id" back and, before it hands the project over, removes what its build and
#    npm install wrote: dist/, target/, .now/ (they hold the temporary id), src/fluent/generated/keys.ts
#    (this template ships none; FLU-001!), node_modules/, package-lock.json (this template ships none) and
#    its logs. Your build makes keys.ts again and gives the same row count as the generator's build.)
npm install                           # @servicenow/sdk 4.14.3: npx needs it for the queries below
npx now-sdk auth --list               # find the alias whose host is the TARGET instance
ALIAS=                                # write its name after the = sign, with no space; set it again in a new shell
# 2. Pre-flight (FLU-043, read-only): both queries must return nothing.
npx now-sdk query sys_app -a "${ALIAS:?set ALIAS first}" -q "scope=<x_scope>^ORname=<app name>" -f sys_id,name,scope,version
npx now-sdk query sys_scope -a "${ALIAS:?set ALIAS first}" -q "scope=<x_scope>" -f sys_id,name,scope,version
#    Both empty: go on. A row found: read its scope and name fields.
#    One rule for a new value, in both cases below: try n = 2, then 3, 4 ...: the scope x_<vendor>_<app>_<n>
#    and the name "<app name> <n>", until both queries are empty. Never a bare digit after a digit
#    (x_<vendor>_abcd_m1 + 2 is x_<vendor>_abcd_m1_2, never x_<vendor>_abcd_m12, which reads as another app).
#    The new name is never the title of the experience; then take the next number.
#    At most 18 characters: when _<n> makes the scope longer, shorten the FIRST word of the app part (the
#    characters before its first _; keep its first character). Never cut the end of the app part, x_<vendor>_
#    or the number: a cut at the end can give the _<n> form of another app. Example with a 6-digit code:
#    x_<vendor>_abcd_j1n + _2 = 19 characters, so x_<vendor>_abc_j1n_2 (18), never x_<vendor>_abcd_j1_2.
#    Then run both queries with the result. ONLY when you shortened the scope, add the string without its _<n>
#    to the sys_scope query (^ORscope=x_<vendor>_abc_j1n): a row there means the result reads as a copy of that
#    app; cut again. With no shortening never add it: that string is the taken scope, so it is always found.
#    (a) scope = <x_scope>: the scope is taken. This project is new, so the row is another app (a new
#        project's scopeId is not on the instance). Never reuse the scope. Use x_<vendor>_<app>_2 and
#        "<app name> 2". Change "name" in now.config.json, and the scope string that the files hold now in
#        now.config.json, records.json and every .now.ts and XML file; a source that is written already needs no
#        new run of to_fluent.py. For a second rename search for the whole ..._2 string,
#        never for the first one, or you get ..._3_2.
#    (b) only name = <app name> (another scope): keep the scope. Use the name "<app name> 2" (the same
#        name as in (a)). Run both queries again.
npm run new-scope-id                  # after the pre-flight: writes a new random 32-hex scopeId (once)
# only when metadata/update/ holds XML files (FLU-036): write the new scopeId into them
node -e "const fs=require('fs'),d='metadata/update/',i=JSON.parse(fs.readFileSync('now.config.json','utf8')).scopeId;for(const f of fs.readdirSync(d))fs.writeFileSync(d+f,fs.readFileSync(d+f,'utf8').replace(/(<sys_scope[^>]*>)[^<]*/g,(m,a)=>a+i))"
# 3. write the source
python3 -I <repo>/prompt/tools/to_fluent.py records.json -o src/fluent/page.now.ts
#    after each run: delete the Record() calls of the rows that have an XML file in metadata/update/ (FLU-036)
# 4. build and read the log
npx now-sdk build 2>&1 | tee build.log   # offline; no alias needed
grep -n ERROR build.log               # the exit code is not enough (FLU-003!)
grep -rl 'action="DELETE"' dist/app || echo "none"   # each file named is a row that the install will DELETE
# 5. install
npx now-sdk install -a "${ALIAS:?set ALIAS first}" 2>&1 | tee install.log
# 6. after the install: syslog and read-back
APP=$(node -p "require('./now.config.json').scopeId")   # the app sys_id: the log query then finds rows of this app only
npx now-sdk query syslog -a "${ALIAS:?set ALIAS first}" -q "messageLIKEDuplicate entry^messageLIKE$APP^sys_created_onRELATIVEGT@minute@ago@15" -f "sys_created_on,source,message"
#    with Workspace() or a .now.ts file written by hand (a table): dist/built-records.json in place of records.json (first
#    python3 -I <repo>/prompt/tools/xml_to_records.py dist/app/update -o dist/built-records.json)
python3 -I <repo>/prompt/tools/verify_readback.py records.json readback/ --alias "$ALIAS"   # prints the query commands first (absolute paths of this folder)
```

The route ACL of an `x_` scope is named `x.<company code>.<path>.*` (ACC-001!). UI Builder then shows
"Roles: No roles found", but the ACL works at run time (ACC-014!).
