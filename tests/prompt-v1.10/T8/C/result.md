# T8 path C (Fluent), result

**Status: PASS (with N)** (pre-flight, I, Q, R, B, N pass; S not run; access by role not run)

Tester run 2026-12-24, 23:08 to 23:34 Denver time. dev435256, UI Builder 30.1.12, now-sdk 4.14.3 (project), always with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Scope and name free; UI Builder 30.1.12; company code 906694; path, ACL and `action_name` `uibm_k8_ping`: empty; `itil` one row. Log: `tester/preflight.log`. |
| I | PASS | `new-scope-id`: `86ddda0b8ab6f28289d232f59283a9c5`; build with no ERROR, 36 files (answer: 36), "the install deletes nothing", `check_page.py --copied 8b7f7c8a...`: RESULT clean. Install 23:14: "Installation completed", rollback context `0e8df8ba831ddb50d6401665eeaad30d`. |
| Q | PASS | syslog "Duplicate entry": empty. `sys_metadata`: 36 rows. `verify_readback.py dist/built-records.json readback --alias pdi`: 0 errors, 0 warnings, 8 notes (V02 role by name; V06 `order` = 1000 filled on 7 page properties), RESULT clean. |
| R | PASS | `/x/906694/uibm-k8/home` opens. `/simplelist/incident`: a real click on INC0010835 "UIBM K8 test C" opened `/x/906694/uibm-k8/record/incident/d47ef0fe831ddb50d6401665eeaad30f` with "Save" and "UIBM K8 Ping" side by side at the top right. A real click on Ping: blue info message "Ping" at the top. `/list` > "Lists": "No lists available", as the answer says. Workspaces menu: there after a reload. |
| B | PASS | The printed address opened "Record Default (Record Default)" within 30 s, right tree, no repair prompt, 2 warnings, banner "The page is in UIBM K8 Fluent." Not saved. |
| S | not run | |
| N | PASS | INC0010837 "UIBM K other test" in this workspace: Save, no Ping, also not in the "..." menu. INC0010835 in `/x/906694/uibm-k7`: only Save. INC0010835 in Service Operations Workspace: Save, Create incident task, Assign to me, Resolve, and no Ping in the "..." menu. INC0010836 here, with the T8/A button also on the instance: exactly one Ping. Access with and without `itil`: not run (needs impersonation). |

## The first record load hung (test setup, not the answer)
The first click on a record stayed on "Loading..." for more than 40 s, and the next load of the list stayed white. The network data shows why: the instance answered HTTP 202 with an empty body (queued requests; several testers share one session at the same time), and the page got no data. After one more load all was right, and it stayed right on every later load. The T7/C answer tells the user to load again before judging; this answer only says that the first load can take more than 10 seconds.

Console: "Unsupported GlideList event: undefined" from `ui-core-analytics-bundle.jsdbx` when the platform list is used. Platform script, no effect seen.

## Hand fixes
None.

## Prompt problems found
1. Small, new: the check sends the user to `/simplelist/incident`. That page shows the word **"undefined"** as its title, because the address gives no `listTitle` (an optional parameter of the route). The answer does not warn about it. The prompt could give an address with a title, or say that "undefined" is normal there.
2. Small: `cd` and `T=` hold the generator's own folders.

## Records left
App "UIBM K8 Fluent" `86ddda0b8ab6f28289d232f59283a9c5` (36 rows): registry `a922f852ea5bd8094f97197da90e6f14` (the `$id` of `Workspace()`), record page `8b7f7c8a7be64b9891cd4e30a3718d8b`, action config `f6f241decf2594878e8c7638c970d3dd`, assignment `037c86c3df3316f9736f419f6fc4cd99`. Test incidents INC0010835 "UIBM K8 test C" and INC0010837 "UIBM K other test" (made by Table API, not changed later). `node_modules/` deleted.
