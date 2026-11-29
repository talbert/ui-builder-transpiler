# UIBT-151 Shell menus, shortcuts and landing

Status: **PARTIAL** (Q, R, N ran). The shortcut part gave clear results. The menu and the utility item did not show. `glide.login.home`: **not run, needs a go-ahead**.

Run: 2026-11-28, about 16:40 to 17:20 Denver time. dev435256, user admin, Global scope, UI Builder 30.1.12. Writes by Table API from a classic page tab. Checks I (update set XML) and F (Fluent) not run. No impersonation.
Files: `notes-raw.md` (every body value sent and every observation, in run order), `records-readback.json` (the rows as stored, read with `now-sdk query -a pdi`; several JSON objects one after another).
All four test rows were set to `active` = false at the end, because they change the shell for every user. The stock shortcut for global search was checked again after that: it works.

## 1. `sys_polaris_menu_config`, type `snc_external`
- Insert of "UIBM T151 Menu" (`order` 50000): 201. The instance set `type` = `snc_external` (the default; not sent).
- Insert of one `sys_polaris_configurable_menu_item` for it: HTTP 403 "ACL Exception Insert Failed due to security constraints". The create ACL script needs `parent.type == 'snc_external'` with the roles `next_experience_admin` and `admin`, or `maint`. A Table API call has no parent record, so the insert fails. The classic form from the related list of the menu was not tried.
- With no item the menu did not show in the header (only "Admin" is in the overflow menu). This fits "a menu shows only after it has at least one item".

## 2. `sys_polaris_utility_menu_config`, type `custom`
- Insert of `id` "uibm-t151-util", `type` custom, `order` 105, `active` true, `icon` "star-outline", `uri` "/stats.do": 201.
- After a reload the header shows the same utility icons as before. The custom item did not show. `custom_element_name` and `lit_widget` were not tried.

## 3. `sys_ux_keyboard_shortcut`
- An insert that sends both platforms (`windows` and `mac`) is refused: rule "Validate and Convert Platform Shortcuts", message "Conflicting modifications detected: Simultaneous modification of both platform shortcuts is not allowed. Please allow auto-conversion to take place."
- An insert that sends only `windows` works. The rule adds the `mac` block (`ctrlKey` becomes `metaKey`) and stores the letter in **upper case**: sent "g", stored "G".
- A second row for the same definition with the **same** `order` is refused (403): "... is attached to the same definition with order of ... To override a shortcut, the order must be incremented."
- "UIBM T151 Search upper": definition "Go to global search", keys Ctrl+Alt+U (Mac: Cmd+Alt+U), `order` 10. After a reload Cmd+Alt+U opens the global search, and the stock keys Cmd+Alt+G **no longer** do. So the row with the higher `order` replaces the keys of its definition. The upper-case letter works.
- "UIBM T151 Collide": definition "Focus on active alert", the stock keys of the global search (Ctrl+Alt+G), `order` 100. With only this row active, Cmd+Alt+G still opens the global search. So a higher `order` on another definition does not take the keys away.

## 4. `glide.login.home`
Not run, needs a go-ahead. The property was not read or changed.

## Open points
| Statement in the monograph | What the test showed | Settled |
|---|---|---|
| ch11 11.3.5: the shell reads the parent app property together with `featureRoutes`; no record states the rule | Not tested | no |
| ch11 11.7 and ch17c F-WSP-441: `glide.login.home` | Not run, needs a go-ahead | no |
| ch11 11.8.3: how the shell picks between the priority list and the active experience | Not tested | no |
| ch11 11.9.2: a customer menu should get `snc_external`; no such row exists | The default is `snc_external`. The menu needs an item, and the item cannot be made by Table API (ACL with `parent`) | partly |
| ch11 11.9.6: a `custom` row can add an own utility item | A custom row with `icon` and `uri` did not show | no (not with these two fields) |
| ch11 11.16: upper case in the deny list, lower case in shell rows; does the match ignore case? | The save rule itself writes upper case for a new row, and the upper-case row works with a normal key press. So the match ignores case for shortcuts. The deny list was not tested | partly |
| ch11 11.16.3: `order`, "Highest value wins" | Within one definition the highest `order` replaces the keys (the stock keys stop). Between two definitions on the same keys the higher `order` did not stop the other one | yes |

## Rows (all `active` = false now)
`sys_polaris_menu_config` `6e4135d283fc1710d6401665eeaad39e`; `sys_polaris_utility_menu_config` `3a41b5d283fc1710d6401665eeaad368`; `sys_ux_keyboard_shortcut` "UIBM T151 Search upper" `a071fdd283fc1710d6401665eeaad377` and "UIBM T151 Collide" `2471f11683fc1710d6401665eeaad343`.
