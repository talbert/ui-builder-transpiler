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
3. **Always pass `-a <alias>`** to `now-sdk install`, `query` and `transform`, so the command goes to the
   instance you mean. `now-sdk build` runs offline and needs no alias (the v1.2 reruns built clean with none). Make the
   alias once with `now-sdk auth` (see `now-sdk auth --help` for the flags of your SDK version; skip it when the alias exists).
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
# 1. set "scope" (x_<vendor>_<app>, or "global" for an app in global scope) and "name" in now.config.json
#    first check they are free on the target (FLU-043, read-only); both must be empty, else choose another scope and name:
#    npx now-sdk query sys_app -a <alias> -q "scope=<x_scope>^ORname=<app name>" -f sys_id,name,scope,version
#    npx now-sdk query sys_scope -a <alias> -q "scope=<x_scope>" -f sys_id,name,scope
npm run new-scope-id                  # writes a new random 32-hex scopeId (once)
npm install                           # @servicenow/sdk 4.14.3
# 2. write the source
python3 -I <repo>/prompt/tools/to_fluent.py records.json -o src/fluent/page.now.ts
# 3. build and read the log
npx now-sdk build 2>&1 | tee build.log   # offline; no alias needed
grep -n ERROR build.log               # the exit code is not enough (FLU-003!)
ls dist/app/author_elective_update/ 2>/dev/null || echo "none"   # rows the install will DELETE; missing on a first build
# 4. install
npx now-sdk install -a <alias> 2>&1 | tee install.log
# 5. after the install: syslog and read-back
npx now-sdk query syslog -a <alias> -q "messageLIKEDuplicate entry^sys_created_onRELATIVEGT@minute@ago@15" -f "sys_created_on,source,message"
python3 -I <repo>/prompt/tools/verify_readback.py records.json readback/ --alias <alias>   # prints the query commands first (absolute paths)
```

The route ACL of an `x_` scope is named `x.<company code>.<path>.*` (ACC-001!). UI Builder then shows
"Roles: No roles found", but the ACL works at run time (ACC-014!).
