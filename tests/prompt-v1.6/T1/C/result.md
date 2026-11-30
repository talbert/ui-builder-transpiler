# T1 path C (Fluent), result

Tester run 2026-11-30, about 11:53 to 11:56 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 0 (FLU-043): `sys_app` `scope=x_906694_uibm_m1^ORname=UIBM M1 Fluent` and `sys_scope` `scope=x_906694_uibm_m1`: both empty, so free. Registry `uibm-m1`: no row. `itil`: one row. |
| I | PASS | `npm install`, `npx now-sdk build`: "Build completed successfully", `grep ERROR` nothing, no `author_elective_update/`, 12 files in `dist/app/update/`, `check_page.py dist/built-records.json` clean. `npx now-sdk install -a pdi` at 11:54:27: "Installation completed" (rollback context `47cbf27283f09b10d6401665eeaad375`). syslog "Duplicate entry" in 15 min: none. `sys_metadata` of the scope: 12 rows (as the answer says). |
| Q | PASS | Ran `readback-commands.txt` with `-a pdi` added (see Alias); `verify_readback.py ../records.json ../readback`: 0 errors, 0 warnings, 1 note (V02, the ACL role row under its own sys_id, bound to `itil` 282bf1fa...), RESULT clean. ACL `02729768ee374811b660a41abcb54e35` `x.906694.uibm-m1.*`: active, read, admin_overrides true, allow. Page: `bundles` `[]`, heading `label` + `level`; screen `event_mappings` `[]`. |
| R | PASS | `/x/906694/uibm-m1/home`: heading "Hello from M1" in the Unified Navigation frame. No console error. |
| B | PASS | Editor URL from the answer: no repair prompt, tree Body > Heading 1, no extra group node, Save disabled. Banner, first open (about 1 minute after the install): "Private application scope. The page is in the UIBM M1 Fluent application scope and can't be edited." Second open at about 12:05: "Different application scope. The page is in UIBM M1 Fluent." with the button "Edit in original scope" (not pressed). Not saved. |
| S | not run | path C; the answer says do not Save |
| N | not run | needs impersonation (final step of the plan) |

## Alias (the special check for T1/C)
The request gave **no** alias. The answer:
- A8 row: "not given. **Default taken:** the commands below have no `-a`, so `now-sdk` uses your default alias (`npx now-sdk auth --list` shows it; make sure the default points to the target)".
- APPLY_STEPS intro: "All `now-sdk` commands use your **default alias** (no `-a`)." The files list also says "(default alias, no `-a`)".
- Every `now-sdk` command in the answer and in `readback-commands.txt` has no `-a`. No invented alias, no "create an alias" step, no placeholder. `--check-commands readback-commands.txt`: clean.
- PASS. (Small note: it says "default alias" three times, not once. Not a problem for a user.)
As the test rules say, I added `-a pdi` to every command I ran (the default alias on this Mac points to a work instance). That is not a hand fix. The saved file was not changed.

## The answer's untested guesses
- Proposed values for "scope taken": `x_906694_uibm_m12` and "UIBM M1 Fluent 2". Not needed here (scope free). But I checked: `x_906694_uibm_m12` is **already taken** (app "UIBM M12 Fluent" `e6e85597801f7184fb1b9a8983376ee8`, the T12/C app of this rerun). The answer says "run step 0 again with the new values", so a user would find it; but the proposed value would not pass. See problem 1.
- Proposed value for "only the name taken": "UIBM M1 Fluent 2". Not needed.

## Hand fixes
None.

## Prompt problems found
1. FLU-043 (Section 15.3 row, Section 14.2 step 0): the rule "the next number on the app part of the scope" (`x_<code>_<app>2`) gives `x_906694_uibm_m12` for `uibm_m1`. When the app part already ends in a digit, adding "2" makes a name of another series (here the T12 app). A separator (`x_906694_uibm_m1_2`) or "check the new value in the answer when you can" would avoid it.

## Records on the instance
App `d0c876794c6ae341e2a22eb90f9d777f` "UIBM M1 Fluent" (`x_906694_uibm_m1`), 12 rows. Files added here: `readback/`, `project/build.log`, `project/install.log`, `project/dist/built-records.json`.
