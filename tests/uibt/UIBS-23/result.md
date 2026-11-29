# UIBS-23: Editor and builder home behaviour — result

Status: PARTIAL (10 of 22 points settled, 5 partly, 7 not tested). Run 2026-11-28, about 17:28 to 17:37 Denver time, admin, UI Builder 30.1.12.
Files: `prefs-01-after-favourite.json`, `screen-attrs-after-undo-save.json`, and `../UIBS-22/admin-prefs-after-run.json`.

## Catalogue: where each choice is stored

| Choice | Stored in | Detail |
|---|---|---|
| Recently opened cards, tab Recents | `sys_user_preference` `uib.recents` (user = the author) | JSON array, 36 entries at the time of the read. Entry: `id`, `label`, `name`, `scope`, `updated`, `type` (`page`, `experience`, …), `fields` `{mode, experienceId, routeId, screenId}`, `route` (`edit`), `isFavorite`; an experience entry also has `path`. The row is deleted and inserted again at each change. Several helpers worked as admin, so the list mixed all their pages. |
| Star on a card (favourite) | `sys_user_preference` `uib.favorites` | JSON array with the same entry form. The same click also rewrites `uib.recents` (`isFavorite` true there). Unstar > `[]`. |
| List view or card view on the Experiences tab | `sys_user_preference` `uib.homepage.mode` | `card` or `list` |
| Light or dark (icon top right > dialog "Appearance. Choose a display mode to personalize your interface across builders.") | `sys_user_preference` `glide.ui.udc.theme.variant` | Dark = `b628a1d278730210f8771243c40be6be`, a `sys_ux_style` row named "Dark" with `type` `variant`. Light = the row with an empty value. |
| "Did you know?" pop-ups | `sys_user_preference` `uib.dyk.<name>` (`formFactorPopover`, `testValuesPopover`, `pageCollectionPopover`) | Value `false` after "Got it"; the pop-up then comes back at the next open. ("Don't show this again" was not ticked.) |
| Stage width (click on the pixel value > "Stage controls": Stage size, Display options Fit to stage / Auto zoom / Actual size) | nothing on the server | Save stays off. At 900 px the breakpoint picker changed to "Medium (1280px)". The browser `sessionStorage` has a key `scaleZoomFit`. |
| Side panel toggle (icon at the panel edge) | nothing | The panel folds; tooltip "Expand left panel". No preference row. |
| Clear UI Builder cache (editor menu) | nothing seen | Message "UI Builder cache has been cleared. Refresh your web browser for these changes to take effect." No REST call in the request list, no preference row. |
| Undo after Save | editor memory | After 4 Saves the undo list still held all 7 steps ("Performance Settings Updated" twice, "icon edited", "added", "image source edited", …). Undo turned Save on again. |
| Dismiss an issue | `sys_ux_diagnostic_rule_dismiss` | See UIBS-20. |

Other observations:
- Home tabs at a window width of 1512 px: Home, Recents, Experiences, Components, Page collections, Controllers, Presets, More. "More" held one entry: "UI interactions".
- Create menu: Experience, Component, Page collection, Controller, Preset, UI interaction.
- Editor menu (three lines, top left): Duplicate variant, Clear UI Builder cache, Reload stage, Open related records (Open page definition, Open variant collection record, Open variant record), Manage performance settings, Compare versions. "Open variant collection record" opened `sys_ux_screen_type.do?sys_id=<screen type>` in a new browser tab.
- Usage tab of a new data resource: "This resource has no usage yet".
- Undo of a performance setting after Save, then Save again: the row `sys_ux_screen_attrs` kept the undone values (`sys_mod_count` 0, same `sys_updated_on`). So that undo was not written back.
- Runtime user menu on a page of "UIBM T50 Workspace": Profile, Preferences, Keyboard shortcuts, Impersonate user, Elevate role, Configure page, Log out. "Configure page" was not opened (see the incident in the summary file).

## Open points

| Tag | Statement in the monograph | What the builder did or wrote | Settled |
|---|---|---|---|
| U-0786 (ch17a, F-HOME-003) | "Recently opened cards: Where UI Builder stores the list: not yet observed" | `sys_user_preference` `uib.recents`. | yes |
| U-0787 (ch17a, F-HOME-004) | "Recents tab: … Storage of the recent items: not yet observed" | Same row. | yes |
| U-0788 (ch17a, F-HOME-007) | "List view or card view: Where UI Builder stores the choice: not yet observed" | `uib.homepage.mode`. | yes |
| U-0789 (ch17a, F-HOME-008) | "Which experiences the list shows: Whether the rule still holds today: not yet observed" | Not tested. | no |
| U-0790 (ch17a, F-HOME-013) | "More menu: The overflow of the tab bar depends on the window width. … In one capture the More menu held "UI interactions"." | At 1512 px: only "UI interactions". Other widths not tried (the window must not be resized). | partly |
| U-0791 (ch17a, F-HOME-014) | "Global search: No record changes. …" | Not tested. | no |
| U-0792 (ch17a, F-HOME-015) | "Favourites: Where UI Builder stores a favourite: not yet observed" | `uib.favorites` (and `isFavorite` in `uib.recents`). | yes |
| U-0795 (ch17a, F-HOME-022) | "Update notice: No record changes seen. What Update opens: not yet observed" | No update notice showed. Not tested. | no |
| U-0796 (ch17a, F-HOME-025) | "Light or dark builder: Where UI Builder stores the choice: not yet observed" | `glide.ui.udc.theme.variant` = sys_id of the `sys_ux_style` variant "Dark". | yes |
| U-0797 (ch17a, F-HOME-026) | "Create an application from the home: … Records: not yet observed" | Not run: it changes the current application of the shared session. | no |
| U-0799 (ch17a, F-HOME-029) | "Open UI Builder from a running page: No record change by the link itself. The builder has a route `redirect` …" | The user menu of a workspace page has "Configure page". It was not opened. | no |
| U-0867 (ch17a, F-SAVE-008) | "Does undo cross a save: Not checked by us" | Yes. The undo list keeps the steps made before a Save; Undo after Save works and turns Save on. | yes |
| U-0868 (ch17a, F-SAVE-010) | "Presence of other editors: No record known" | Not tested (one user only). | no |
| U-0869 (ch17a, F-SAVE-014) | "Clear the UI Builder cache: No record changes known" | A message only; no server call seen, no row. If a server cache is flushed was not proven. | partly |
| U-0870 (ch17a, F-SAVE-015) | "Builder Assistant on save: No record changes known for the check itself" | The check writes nothing. Only a dismissal writes a row, at Save. | yes |
| U-0873 (ch17b, F-EDT-010) | "Stage width: Not yet observed" | Popover "Stage controls"; no record. | yes |
| U-0876 (ch17b, F-EDT-016) | "Show hidden components on the stage: No source names a separate "show hidden" switch." | No such switch was seen in the editor menu or in Stage controls. A hidden component was not made. | partly |
| U-0877 (ch17b, F-EDT-020) | "Side panel toggles: No record changes. The function is read from the screenshot only" | Confirmed by a click: the panel folds, no record. | yes |
| U-0878 (ch17b, F-EDT-029) | "Developer menu: Open page definition opens the `sys_ux_macroponent` form. Variant record opens the `sys_ux_screen` form. View …" | In 30.1.12 the entries sit under "Open related records": Open page definition, Open variant collection record (opens `sys_ux_screen_type`, clicked), Open variant record. The other two were not clicked. | partly |
| U-0879 (ch17b, F-EDT-031) | "Edit page from the runtime: …" | Not tested. | no |
| U-0948 (ch17b, F-EDT-269) | "Usage tab of a data resource: No record changes. The content of the tab is not yet observed" | For a resource with no binding: "This resource has no usage yet". With bindings: not looked at. | partly |
| U-1060 (ch17c, F-WSP-349) | "UI Builder dark mode: The builder turns dark. It is an editor setting only. Records: not yet observed" | A user preference `glide.ui.udc.theme.variant`; the dialog says it holds "across builders". | yes |
