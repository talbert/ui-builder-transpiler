# T8 path A (update set XML), result

**Status: PASS (with N)** (pre-flight, I, Q, R, B, N pass; S not run; access by role not run)

Tester run 2026-12-24, 23:11 to 23:34 Denver time. dev435256, UI Builder 30.1.12.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | UI Builder 30.1.12; path, ACL `now.uibm-k8.*`, `action_name`, app config and list menu names: empty (read before the T8/C install); `itil` = `282bf1fac6112285017366cb5f867469`. Log: `tester/preflight.log`. |
| I | PASS | Step 2, **option A** (see below). Step 3: "wrote records.spliced.json: 34 rows", 0 client scripts. Step 4: "wrote uibm_k8_workspace.xml: 163919 bytes, 34 rows", 0 errors, 0 warnings, 85 notes, RESULT clean (answer: 34). Upload 23:15; Preview "Succeeded in 2 Seconds", Inserted 34, Collisions 0, Total 34, 0 preview problems; Commit "Succeeded in 1 Second". |
| Q | PASS | Local set `cc6e3cbe831ddb50d6401665eeaad351` (complete), 34 `sys_update_xml` rows, no Error in the log. `verify_readback.py records.spliced.json readback --alias pdi --global`: 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | `/now/uibm-k8/home` opens. `/simplelist/incident`: a real click on INC0010836 "UIBM K8 test A" opened `/now/uibm-k8/record/incident/dc7ef0fe831ddb50d6401665eeaad330` with "Save" and "UIBM K8 Ping". A real click on Ping: info message "Ping". List page > "Lists": "No lists available", as the answer says. Workspaces menu: there after a reload. |
| B | PASS | The answer's address opened "UIBM K8 Record Default" within 30 s, scope Global, right tree, no repair prompt, 2 warnings. Not saved. |
| S | not run | |
| N | PASS | INC0010837 "UIBM K other test" here: no Ping, also not in the "..." menu. INC0010836 in `/now/uibm-k7`: no Ping, also not in the "..." menu. INC0010835 "UIBM K8 test C" in Service Operations Workspace: no Ping, also not in the "..." menu. INC0010836 in the T8/C workspace: exactly one Ping (the T8/C one). Access with and without `itil`: not run (needs impersonation). |

## Record page (step 2)
The answer's read gave 57 routes. I chose the T8/C record page `8b7f7c8a7be64b9891cd4e30a3718d8b` (made by `Workspace()`, installed some minutes before, not changed; no client scripts). The rules of this round forbid a browser download, so I built `export.xml` (71,241 bytes) from a `now-sdk query -a pdi` read with `tester/json_to_unload.py`, as in earlier rounds. This is a tester method, not a hand fix; the browser step Export > XML itself is not tested.

## The answer's untested points and how they came out
- `use_layout_items_only` = false on an update set commit: Save and the other stock actions still show beside Ping.
- An empty list menu on path A: imports clean; the Lists tab says "No lists available".
- Option B (page from a local build): not used here; tested in T7/A, works.

## Hand fixes
None.

## Prompt problems found
1. Small, new: `/simplelist/incident`, the address of the check, shows "undefined" as its title (see `T8/C/result.md`).
2. Small: the option A read gives 57 rows here and does not show which pages `Workspace()` made or whether somebody changed them. The user must know that.
3. Small: `cd` and `T=` hold the generator's own folders.

Console: "Unsupported GlideList event: undefined" from the platform's analytics bundle when the list is used; no effect seen.

## Records left
The 34 rows; retrieved set `dcdc145a24dc5995757370b738139225`, local set `cc6e3cbe831ddb50d6401665eeaad351`. Registry `b1efa567458d2e1aabdc586bf86fb0ce`, page `869806c6c295f7eb30adf11577f85b0a`, action config `b57bc4160e2add52d4558c11e4f9512e`, assignment `73d1f66e33f0b20644965af576f3b2a9`, ACL `448669cd805700a2182a0085d89c4e62`. Test incident INC0010836 "UIBM K8 test A" (made by Table API, not changed later). The session's application and update set were not changed.
