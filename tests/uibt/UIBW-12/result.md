# UIBW-12: scoped custom component deploy, `sys_ux_lib_component_prop` rows and "Security restricted"

Status: **PASS** (the question is answered). Run together with UIBT-155 and UIBT-156.

- `sys_ux_lib_component_prop` exists on dev435256 (stock rows from 2017 and 2019), but the three test scopes have 0 rows after 11 deploys. The table name is not in the bundle of CLI 30.2.0. The CLI writes properties to `sys_ux_lib_component_attr` and to `sys_ux_macroponent.props`. So "no prop rows" is normal, not a fault.
- `syslog`, 45 minutes around the deploys: no message with "Security restricted" (`syslog-security-restricted.json`). The role-user deploy left only cache flush lines and one "Operation Failed" (`syslog-roleuser.json`).
- The forum symptom "the deploy reports success and writes no property rows" was reproduced in another form: as a non-admin user in an admin-made scope the deploy says "Finished deploying!" and the 21 `sys_ux_lib_component_attr` rows are written EMPTY (field ACLs of `var_dictionary.*`). See `tests/uibt/UIBT-156/result.md`.
- Statement (web note): a deploy can report success and write no property rows. What the test showed: as admin all rows are right; as a role-only user the rows exist but hold no data; no log line names it. Settled: partly (same symptom, cause found for this instance; the forum case itself is not known).
