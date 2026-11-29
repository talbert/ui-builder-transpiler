# UIBT-115: audience fields

**Status: PASS (Q, R as 4 users).** One sub-case not possible through the Table API (a role NAME stored in `roles`). Batch N-access2, 2026-11-28.
Rows: `tests/uibt/_N-access2/writes.js` (experience "UIBM T115", path `uibm-t115`). Each route has an audience variant at order -10 and a default at order 0.

| Route | Audience on the -10 variant | canvas only | a | b | a+b |
|---|---|---|---|---|---|
| `r1` | `roles` = sys_id of `uibm_t1_a`, `role_names` empty | DEFAULT | audience variant | DEFAULT | audience variant |
| `r2` | sent `roles` = "uibm_t1_a"; the Table API stored the sys_id | DEFAULT | audience variant | DEFAULT | audience variant |
| `r3` | `role_names` = "UIBM_T1_A" (stored in upper case) | DEFAULT | **audience variant** | DEFAULT | audience variant |
| `r4` | two audiences on one screen (A and B) | DEFAULT | audience variant | audience variant | audience variant |
| `r5` | screen A (low id, link order 10) and screen B (high id, link order 5) | DEFAULT | A | B | **A** |
| `r6` | the same with link order 5 and 10 | DEFAULT | A | B | **A** |
| `r7` | `sys_ux_applicability.active` = false, `role_names` a | DEFAULT | **audience variant** | DEFAULT | audience variant |
| `r8` | link row `sys_ux_applicability_m2m_screen.active` = false | **audience variant** | audience variant | audience variant | audience variant |
| `r9` | `roles` = a, `role_names` = "uibm_t1_b" | DEFAULT | **DEFAULT** | audience variant | audience variant |
| `r10` | audience with no role in both fields | audience variant | audience variant | audience variant | audience variant |

- `roles` alone works. When `role_names` is filled, `role_names` decides and `roles` is not read.
- Role names match without regard to case.
- Several audiences on one screen: the user needs one of them.
- `sys_ux_applicability_m2m_screen.order` plays no part in the choice (the lower screen sys_id won in both runs).
- `sys_ux_applicability.active` = false does NOT switch the audience off: it still filters. An inactive LINK row removes the restriction: the variant then fits everyone. An audience with no role fits everyone.
- Lists (workspace `/now/uibm-t50/list`, category of UIBT-51, all lists on `incident`): user a+b with `itil` sees only "UIBM T51 Open" (audience `itil,admin`). The two lists with NO `sys_ux_applicability_m2m_list` row and the list whose audience the user is not in are not shown. A `canvas_user` without `itil` gets "No lists available / You can request list access from your admin." `admin` sees a list with no link row (UIBT-51). So for a non-admin user a list needs an audience link.

## Open points
| Statement in the monograph | What the test showed | settled |
|---|---|---|
| U-0106 (ch03 3.x; ch15 15.6.x): "So the instance still reads `roles` when `role_names` is empty. … no test proves it." | Proven (`r1`). And `roles` is ignored when `role_names` has a value (`r9`). | yes |
| U-0107 / U-0668 (ch03; ch15): role of `sys_ux_applicability_m2m_screen.order` | None seen in the variant choice. | yes |
| U-0108 (ch03): "A user outside the audience fell through to the default variant. `admin` got the audience variant without the role." | Confirmed for four users. | yes |
| U-0366 / U-1084 (ch09 9.x; ch18 18.6.5): "the m2m row may be optional. Test UIBT-51 confirms it for `admin`" | Only for admin. A non-admin user with read access to the table does not see a list without the link row. | yes |
| U-0565 / U-0670 (ch13 13.x; ch15): a role name in `roles` | The Table API turns the name into the sys_id, and that works. A raw name in the field (update set or Fluent build) was not tested. | partly |
| U-0660 (ch15): "an audience with `roles` only worked on that instance … not our own test" | Our own test now (`r1`). | yes |
| U-0661 (ch15): "Audiences are currently case sensitive" (old video) | Not on this instance: "UIBM_T1_A" matched the role `uibm_t1_a`. | yes |
| U-0667 (ch15): "A variant with several audiences fits if the user is in any one of them." | Confirmed (`r4`). | yes |

## Records
Registry `71150070c0de83b0d310d6401665eeaa`; audiences `71150090…` to `71150097…` and `71150099…`; lists `7115ff01…`, `7115ff02…`, list link `7115ff03…` (in the UIBT-51 category `17e2840486fd4d8b924859a0a4900e38`). Role `itil` was given to `uibm.t1.ab` (`sys_user_has_role` `6fc7e592837c1710d6401665eeaad3ed`).
