# UIBT-F2: why `sys_security_acl.decision_type` is `allow` after a commit that did not carry it

**Status: PASS. The cause is found.** Letters I, Q. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

## Reads
- Dictionary: `sys_security_acl.decision_type`, type choice (dropdown without "None"), **default value `allow`**, created on this instance 2026-10-05. Choices: `allow` "Allow If", `deny` "Deny Unless".
- Business rules on `sys_security_acl` that name the field: "Validate ACL using HasRightsToParent Sec" (before; it only reads the field) and "Store ACL Decision Type for Popup" (display). None sets it.
- **Script action "Update ACL default decision_type"** `4324661db742021066102181ce11a9d5`, event **`loader.tables.processed`**, active (`script-action.json`):
  `if (event.parm1.includes('sys_security_acl')) { var mu = new GlideMultipleUpdate('sys_security_acl'); mu.addNullQuery('decision_type'); mu.setValue('decision_type', 'allow'); mu.execute(); ... gs.log("Update ACL default decision_type event, Updated N ACLs with null decision types to have decision_type=allow") }`

## Import
File `out/uibm-f2.xml` (generator `gen_f2.py`, 4 rows, Global), retrieved set "UIBM F2 ACL defaults import" `8fb4ecb5c2f86ff5c06f50a290df1100`: uploaded at `/upload.do`, **Preview Update Set** (previewed, 0 problems), **Commit Update Set** (committed; local set `be557d9e83fc1710d6401665eeaad35d`). It creates three ACLs of type `ux_route`, operation `read`, with no role, for paths that no experience uses, and one macroponent for test UIBW-03.

| ACL | What the payload leaves out | Stored about 10 seconds after the commit | Stored one minute later |
|---|---|---|---|
| `now.uibm-f2a.*` `66502f78…` | only `decision_type` (no element) | `decision_type` **empty** | **`allow`** |
| `now.uibm-f2b.*` `614de9f6…` | `decision_type`, `active`, `admin_overrides`, `advanced`, `local_or_existing` | `decision_type` empty; `active` false; `admin_overrides` false; `local_or_existing` empty | `decision_type` **`allow`**; the other four unchanged (`active` still false) |
| `now.uibm-f2c.*` `3cc44bfc…` | nothing; `<decision_type/>` is there and empty | empty | **`allow`** |

`sys_mod_count` stayed 0 and `sys_updated_on` stayed the payload value on all three rows; `sys_audit` has no row for the field. `syslog`, 2026-11-29 00:29:47 UTC (the commit version rows are from 00:29:37): "Update ACL default decision_type event, Updated 3 ACLs with null decision types to have decision_type=allow".

## Answer
The commit applies **no** dictionary default, also not on `sys_security_acl` (row b: `active` and `admin_overrides` stay false although their defaults are true). `decision_type` is filled a few seconds later by the script action above. It runs after every load of rows into `sys_security_acl` (event `loader.tables.processed`), sets `allow` on every ACL with an empty `decision_type`, and writes with `GlideMultipleUpdate`, so no business rule runs and the audit fields do not change. It does this also when the payload carries an empty element.

`sys_app.license_model` = `none` was not looked into. One read: the dictionary default `none` is on `sys_package.license_model`.

| Statement in the monograph | What the test showed | Settled |
|---|---|---|
| ch18 18.6 intro, mark D: "an update set commit applies no dictionary default (test UIBT-104)"; Share import note: "partly contradicted" by `decision_type` = `allow` | Not contradicted. The statement holds. `decision_type` is a special case with its own script action. A reader who looks in the first seconds after a commit sees an empty value. | yes for `decision_type`; `license_model` open |
| rule for the generator | Write `decision_type` (`allow`) in the file. Do not rely on the script action: an ACL meant as "Deny Unless" that arrives with an empty value becomes "Allow If". Write `active` and `admin_overrides` too: they get no default. | new rule |

## Left on the instance
ACLs `66502f78ca2ae3ff4033339c72fb3442`, `614de9f6bd8f9d2a6604ac5a5183d16d` (inactive), `3cc44bfc9614c76c7506244927b79e57`; macroponent `1c602df5693d782d92530d8221f038b5`; retrieved set and local set as above. Read-back: `acl-rows-after.json`.
