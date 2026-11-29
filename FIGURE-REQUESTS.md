# Screenshot requests from the chapter writers

Each line is a screenshot a chapter asked for. Capture on dev435256 in Chrome, save to images/, then add the image to the chapter.


## ch01-names.md

- [x] the User menu > Preferences > Debugging panel on dev435256, to show the label "Seismic Developer Tool".
- [x] the All menu on dev435256 filtered to "Now Experience Framework", to show the old menu name with its modules.
- [x] a list view of `sys_properties` on dev435256 with the filter `nameSTARTSWITHglide.ui.polaris`, to show the Polaris property names next to their "Unified Navigation" descriptions.
- [x] the same incident form twice on dev435256, once in Core UI (Next Experience off for the user) and once in Next Experience UI, to show the two looks.

## ch02-architecture.md

- [x] the browser address bar and page for `/now/sow/record/incident/<sys_id>` on dev435256, with the shell parts labelled (frame header, toolbar, tabs, content).
- [x] the form of `sys_ux_page_registry` for Service Operations Workspace in the classic user interface, showing App Shell UI, Parent App, Admin panel and the UX Page Properties related list.
- [x] the form of one `sys_ux_app_route` (route `record` of Service Operations Workspace), showing Route type, Fields, Optional parameters, Screen collection and Parent Macroponent.
- [x] a classic list inside the Next Experience frame, with the address bar showing `/now/nav/ui/classic/params/target/...`.

## ch03-experience-tables.md

- [x] the classic form of a `sys_ux_page_registry` row with its related lists "UX Page Properties" and "UX Application Category M2Ms" (All > Now Experience Framework > Experiences > UIBM UIB Global).
- [x] the classic form of a `sys_ux_app_route` row for a nested tab route, with the fields Parent Macroponent and Parent Macroponent Composition Element ID filled (for example the SOW route `incident-overview`).
- [x] the classic form of a `sys_ux_screen` row that shows the section "UX Screen Conditions" with the Scripted Condition tick box and script (for example the SOW screen "Playbook SNC").
- [x] the classic form of a `sys_ux_applicability` row with the fields Role names and Roles and the user criteria related lists (for example "SOW Service Desk Landing Page Audience").
- [x] the UI Builder page settings panel that shows Required parameters and Optional parameters for a record page (Service Operations Workspace > Record > Settings > General).

## ch04-macroponent.md

- [x] the platform form of the `sys_ux_macroponent` record "Home default" (`8942f0b183f01310d6401665eeaad34d`) on dev435256. Show Category, Extends, Composition, Layout model, Data, State and the related lists.
- [x] UI Builder variant menu with Developer > "Open page definition" open.
- [x] UI Builder Body > Configure panel with the page "Properties" list.
- [x] UI Builder Body > Events with "Handled events" and "Dispatched events", one event open with its payload fields.
- [x] UI Builder with a Viewport component selected on a page, showing the Component ID field (for example `viewport_1`) and the sub page list.

## ch05-data.md

- [x] The Add data resource dialog in UI Builder on dev435256. Show the application list on the left and the type badge on a card.
- [x] The data resource dialog for a "Look up multiple records" instance, Configure tab, with "When to evaluate this data resource" and the Conditions, Return fields, Order by and Max results inputs.
- [x] The same dialog on the JSON view, with a `results` array that shows `_row_data` and one field with `value` and `displayValue`.
- [x] The Events tab of a data resource, with Data Fetch Initiated, Data Fetch Succeeded and Data Fetch Failed.
- [x] The binding dialog with the Data types tab open on a data resource, one pill placed, and the Formulas tab visible.
- [x] The Formulas tab with the function list and the detail of CONCAT.
- [x] The classic form of a `sys_ux_data_broker_transform` record ("Data Broker Server Script") with Properties and Script filled.
- [x] The event handler form for "Create Record" with Execute, Table, the field values editor and Use display values. (captured: the handler form; the dialog "Edit field values" is not in the image)

## ch06-scripts-events.md

- [x] the client script editor in UI Builder with the include picker open (any page with one client script, on dev435256).
- [x] the "Add handler" picker on a Button, showing the handler groups (scripts, page-level handlers, data resource operations, platform handlers).
- [x] the "Open page or URL" handler dialog with a page selected and its `fields` and `params` inputs visible.
- [x] the Client state parameters panel with one parameter of each type (String, Number, Boolean, JSON) and the JSON preview.
- [x] the Body > Events tab with the "Handled events" and "Dispatched events" sections expanded.

## ch07-components.md

- [x] The Add content dialog of UI Builder with the Layouts tab open, on an empty page of a test experience on dev435256.
- [x] The Add content dialog with the Components tab open and the category list visible, on the same page.
- [x] The Styles tab of a Container with **Show advanced layout options** open, showing the flexbox and grid settings.
- [x] The stage of a page created with **Build responsive**, with the breakpoint selector at the top and one overridden value marked.
- [x] The Configure tab of a Repeater with the **Data array** property, and its Styles tab with **Enable styles**.
- [x] The Configure tab of a Tabs component with the tab list and the **Add** dialog that shows the four kinds of tab.
- [x] The Overlays section of the content tree with one modal, one popover and one modeless dialog.
- [x] The **Add** menu of Modals with the six modal types.
- [x] The preset picker that opens when a builder adds a Button on a page with a Form controller.
- [x] The Style class editor in the Styles tab, with one class defined.

## ch08-templates-controllers.md

- [x] the Create menu of the UI Builder home page, opened, on dev435256. It should show every menu item.
- [x] the Page collections tab of the UI Builder home page, and the create form for a new page collection (Name, App shell UI, Component, Description, controller fields).
- [x] a record page from the Standard record template, open in the editor, with the Form controller dialog open (Configure tab with Table, Sys ID, View, Preset, Is mapped to app shell).
- [x] the configuration panel of a component with a preset applied (for example Heading with the preset "Record title"), showing the locked properties and the override control.
- [x] the preset picker (Browse) with the None entry, the search box and the controller filter.
- [x] the controller builder and the preset builder, each with one record open. (captured in two images: req-ch08-06.jpg and req-ch08-06b.jpg)
- [x] the UI interaction builder with the interaction "Assign to me" open, showing the step diagram and the toolbox categories. (partial: canvas empty on this instance; no step diagram or toolbox. Rechecked 2026-11-27 with three interactions: the builder never creates the canvas. The console `TypeError` is not the cause. An outdated UI Builder store app is a likely cause, not confirmed.)
- [x] the page collection editor for "SOW - Sidebar tabs top", showing the warning "You're editing content in a page collection" and the Test values control.

## ch09-workspaces.md

- [x] UI Builder experience settings, "Side navigation" section, for any workspace on dev435256 (shows the page, icon, label and group fields).
- [x] Service Operations Workspace list page on dev435256 with the list menu open (categories and lists).
- [x] Service Operations Workspace incident record page on dev435256 (header, tabs, form, activity stream, contextual side panel).
- [x] The "+" menu of Service Operations Workspace on dev435256, open.
- [x] The classic form of a `sys_ux_list` record on dev435256 (shows the hide switches).
- [x] The Workspaces menu in the Next Experience header on dev435256, open.

## ch10-actions.md

- [x] the Action Assignment form of `sow_incident_resolve` in the Advanced view, from `sys_declarative_action_assignment.do?sys_id=127dba4b77733010e35c06e57b5a9949` on dev435256.
- [x] the UX Add-on Event Mapping form of "[SOW] Incident Resolve UXF", from `sys_ux_addon_event_mapping.do?sys_id=81507e9643332110361dff53e9b8f2bc`.
- [x] the UX Actions Configuration "SOW Actions" with its related lists, from `sys_ux_action_config.do?sys_id=f03cde97534130108b91ddeeff7b12f5`.
- [x] the action bar of an incident in Service Operations Workspace at run time, with the Create split button open (`/now/sow/record/incident/<sys_id>`).
- [x] the UI Action form "Close" on incident, scrolled to the workspace section (Workspace Form Button, Workspace Form Menu, Format for Configurable Workspace, Workspace Client Script).
- [x] UI Builder, a List component selected, Events tab, the section for declarative action event mappings.
- [x] the UI interaction builder with the interaction "Assign to me" open (`sys_ui_interaction` sys_id `132a6227ff0103102072ffffffffff8d`), with the step list in view. (partial: same image as ch08-07; canvas empty on this instance, no step list. Rechecked 2026-11-27: the builder never creates the canvas. The console `TypeError` is not the cause.)

## ch11-next-experience.md

- [x] the Preferences dialog, Theme tab, on dev435256 (user menu > Preferences > Theme), with the Coral and Polaris tiles and their variants.
- [x] the Unified Navigation header with the All menu open and pinned, on dev435256, with labels for the logo, menus, contextual app pill and utility icons.
- [x] the `sys_ux_theme` form of "Polaris" on dev435256, with the tab "Compositional: App Theme" open to show the columns Applicability, Order, Style and Type.
- [x] a classic list inside the shell, with the address bar showing `/now/nav/ui/classic/params/target/incident_list.do`.
- [x] Theme Builder Manager page (`/now/theme-builder/home`) with the Published and Unpublished columns.
- [x] a banner announcement under the header on dev435256. (captured: the banner shows above the header, not under it)

## ch12-custom-components.md

- [x] the UI Builder component picker with a custom component found by its label (deploy or import one sample component on dev435256 first).
- [x] the Events tab of a custom component in UI Builder that shows a dispatched event from `sys_ux_macroponent.dispatched_events`.
- [x] the `sys_ux_macroponent` form of a custom component wrapper on dev435256, with the fields Root component, Props and Dispatched events in view.
- [x] a terminal with the output of `snc ui-component deploy` for a sample project. (text block from deploy1.log, not an image)

## ch13-fluent-sdk.md

- [x] the Fluent workspace "UIBM Scoped WS" at `https://dev435256.service-now.com/x/906694/uibm-scoped/home`, showing the shell, the Home and List icons and the text "You don't have any dashboards yet".
- [x] the error page at `https://dev435256.service-now.com/now/uibm-scoped/home` with the text "The page you are looking for could not be found."
- [x] the List page of "UIBM Scoped WS" at `/x/906694/uibm-scoped/list`, showing the category "UIBM Scoped Incidents" with the lists "Open" and "All".
- [x] the `sys_app` form of "UIBM Scope Test B GlobalApp" (`sys_app.do?sys_id=e50fc91ae89342c9bb1e4b6cf36f6751`), showing Scope = global.

## ch14-scopes.md

- [x] UI Builder editor with a store page open while a different application is selected, showing the full scope banner and the "Edit in original scope" control (open a Service Operations Workspace variant on dev435256 with Global selected; do not click the control).
- [x] the UI Builder application picker opened, showing "Global", "UIBM Scope Test B GlobalApp" and "UIBM Scope Test A" in the list (dev435256, UI Builder home, top right).
- [x] the UI Builder experience overview for "UIBM GlobalApp WS" (`/now/builder/ui/experience/5367341dd4454b878baa84c19066b832`), showing the URL path and the Application scope value for a case B application.

## ch15-security.md

- [x] the Access Control form for a `ux_data_broker` ACL on dev435256, with Type, Operation, Name (in free text mode) and the Roles list visible (open any shipped row, for example sys_id `3891a569432211108b2b53c5abb8f2d1`).
- [x] the Audience form (`sys_ux_applicability`) for "SOW Service Desk Landing Page Audience", showing Role names, Roles and the related lists User criteria inclusions and exclusions.
- [x] the UI Builder experience settings panel that shows the Roles and the link "Open access control list", for the test experience "UIBM UIB Global".
- [x] the UI Builder stage message when a data resource fails its ACL ("ACL did not allow execution"). This needs a test data broker with no ACL on the PDI. (captured: the message shows in the data resource dialog, not on the stage)

## ch16-lifecycle.md

- [x] the UI Builder menu icon > Manage performance settings > Advanced performance settings modal, with the Priority tab and the Cache and headers tab, on dev435256.
- [ ] the Next Experience Developer Tools "Next UI Inspector" Components tab on a workspace page of dev435256, with one component selected. (skipped: the tool opens outside the working tab; not opened)
- [ ] the Next Experience Developer Tools "Next UI Profiler" tab with a recorded page load of a workspace on dev435256. (skipped: the tool opens outside the working tab and needs a recording)
- [x] an ATF test with an "Open Workspace Page" step and a "Test Page" step, with the page inspector open, on dev435256. (captured in three images: test form req-ch16-04.jpg, step form req-ch16-04b.jpg, and the page inspector req-ch16-04c.jpg on `/now/uibm-it-1/home`; test running is disabled)
- [x] the Default update set of TT10 Scoped Test (list of `sys_update_xml` rows with the Type column) after the UI Builder test, on dev435256.
- [x] the UI Builder save conflict dialog ("You're working on an outdated page variant") and the presence avatar. (captured on 2026-11-28 with a second user in a second browser session, in two images: banner and presence avatar req-ch16-06.jpg, dialog "Overwrite with your changes?" req-ch16-06b.jpg; inserted in ch16 section 16.10.2)
- [x] the Versions related list on a `sys_ux_macroponent` record, and the Compare versions panel in UI Builder.
- [x] System Logs > Client Interactions list with the columns Type, Total UI Time and UXF Screen Route, on dev435256.

## ch17a-features-experience.md

- [x] the open **Create** menu on the UI Builder home, to show all entries.
- [x] the open **More** menu on the UI Builder home tab bar.
- [x] the experience settings screen with all its sections (General, Branding and theming, Side navigation, Notifications, Global search, Configure alerts).
- [x] the create page wizard steps after the template gallery: name and URL path with **Type**, URL parameters, variant with audiences and conditions, and the responsive choice.
- [x] the page settings **General** section with required and optional parameters.
- [x] the open **Open records** menu in the variant settings, and the editor **Developer** menu.
- [x] the editor header with the test value pills, **Preview** and **Open URL path**.
- [x] the page collection create form and a page collection overview.

## ch17b-features-editor.md

- [x] the toolbox dialog with the **Layouts** and **Components** tabs, opened from **Add content** on an empty Body.
- [x] the data binding dialog with the **Data types** and **Formulas** tabs, opened from the **Label** property of a Heading.
- [x] the **Add handler** picker, opened from **Events** on a Button, with the list of standard handlers.
- [x] the breakpoint selector above the stage on a page created with **Build responsive**.
- [x] the **Usage** tab in the dialog of a data resource.
- [x] the **Utility panel** and **Dock** roots after a click, with the configuration panel.
- [x] the **Client state parameters** editor and the client script editor with the **Script include** picker.

## ch17c-features-workspace.md

- [x] the experience settings in UI Builder with the Side navigation tab open, on a workspace on dev435256.
- [x] a Service Operations Workspace incident record page that shows the action bar, the record tabs, the ribbon area and the contextual side panel.
- [x] the list page of Service Operations Workspace with the list menu, the categories and the "My lists" entry open.
- [x] an Action Assignment form (`sys_declarative_action_assignment`) in the Advanced view, with the related lists Action Configurations, Action Exclusions and UX Add-on Event Mappings.
- [x] the Unified Navigation header with the All menu pinned, the globe icon pickers open and the user menu open.
- [x] the Theme Builder Manager page with the Published and Unpublished columns, and Preferences > Theme for a user.

## ch18-transpiler.md

- [x] the Retrieved Update Sets preview page on dev435256 after loading a generated set, with the preview problem list visible.
- [x] UI Builder on dev435256 with a generated page open (test UIBT-23): content tree, data panel and event panel in one view. (captured: req-ch18-02.jpg now shows the generated page "UIBM Gen C" of test UIBT-23; req-ch18-02b.jpg shows the runtime page with "Clicks: 2")
- [x] a `sys_ux_macroponent` form on dev435256 after a save of a faulty page row (test UIBT-00f), with the "Validation results" message of the business rule "Macroponent validator" visible. (captured: the message showed only after a fourth fault, in the layout model)
- [x] the UI Builder application picker with a named app in global scope listed next to Global (settles open question 29).
