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

---

# 2026-11-28 (evening), batch Y2-login-home: the `glide.login.home` part

Status of this part: **PASS** (R ran with real logins; Q for the property row). The owner gave the go-ahead for a short change of the property. With this part the status of the whole test stays PARTIAL (menu and utility item are as before).

Run: 2026-11-28, 19:40 to 19:51 Denver time, dev435256. Admin reads and writes: Table API by `fetch` from one own Chrome tab. Test users: real logins at `/login.do` in the built-in browser (`uibm.t02.canvas` with only `canvas_user`; `uibm.t02.none` with no role; `uibm.t1.ab` with `itil` and the Service Operations Workspace roles). No impersonation, no `cache.do`.
File: `login-home-before.json` (the full `sys_properties` row before the change).

## 4a. Before
- `sys_properties` `glide.login.home` exists: `b2520661c61122810109f28b849bc1a6`, value `ui_page.do?sys_id=9463468983e41f10d6401665eeaad3ac`, `ignore_cache` false, `sys_mod_count` 9. Field description: "The default homepage displayed on login. If blank, last page visited will be used."
- No test user has a `sys_user_preference` row `my_home_navigation_page`.
- Landing with the stock value (fresh browser session, login at `/login.do`):

| User | Lands on | `/` and `/navpage.do` open |
|---|---|---|
| `uibm.t02.canvas` | `/now/nav/ui/classic/params/target/ui_page.do%3Fsys_id%3D9463...` | the same |
| `uibm.t02.none` | the same | the same |
| `uibm.t1.ab` | `/now/sow/home` (Service Operations Workspace) | `/now/sow` |

So the instance puts the property value behind `/now/nav/ui/classic/params/target/` by itself. For `uibm.t1.ab` a stock row of `sys_homepage_destination_rule` ("SOW Landing Page", property `glide.ui.homepage_destination_rules.enabled` = true) decides, not the property.

## 4b. Change (19:46:26 Denver)
PATCH of the existing row (no new row): `value` = `/now/uibm-t50/home`. HTTP 200, `sys_mod_count` 10. The new value worked at once, with no cache flush by hand.

## 4c. Effect
| Who | After login | `/` and `/navpage.do` |
|---|---|---|
| `uibm.t02.canvas`, no preference | First URL `/now/nav/ui/classic/params/target/%2Fnow%2Fuibm-t50%2Fhome`, then the shell goes on to `/now/uibm-t50/home` ("Home, UIBM T50 Workspace") | `/now/uibm-t50/home` |
| `uibm.t1.ab` (`itil`, SOW roles) | `/now/sow/home`, as before | `/now/sow`, as before |
| `uibm.t02.canvas` with `my_home_navigation_page` = `$pa_dashboard.do` (row written by admin at 19:47:31, user field = the test user) | `/now/nav/ui/classic/params/target/%24pa_dashboard.do`, which ends on the Dashboard Library of Platform Analytics | the same |
| admin, session kept, a new tab at `/` (admin's own `my_home_navigation_page` is empty) | `/now/uibm-t50/home/params/sys-id/20f5a91d.../edit/false` (the home page of the UIBM T50 workspace) | a `fetch` of `/` and of `/navpage.do` ends on `/now/uibm-t50/home` |

- `/now/nav/ui/home` did not change for any user: it stays the Unified Navigation home.
- Order seen: user preference `my_home_navigation_page` wins over `glide.login.home`. A matching homepage destination rule wins over `glide.login.home`. (Preference against destination rule: not tested.)
- A URL that a guest asked for before the login wins over all of this for that one login (see `notes/instance/uibt-results-Y2-login-home.md`, part 1).

Not captured: one script then set three more values in a row (`/now/nav/ui/home`, `now/nav/ui/home`, `now/uibm-t50/home`; `sys_mod_count` 11 to 13, between 19:48 and 19:49:07) and timed out before it gave its results. So there is no result for a value without the leading slash on a `/now/...` path. It was not repeated, because each write to this property (`ignore_cache` false) flushes caches: after each write some `/$uxapp.do` transactions took 12 to 15 seconds (`syslog_transaction`).

## 4d. Set back (19:49:27 Denver, 3 minutes after 4b)
PATCH `value` = `ui_page.do?sys_id=9463468983e41f10d6401665eeaad3ac`. Read back by `fetch` (19:50:48) and with `now-sdk query -a pdi`: the value is the old one. The preference row of the test user was deleted (19:50:17, HTTP 204; no landing preference rows are left for that user). Login of `uibm.t02.canvas` at 19:50:41: lands on `/now/nav/ui/classic/params/target/ui_page.do%3Fsys_id%3D9463...`, and `/` opens the same. Stock behaviour is back.

What could not be set back: `sys_mod_count` is 14 (was 9), `sys_updated_by` is `admin` (was `developer.program.hop@snc`), `sys_updated_on` is 2026-11-29 02:49:27 UTC. The row's existing `sys_update_xml` record in the update set "Default" was written again; its payload holds the old value.

## Open points of this part
| Statement in the monograph | What the test showed | Settled |
|---|---|---|
| `monograph/ch11-next-experience.md`, section 11.7: the video states that `glide.login.home` must point into `now/nav/ui/`; "We did not test the effect." (also row 14 of the question table near the end of the chapter) | Not needed. The value `/now/uibm-t50/home` works, and so does the stock value `ui_page.do?...`. The platform itself builds `/now/nav/ui/classic/params/target/<value, URL-encoded>`; for a `/now/...` value the shell then goes on to that experience. | yes |
| `monograph/ch17c-features-workspace.md`, F-WSP-441: set `glide.login.home` for the default page after login; "The slashes are not confirmed" | The property sets the page after login and what `/` opens, for users with no start page preference and no matching homepage destination rule. A value with a leading slash (`/now/uibm-t50/home`) works; a classic value with no leading slash (`ui_page.do?...`) works. `now/...` with no leading slash: no result. | partly |
| `monograph/ch17c-features-workspace.md`, F-WSP-298 (start page preference) | `my_home_navigation_page` wins over `glide.login.home`, also when an admin writes the row for the user. | yes (new fact) |
| `monograph/ch11-next-experience.md`, section 11.3.5 (`featureRoutes` pairing) and 11.8.3 (priority list against active experience) | Not tested in this part | no |
