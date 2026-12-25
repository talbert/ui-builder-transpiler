# Chapter 6. Client state, client scripts and events

This chapter covers the parts of a page that make it react. A macroponent is the record that defines a page or a component. A page is a `sys_ux_macroponent` record with `category=page`. Chapter 4 describes that record in full. A data resource is one configured use of a data broker on a page. A data broker is a record that defines how a page fetches or changes data. Chapter 5 describes data resources. A binding is a stored link from a property to a value, such as `@state.title`. This chapter describes three things:

- **Client state parameters.** These are page variables. The page stores them in `sys_ux_macroponent.state_properties`.
- **Client scripts.** These are JavaScript functions that run in the browser. Each one is a `sys_ux_client_script` record.
- **Events and event handlers.** An event is a named signal. An event handler is the action that runs when the event fires. The link between the two is an event mapping.

Counts marked [PDI] come from the instance dev435256. Counts marked [GH] come from exported apps in GitHub or GitLab repositories. Counts marked [SHARE] come from update sets on ServiceNow Share. Facts marked [NPM] come from the source of the npm package `@servicenow/cli`.

## 6.1 How the parts connect

UI Builder is event-driven. A component fires an event. An event mapping sends the event to one or more targets. A target can run a client script, fire another event, or call a data resource operation. No single script controls the whole page. [VID BGqsCO4YC9M 27:45]

An event does nothing until an author maps it to a handler. [DOC] A list row click does not navigate by default. A button with no mapped event is only decoration. [VID 9cmCOxE2gaY 28:20] [VID y03GPgfuNJA 41:03]

![Event sources, mappings and the three target types](../diagrams/ch06-event-flow.svg)

The Configure tab of a component holds its inputs. The Events tab holds its outputs. [VID ELScILWb-LA 1:40]

![The Events tab for the page Body in UI Builder, with page event mappings](../images/07-page-event-mappings.jpg)

The figure shows the page Body of the Service Operations Workspace home page. The Events tab has a section named "Page event mappings". It lists four source events on this page: `NOW_UXF_PAGE#ADD_NOTIFICATIONS`, "Page Notification Record Link Clicked", "Page property changed" and "Page ready". Each source event has handlers under it, such as "Add alert notifications", "Open page or URL", "Execute - Client script" and "Add event tracking". [PDI]

### 6.1.1 Where each part is stored

| Part | Table.field | Form |
|---|---|---|
| Client state parameters | `sys_ux_macroponent.state_properties` | JSON array |
| Page properties (inputs) | `sys_ux_macroponent.props` | JSON array |
| Client script | `sys_ux_client_script` (one row per script) | record with `script` |
| Client script include | `sys_ux_client_script_include` | record with `script` |
| Event definition | `sys_ux_event` | record with `props` |
| Component event mappings | `sys_ux_macroponent.composition`, key `eventMappings` on each node | JSON array per node |
| Data resource event mappings | `sys_ux_macroponent.data`, key `eventMappings` on each entry | JSON array per entry |
| Page event mappings | `sys_ux_macroponent.internal_event_mappings` | JSON object |
| Events the page fires upward | `sys_ux_macroponent.dispatched_events` | comma list of `sys_ux_event` sys_ids |
| Events the page accepts | `sys_ux_macroponent.handled_events` | comma list of `sys_ux_event` sys_ids |
| Variant event mappings | `sys_ux_screen.event_mappings` | JSON array |
| Add-on event mappings | `sys_ux_addon_event_mapping` | one row per mapping |
| Controller preset handlers | `sys_ux_controller_preset.event_handlers` | JSON array |

A sys_id is the 32-character key of a record. The rows in the table above come from [PDI], [GH] and [SHARE].

`sys_ux_macroponent.handled_events` and `sys_ux_macroponent.dispatched_events` have the type `glide_list`. A glide_list field holds a comma list of sys_ids. [PDI]

The table uses five terms that later sections explain:

- A **variant** is the `sys_ux_screen` row that places a page on a route (chapter 3).
- A **controller** is a reusable bundle of data and logic that a page adds like a data resource (chapter 8).
- A **preset** is a saved configuration of a component or a controller (chapter 8).
- A **declarative action** is a button or menu item defined as a record, not on the page (chapter 10).
- An **add-on event mapping** connects a declarative action to an event of a page (section 6.15).

Four more terms appear before their own sections:

- The **app shell** is the frame around every page of an experience. It handles navigation and modals (chapter 2).
- A **modal** is a dialog that opens over the page.
- A **viewport** is a component that shows a sub page chosen by a route.
- A **repeater** is a component that draws its content once for each item of an array (chapter 7).

## 6.2 Client state parameters

### 6.2.1 What a client state parameter is

A client state parameter is a variable that belongs to one page. Any component on the page can read it. Events and scripts change it. Speakers call it the scratch pad of the page. [VID ELScILWb-LA 0:51] [VID jPsoEgePh_I 54:01]

When a client state parameter changes, every component bound to it renders again. [VID OJ2_ee-Tk-w 8:09] [VID Ujw_Tm9_smI 5:53]

Data moves in three ways. Inside one page, use client state parameters or an event payload. Between pages, use page parameters. For larger data, write a record and pass its sys_id. [VID ak2cGXClaJ0 13:13]

### 6.2.2 Steps in UI Builder

1. Open the data panel and find "Client state parameters". [VID Y8gfGxmj-zM 68:11]
2. Select **Add**.
3. Enter a **Name**. The name has no spaces. [DOC]
4. Pick a **Type**: String, Number, Boolean or JSON. [DOC] The JSON type holds an object or an array. [VID Y8gfGxmj-zM 68:11]
5. Enter an **Initial value**. This is optional.
6. Click outside the dialog. The builder then takes the entry. [VID Y8gfGxmj-zM 68:11]
7. Save the page. The builder does not keep a new parameter until the author saves the page. [VID 8N9ciNzzrwc 8:57]

The builder shows a preview of the value as JSON. An empty string shows as `""`. A parameter with no initial value shows `null`. [VID dXZA02om2og 0:50] [VID 7pirVxwtmEY 9:39]

![The dialog "Edit client state parameters" with one draft row of type String, and the JSON preview.](../images/req-ch06-04.jpg)

A newer release shows a toggle for a Boolean parameter. An older release shows a check box. [VID 0e8Xkr5okbM 40:58]

An author can also create a parameter inside the "Update client state parameter" handler dialog. [DOC] [VID 5M5nXTmNZS4 0:00]

Some videos name the type "Integer" or "object". One speaker says there is no date type and holds dates as strings. [VID dXZA02om2og 0:50] [VID 6gHxWC9xvqw 5:45]

### 6.2.3 The stored JSON: `sys_ux_macroponent.state_properties`

The field `sys_ux_macroponent.state_properties` has the type `json`. Its label is "State". Its help text is "JSON Array, holding any state the client has set for this Macroponent". [PDI]

The value is a JSON array. Each entry is one client state parameter.

| Key | Type | What it holds | Example |
|---|---|---|---|
| `name` | string | The name used in bindings and scripts | `"listMenuOpen"` |
| `label` | string | Display label. It can stay at the builder default | `"newClientStateParam1"` |
| `description` | string or null | Free text | `""` |
| `fieldType` | string | Type as the builder shows it: `string`, `number`, `boolean`, `json` or empty | `"boolean"` |
| `valueType` | string | Type of the value: `string`, `number`, `boolean`, `json` or empty | `"boolean"` |
| `shape` | string | Always `""` in every source | `""` |
| `initialValue` | typed value object | The start value. It can be a literal or a binding | `{"type":"JSON_LITERAL","value":true}` |
| `id` | string | A builder id. Only newer files have it | `"BjodU47RIDEqd43CoKYR2u8c3y"` |

The Share files hold 165 entries in 29 pages. All 165 have `name`, `valueType`, `shape` and `initialValue`. 153 have `fieldType`. 138 have `label` and `description`. 27 have `id`. [SHARE]

`valueType` counts over the same 165 entries: empty string 49, `json` 38, `string` 35, `boolean` 25, `number` 18. [SHARE]

Real entries:

```json
[
  {"description":"","fieldType":"json","initialValue":{"type":"JSON_LITERAL","value":{}},
   "label":"contents","name":"contents","shape":"","valueType":"json"},
  {"description":"","fieldType":"boolean","initialValue":{"type":"JSON_LITERAL","value":true},
   "label":"listMenuOpen","name":"listMenuOpen","shape":"","valueType":"boolean"},
  {"description":"","fieldType":"","initialValue":{"type":"JSON_LITERAL","value":"260px"},
   "label":"listDividerPosition","name":"listDividerPosition","shape":"","valueType":""},
  {"description":"","fieldType":"","initialValue":{"binding":{"address":["routeParentTables"],"category":"app"},
   "type":"CONTEXT_BINDING"},"label":"routeParentTables","name":"routeParentTables","shape":"","valueType":""}
]
```
[GH]

A platform page stores the same shape:

```json
{"fieldType":"boolean","initialValue":{"type":"JSON_LITERAL","value":false},
 "name":"impactedLocationsAndUsersDataLoaded","shape":"","valueType":"boolean"}
```
[PDI]

The shortest valid entry seen has five keys. Its `initialValue` has no `value` key:

```json
{"id":"BjodU47RIDEqd43CoKYR2u8c3y","initialValue":{"type":"JSON_LITERAL"},
 "name":"selectedAppSysId","shape":"","valueType":"string"}
```
[SHARE]

The `label` can differ from the `name`. One entry has `"label":"newClientStateParam1"` and `"name":"dividerPosition"`. [SHARE]

### 6.2.4 The initial value

`initialValue` uses the typed value language of chapter 4. A typed value is a JSON object with a `type` key. Two types appear in `state_properties`:

- `JSON_LITERAL`: a fixed value. The value can be a string, number, Boolean, null, object or array.
- `CONTEXT_BINDING`: a value from the page context. The example above reads the `app` category.

Videos show a third case: an initial value bound to data resource output, such as `@data.look_up_note.result.title.value`. Two streams report that this did not work. The parameter stayed `undefined` until the user edited a field. The speaker's theory is that the page evaluates the initial value before the data resource returns. [VID PwZLd2phUZQ 22:55] [VID KhySvnQ0j28 49:18] The safe pattern is to set the parameter from the data resource's "Data Fetch Succeeded" event. [VID KhySvnQ0j28 50:59]

An initial value can be an encoded query fragment such as `active=true^category=`. [VID VoUZar4CRUk 22:58]

### 6.2.5 Reading a client state parameter

| Where | Syntax | Stored as |
|---|---|---|
| Binding in a property | `@state.<name>` | `{"type":"STATE_BINDING","binding":{"address":["<name>"]}}` |
| Binding to a nested value | `@state.settings.menu_items` | `{"binding":{"address":["settings","menu_items"]},"type":"STATE_BINDING"}` |
| Client script | `api.state.<name>` | script text |

[GH] [SHARE] [VID qG32iNGKDg8 1:38]

The `STATE_BINDING` object has one key in `binding`, which is `address`. [SHARE] A `STATE_BINDING` often sits inside a formula. This real value hides a component when `hideForm` is true:

```json
{"operation":{"left":{"binding":{"address":["hideForm"]},"type":"STATE_BINDING"},
  "operator":"EQUAL","right":{"type":"JSON_LITERAL","value":true}},"type":"BINARY"}
```
[GH]

### 6.2.6 Writing a client state parameter

There are two ways to write a client state parameter.

**From a client script.** Call `api.setState(name, value)`. Section 6.5.2 gives the details.

**From an event handler with no script.** Add the handler "Update client state parameter". Newer releases name it "Set client state parameter". [VID 0twp-VosLpo 4:23] The handler fires the platform event `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED`. The payload has two keys, `propName` and `value`. [GH] [SHARE] Section 6.11.1 shows the stored JSON.

### 6.2.7 Behaviour that affects tests

- `api.setState` runs asynchronously. A script that reads `api.state.<name>` right after it gets the old value. [DOC] [VID Pp3uUdTHtQ0 30:31] [VID cXkMWtMmHL8 35:17] The function form is a way out: the function runs at once and gets the newest value (section 6.5.2). [TEST PONDLIGHT]
- A late callback also gets the old value. [TEST] Test OPS-1 is a native game of 16 pages in a workspace (dev435256, UI Builder 30.1.12, desktop Chrome, 2026-12-24). Its probe read `api.state` in timer callbacks after a write. The value was old in 720 of 720 callbacks. The function form of `api.setState` got the current value each time. So a timer or a clock must use the function form (section 6.5.2).
- A script must not change a nested value of a state object in place. The docs say that the platform does not support this. [DOC]
- Two reports show what happens then. A script changed an object from `api.state` in place and set the same object again. The bound components did not render again. A copy of the object did work. [COMM] ([blog of a practitioner](https://reecepoulsen.hashnode.dev/managing-objects-in-state), 2024) The same held for a whole data visualization configuration in state, with its `datasource`, `metric` and `groupBy` arrays. [COMM] ([Stack Overflow question 73289456](https://stackoverflow.com/questions/73289456)) So copy the object first, change the copy, and set the copy.
- Test UIBW-19 confirmed the reports on UI Builder 30.1.12, at run time. [TEST] The page had a state `obj` with the initial value `{"n":0}` and a Heading bound to `@state.obj.n`. Three facts came out.
    1. `api.state.obj` is the live object, not a copy. It is not frozen (`Object.isFrozen` is false). A change in place changes the stored state.
    2. `api.setState('obj', sameObject)` gives no new render. The value is not lost. The next render for any other reason shows it.
    3. A new object renders at once: `api.setState('obj', {...api.state.obj, n: api.state.obj.n + 1})`.
- Point 1 of UIBW-19 and test OPS-1 fit together: a running script keeps the state object from its start. A change in place is a change of that object. A later write puts a new object in the state, and the old script does not see it. That is our reading of the two tests.
- A test of this must change one state only. In a first run the script also set a second state. That other change made the render, and the fault did not show. [TEST]
- **Rule for a generator:** a generated script sets a new object or a new array (`{...old}`, `[...old]`). It never sets the changed old one.
- One speaker says the docs describe a synchronous way to set state. The speaker could not make it work. The notes do not name the API. [VID Pp3uUdTHtQ0 31:20] [UNSURE]
- One JSON parameter and many simple parameters both work. Separate parameters avoid long paths in bindings. [VID cXkMWtMmHL8 28:39]
- To give a field a default value, set the initial value of a parameter. Then bind the field value to that parameter. [VID Pp3uUdTHtQ0 38:49]
- Several components can bind to one parameter. Test UIBT-134 bound an Input, a Stylized text and a Heading to one client state parameter. The page loads, and all three follow the parameter. [TEST] One stream had reported otherwise: with an Input and a Stylized text on one parameter, its runtime page did not load. The speaker did not find the cause. [VID xEb6-E0Xk1w 56:58] The video may show another fault or an older version.
- No event fires when a client state parameter changes, as far as one speaker could find. [VID Pp3uUdTHtQ0 32:54]
- The name in a script must match the parameter name exactly. A wrong name gave `NaN` in bound values. [VID T4s4rCz5iVw 51:45]
- A rename of a parameter did not update existing bindings. [VID BGqsCO4YC9M 20:06]
- The builder removed an underscore that a speaker typed in a name. [VID EkVXnbJxhko 24:52] Other videos and platform pages do use names with an underscore, such as `short_description`. [VID qG32iNGKDg8 0:49] The sources disagree. [UNSURE]
- Client state stays in place between two openings of a modal. Reset the values when the modal closes. [VID foQ2zFjDTQI 33:20]
- Client state also stays while the user is on another page of the workspace, and timers go on (test OPS-1, section 6.9.2). [TEST]
- Tabs in one page share the page state. A parameter can carry an old value from one tab to the next. [VID 2EV9klT590g 19:26]
- The item of a repeater does not reach a modal. Copy the item values into client state on the click event. Then bind the modal to that state. [VID cXkMWtMmHL8 23:49]
- One stream could not set a Boolean parameter to false with the no-code handler. The speaker suspected a string value against a Boolean type. [VID 0e8Xkr5okbM 48:35] [UNSURE]
- The List component has a property named "Refresh requested". A client script sets a JSON parameter to `{ timestamp: Date.now() }`. The list is bound to it and refreshes. [VID 9Kldo72QG4I 16:48] [VID bv0gbgIizDc 28:27]

An exported copy of the platform List page shows the stored form of this pattern. The property key is `refreshRequested`. The parameter `listRefresh` starts as an empty object. The script adds a second key, `background`. [GH]

```json
"refreshRequested": {"binding": {"address": ["listRefresh"]}, "type": "STATE_BINDING"}
```

```js
api.setState('listRefresh', { timestamp: Date.now(), background: true });
```
[GH] (client script "Refresh List", copied from the platform List page)

**A chart reads its data again when its query changes.** [TEST] In test PV110-T13 (a small game from prompt v1.10, 2026-12-24, section 6.4) the `filterQuery` of a chart is bound to a client state `chart_query`. The state starts as `playerISNOTEMPTY^sys_id!=0`. To refresh, the script changes a part of the query that is always true:

```js
api.setState('chart_query', ({ currentValue }) =>
  'playerISNOTEMPTY^sys_id!=' + (Number(currentValue.split('!=')[1]) + 1));
```

After a new game the bar grew from 1 to 2 with no page reload.

### 6.2.8 State persistence

`sys_ux_macroponent.state_persistence_config` has the type `json`. Its help text is "JSON Object, specifying the configuration of the state persistence". It is empty on all 65 Service Operations Workspace pages sampled. [PDI] The shipped controller "List Controller" is the only row with a filled value (chapter 4, section 4.12.8). [PDI]

Test UIBT-134 wrote the field by hand on a page. [TEST]

```json
[{"name":"counter","delegateToComponent":false,
  "persistTo":{"type":"JSON_LITERAL","value":"URL"},"stateMapping":"counter"}]
```

- `name` is the client state parameter. With `persistTo` = `URL`, each change of the parameter rewrites the address.
- The address gets the URL parameter `__state__`: `/now/<path>/<route>/params/__state__/b64~<base64>`.
- The base64 text is JSON, keyed by the screen: `{"<sys_ux_screen sys_id>":{"_":{"counter":1,"word":"wx"}}}`.
- A load of that URL restores the listed parameters. A parameter with no entry starts again.
- A plain URL parameter of the same name does not set the state.
- `delegateToComponent` made no difference on a page. `stateMapping` was always equal to `name`. [UNSURE]

The platform event `sn_uxf.MACROPONENT_PERSISTED_STATE_ON_EXTERNAL_CHANGE` exists. Its payload fields are `updates`, `previousEncodedPersistedState`, `encodedPersistedState` and `flagForBatchUpdates`. [PDI]

## 6.3 Client scripts: `sys_ux_client_script`

### 6.3.1 What a client script is

A client script is a JavaScript function that belongs to one page. The docs also call it a page script. [DOC] It runs in the browser when an event handler calls it. It does nothing until an author maps an event to it. [VID q3kf0-f7wsY 2:40]

A client script is not a classic client script from `sys_script_client`. It is a record of the UX Framework. [VID QZaDPqlX6mw 31:42]

There are two kinds:

- A **handler script** runs when an event fires. `sys_ux_client_script.type` is `default`.
- A **transform script** returns the value of one component property. `sys_ux_client_script.type` is `transform`. UI Builder shows it as a scripted property value.

**Nothing may stand outside the function.** [TEST] In the prompt v1.1 rerun of test T4 (2026-11-29, dev435256, UI Builder 30.1.12), three handler scripts began with a helper function `function note(...) {...}` and then `function handler(...) {...}`. Each script did nothing when its event fired: no message, no state change, no data call and no console error. The next target of the same event mapping still ran, so the modal closed as if all was well. With the helper moved inside `handler`, the same three scripts worked. So the `script` field holds one `handler` function, with comments before it at most; helpers go inside it or into a client script include. The detail is in `tests/prompt-v1.1/T4/C/result.md`.

### 6.3.2 Fields

The table `sys_ux_client_script` has the label "UX Client Script". Its parent is `sys_metadata`. The instance holds 12,258 rows in 103 scopes. [PDI]

| Field | Label | Type | Default | What it holds | Example |
|---|---|---|---|---|---|
| `name` | Name | string(255), mandatory | | Script name | `generatePlaybookItems`, `alert_1/content` |
| `script` | Script | script_client | `function script({api, event}) {  }` | The function source | see below |
| `type` | Type | string(40) | `default` | `default` (Default) or `transform` (Transform) | `transform` |
| `target` | Target | string(40) | `macroponent` | `macroponent`, `preset` or `controller_preset` | `macroponent` |
| `macroponent` | Macroponent | reference to `sys_ux_macroponent` | | The page that owns the script | `9fda9c28ffd432101b11ffffffffff92` |
| `preset` | Preset | reference to `sys_ux_component_preset` | | Owner when `target=preset` | `a41afa67e42b9d30cff2bc8170b6eb5c` |
| `controller_preset` | Controller Preset | reference to `sys_ux_controller_preset` | | Owner when `target=controller_preset` | empty in all rows |
| `includes` | Client Script Include Dependencies | glide_list of `sys_ux_client_script_include` | | Includes this script imports | `c1568f8f971aa1107720f0571153af8f` |
| `script_api_version` | API version | string(40), mandatory | `javascript:gs.getProperty('com.glide.uxf.script_api_version', '2.0.0')` | Scripting API version | `2.0.0` |
| `required_translations` | Required translations | json_translations | | Messages the script translates | `[{"code":"","message":"{0} out of 5","comment":""}]` |

[PDI]

Value counts over all 12,258 rows: [PDI]

| Field | Value | Rows |
|---|---|---|
| `type` | `default` | 6,391 |
| `type` | `transform` | 5,403 |
| `type` | empty | 464 |
| `target` | `macroponent` | 10,435 |
| `target` | empty | 1,813 |
| `target` | `preset` | 10 |
| `target` | `controller_preset` | 0 |
| `script_api_version` | `2.0.0` | 12,195 |
| `script_api_version` | `1.0.0` | 46 |
| `script_api_version` | empty | 17 |
| `macroponent` | filled | 12,249 |
| `includes` | filled | 1,600 |

A client script belongs to one page. Two pages cannot share one script record. Shared code goes into a client script include. [PDI]

Script names must be unique only inside one page. [VID PwZLd2phUZQ 25:39]

An empty `type` behaves like `default`. All 38 Share rows with an empty `type` hold a `handler` function. They come from pages copied from older platform pages. [SHARE] Test UIBT-134 proved the behaviour: a script with a really empty `type` runs. [TEST] A Table API POST cannot store the empty value. It stores `default`, the dictionary default. A PATCH can set the field to empty. [TEST]

### 6.3.3 The handler script

UI Builder writes this body for a new handler script:

```js
/**
* @param {params} params
* @param {api} params.api
* @param {any} params.event
* @param {any} params.imports
* @param {ApiHelpers} params.helpers
*/
function handler({api, event, helpers, imports}) {

}
```
[DOC] [PDI]

The function receives one object. The script destructures it into four parts:

| Argument | What it holds |
|---|---|
| `api` | Page state, page data, page context and the event emitter |
| `event` | The event that started the script, with its payload |
| `helpers` | Utility functions: navigation, modals, timers, translation, HTTP |
| `imports` | The client script includes that the script lists in `includes` |

A handler script does not need to return a value. It can be an `async` function. [DOC]

Real handler script from the scope `sn_sow_record`, named "(OnClick) History button":

```js
async function handler({ api, event, helpers, imports }) {
    api.setState('tab', 'History');
    api.setState('remedialData', {});
    api.setState("loadingText", await helpers.translate("Fetching playbooks"));
    if (api.state.isRemedialActionInstalled)
        api.data.sow_remedial_action_playbook_content.refresh();
    if (api.state.isLeapInstalled){
        api.setState("leapAction", 'fetchPlaybooks');
        api.data.sow_leap_playbook_content.execute({
            parent_record_id: api.context.props.parentSysId,
            user_language: api.context.session.user.language,
            action: 'fetchPlaybooks'
        });
    }
    api.setState('historyFrames', []);
}
```
[PDI]

### 6.3.4 The transform script

UI Builder writes this body for a scripted property value:

```js
/**
  * @param {params} params
  * @param {api} params.api
  * @param {TransformApiHelpers} params.helpers
  */
function evaluateProperty({api, helpers}) {
	return 'none';
}
```
[SHARE]

The function returns the value of the property. Each transform row belongs to one property of one component node. [SHARE]

The `name` of a transform row follows a pattern:

| Pattern | Example | Seen in |
|---|---|---|
| `<elementId>/<property>` | `alert_1/content`, `stylized_text_3/text`, `select_1/items` | newer files [PDI] [SHARE] |
| `<elementId>/<queryId>/<property>` | `stylized_text_1/now_default/text` | a page with breakpoints [GH] |
| `<elementId>_<property>` | `breadcrumbs_1_items`, `contact_card_1_avatarSrc` | older files [PDI] [SHARE] |
| `<elementId>___isHidden__` | `ace_content_block_6___isHidden__`, `loader_2___isHidden__` | visibility scripts [PDI] |
| `<elementId>/isHidden` | `workspace_profile_link/isHidden`, `viewport_zph/isHidden` | visibility scripts [PDI] |
| `<elementId>/NODE__isHidden` | `text_link_1/NODE__isHidden` | visibility scripts [PDI] |
| builder default | `New client transform script 7` | [PDI] |

The three-part name comes from one GitLab export. A breakpoint is a page width at which the layout changes. The middle part is the id of the breakpoint query. `now_default` is the id for the default case, with no breakpoint. The row has `type=transform`, `target=macroponent` and `script_api_version=2.0.0`. [GH] Chapter 7 (section 7.6) covers breakpoints. No test shows when the builder writes the three-part name. [UNSURE]

Real transform scripts:

```js
// name: alert_1/content, scope sn_po
function evaluateProperty({api, helpers}) {
  const value = Number(api.state.findingConfigurationMap?.minRepetitions?.value);
  if (value < 1)
    return helpers.translateSync('This value cannot be less than 1');
  …
}
```
[PDI]

```js
// name: select_1/items, scope sn_sow_record
function evaluateProperty({ api, helpers }) {
    let wrapUpCodes = api.data.wrap_up.allowedWrapUpCodes;
    wrapUpCodes = wrapUpCodes.map((item) => {
        return { ...item, id: item.id + item.label };
    });
    return wrapUpCodes;
}
```
[PDI]

```js
// name: ace_content_block_6___isHidden__, scope sn_ace, target preset
return api.item.value && api.item.value.colSize != '6';
```
[PDI]

In a transform script the `api` object is read-only. [DOC]

### 6.3.5 Function signatures in use

The instance shows these signatures: [PDI]

| Signature | Scripts | Use |
|---|---|---|
| `{api, event, helpers, imports}` | 6,250 | handler |
| `{api, helpers}` | 4,917 | transform (`evaluateProperty`) |
| `{api, event}` | 459 | handler, and the table default `function script({api, event})` |
| `{api}` | 258 | transform |
| `{api, event, imports}` | 121 | handler |
| `{api, helpers, event, imports}` | 85 | handler |
| `{api, event, imports, helpers}` | 63 | handler |
| `{api, event, helpers}` | 39 | handler |

The order of the names does not matter, because the script destructures one object. A script can also destructure deeper. Six scripts use `{api, event: {payload: {name, value}}, helpers, imports}`. [PDI]

Function names in use:

| Function name | Where |
|---|---|
| `handler` | handler script records [PDI] [GH] [SHARE] |
| `evaluateProperty` | transform script records and inline property scripts [PDI] [GH] |
| `evaluateEvent` | inline payload scripts inside an event mapping target [GH] [SHARE] |
| `script` | the dictionary default, and some platform rows such as "Copy url clicked" [PDI] |

### 6.3.6 How a page refers to a client script

A page refers to a handler script from an event mapping target:

```json
{"type":"CLIENT_SCRIPT",
 "clientScript":{"payload":{"type":"JSON_LITERAL","value":{}},"sysId":"b313e2239735311055cbb8d0f053af28"},
 "targetId":"clntffddiitwaaccfcddbbzhhzvzkmiy"}
```
[GH]

`clientScript.sysId` is the `sys_ux_client_script.sys_id`. Older rows hold only `{"sysId": …}`. Newer rows add `payload`. In the Share files, 75 targets have the short form and 19 have the long form. [SHARE]

A page refers to a transform script from a property value:

```json
{"script":{"apiVersion":"2.0.0","controllerElementId":null,"inlineScript":null,
           "scriptSysId":"9c7539a8c3a6a2100c8e9d777d0131a2","target":null},
 "type":"CLIENT_TRANSFORM_SCRIPT"}
```
[SHARE]

`script.scriptSysId` is the `sys_ux_client_script.sys_id` of a row with `type=transform`. [SHARE] An older form has three keys in `script`: `apiVersion`, `inlineScript` and `scriptSysId`. [GH] Test B1-13: UI Builder 30.1.12 writes the five-key form for a property script, and it inserts the row at Save. [TEST]

### 6.3.7 Inline scripts

A property value can also hold the script text itself. Then no `sys_ux_client_script` row exists.

```json
{"type":"CLIENT_TRANSFORM_SCRIPT",
 "script":{"apiVersion":"1.0.0",
   "inlineScript":"function evaluateProperty({\n    api\n}) {\n    return api.state.flagArticleContent && api.state.flagArticleContent.length > 0 ? false : true;\n}",
   "scriptSysId":null}}
```
[GH]

In the GitHub apps, 63 `CLIENT_TRANSFORM_SCRIPT` values refer to a record and 19 are inline. Of the 19 inline values, 10 have `apiVersion` `2.0.0` and 9 have `1.0.0`. [GH]

The payload of an event target can be an inline script too. The function is named `evaluateEvent`. It returns the payload object. Section 6.10.5 shows it.

Test B1-13 found when the builder writes each form. [TEST] A script on a component property gets `scriptSysId` and a row. A script on a handler payload gets `inlineScript` and no row. Section 6.11.13 gives the rules.

### 6.3.8 Translations in scripts

`sys_ux_client_script.required_translations` lists the messages that the script translates. Each entry has three keys: `code`, `message` and `comment`. [GH] [SHARE]

```json
[{"code":"","message":"{0} out of 5","comment":""}]
```
[GH]

Share files store `"code":null` in the same place. [SHARE]

### 6.3.9 Rules for script code

- Client scripts accept modern JavaScript: `const`, `let`, arrow functions, template literals and destructuring. [VID bv0gbgIizDc 26:40] [VID o_B8bIiOTOU 51:11]
- The code runs in a sandbox. It cannot change the page DOM. DOM means Document Object Model, the browser's tree of page elements. [VID m8g-rq7ycQs 12:54] [VID bv0gbgIizDc 51:45]
- Timers must go through `helpers.timing`. [DOC] A bare `setTimeout` does not exist in a script (next point).
- A script can use `Date`, `Math`, `JSON`, `Promise` and `console`. It has no `window`, `document`, `globalThis`, `fetch`, `crypto`, `performance` or bare `setTimeout`. This comes from a read of the runtime code and a run of that code outside the browser (test OPS-1). [PDI]
- A script that reads a missing path can fail with no log. [VID O4mu-BL92Yo 44:38]
- Speakers advise small scripts. A script should set client state and shape data. Validation belongs on the server. [VID lM-swfp8pN8 37:33]
- One speaker advises against an external JavaScript library in a client script. The speaker names three options: a client script include, a scriptlet data resource or a custom component. [VID jFENqplU9bE 26:49]
- One community pattern uses a single handler script for a whole screen. Every event of the screen calls the script. The script branches on `event.name` and `event.elementId`. [VID SfudBJygD7g 8:58]
- One script can validate several Input fields. Each field's identifier equals the name of its client state parameter. The script reads `name`, `value` and `fieldValue` from `event.payload`. [VID Pp3uUdTHtQ0 22:24]

### 6.3.10 Steps in UI Builder

1. Open the client script panel at the bottom left of the editor. [VID x08tAVE3SbQ 4:28]
2. Select **+** or **Add** and enter a name. The builder writes the `handler` function. [VID P_y1r0GncR4 20:30]
3. Write the code in the Now Code Editor.
4. To use an include, pick it in the script editor and select **Add**. Without Add, the include is not usable. [VID KaB-zywNRTo 4:57]
5. Select a component, open the **Events** tab, add a handler and pick the script. [VID q08xLu2z-Qc 0:20]

![The "Edit client script" dialog in UI Builder. The tab "Client script includes" is open with the field "Add a client script include".](../images/req-ch06-01.jpg)

The handler picker lists page scripts only after one script exists on the page. Older releases name the group "Scripts". Newer releases name it "Execute client script". [VID ELScILWb-LA 6:28] [VID PwZLd2phUZQ 17:46] The instance shows the handler as "Execute - Client script" with the script name under it. [PDI]

The Now Code Editor offers code formatting (Shift+Alt+F), a syntax check, suggestions (Control+Space), a command palette (F1) and a diff view. It has the macros `for`, `method`, `info`, `doc`, `vargror` and `vargr`. [DOC]

Editor quirks from videos:

- Autocomplete does not know payload keys until the script is attached to an event. [VID x08tAVE3SbQ 4:47]
- Autocomplete can miss a data resource added in the same session. A reload of UI Builder fixes it. [VID bv0gbgIizDc 47:18]
- Autocomplete did not offer `execute` after `api.data.create_record_1`, but the call worked. [VID ak2cGXClaJ0 27:42]
- The preview tab does not reload scripts. Save the page, then refresh the preview. [VID pY4Cbk0N2Yk 5:40]
- A client script shows all events that call it (stated for the Tokyo release by the speaker). [VID cGrj_NuyAX0 25:24]
- A store release for Yokohama adds a Now Assist summary of client scripts. The same video names event configuration by Now Assist. [VID m8g-rq7ycQs 23:09]
- In the Quebec release the client script editor had no Save button. It saved when the author clicked outside it. [VID O4mu-BL92Yo 51:18]

### 6.3.11 Client scripts in a copied page template

An author can create a page from a template with the option "Copy contents of the page - fully customizable". One exported app shows what the copy does to scripts. The app copied the List template and the Standard record template. [GH]

- The copy has 12 `sys_ux_client_script` rows. The author wrote none of them. 11 belong to the list page and 1 to the record page.
- Each copied script gets a new sys_id. Its `macroponent` field points at the copied page.
- The builder changes the references inside the copied page to the new sys_ids. This holds for `eventMappings[].targets[].clientScript.sysId`, for `internal_event_mappings` and for `script.scriptSysId` of a `CLIENT_TRANSFORM_SCRIPT` value.
- The `includes` field keeps the sys_ids of platform includes. The includes are not part of the app. The scripts call `imports["global.recordRoutesMapping"]` and `imports["sn_record_page.userPreferenceUtils"]`.
- One page mixes API versions. 3 of the 11 list page scripts have `script_api_version=1.0.0`. The other 8 have `2.0.0`.
- One copied name ends with a space: `List CRUD `.

[GH]

On the instance, the include `global.recordRoutesMapping` has the sys_id `58d17acf0b531010a8b1c96237673a68` and `access=public`. [PDI] The choice label "All application scopes" suggests a rule: a scoped app can import a platform include only when its `access` is `public`. Test UIBT-120 shows that this rule is wrong for the user `admin`. [TEST] Three custom scopes imported the platform include `sn_now_list_common.ListControllerUtils`, which is `package_private`. The scopes were `x_906694_tt10`, `x_906694_uibm_a` and Global. Each script got a function (`typeof function`). The test also imported a `package_private` include across two `x_` scopes, into Global, and from a named global application. Nothing was refused at import or at run time. [TEST] Test UIBT-200 opened the cross-scope pages as a user with `canvas_user` and no `admin` role. [TEST] The pages opened, and their data brokers ran, also the `private` one. The buttons that call the includes were not clicked. So the include import itself is not proven for that user. [UNSURE] Chapter 14, section 14.12.3, has the table.

A copied script is not always correct. The platform script "Deep linking workspace configuration" calls `api.emit("CONTENT_ITEMS_SELECTED", { table, sysId, options, items: … })`. The function does not define `table`, `sysId` or `options`. The script returns early unless the user has the role `admin` or `workspace_admin`. [GH] Do not use this script as a model.

## 6.4 The `event` argument

The `event` argument describes the event that started the script.

| Member | What it holds | Evidence |
|---|---|---|
| `event.payload` | The data of the event | [DOC] |
| `event.elementId` | The id of the component that fired the event, for example `dropdown_1` | [PDI] [VID Y8gfGxmj-zM 121:20] |
| `event.name` | The event name, for example `RECORD#OPEN_MODAL` | [PDI] |
| `event.context` | Extra context. In a repeater it holds the item at `event.context.item`, and the values of the item at `event.context.item.value` | [VID Y8gfGxmj-zM 254:52] [TEST] OPS-1 |

The docs name `console.log(event.payload)` as the way to find the payload of an event. [DOC]

A real script reads the element id to share one script between two buttons:

```js
function handler({api, event, helpers, imports}) {
  let url;
  switch(event.elementId){
      case "email_button":
        url = api.state.userDetails.emailDeepLink;
        break;
      case "teams_button":
        url = api.state.userDetails.teamsDeepLink;
        break;
  }
    api.emit("NAV_ITEM_SELECTED", { "external": { "url": url } });
}
```
[PDI]

A real script reads the event name to serve two events:

```js
function handler({ api, event, imports, helpers }) {
    const { name, payload: { route, fields, params, size = 'md' }} = event;
    if (name === 'RECORD#CLOSE_MODAL')
        helpers.modal.close();
    else if (name === 'RECORD#OPEN_MODAL') {
        if (!route)
            return;
        api.setState('bare', true);
        api.setState('displayOptions', { size: size });
        api.setState('contents', { route: route, fields: fields, params: params });
    }
}
```
[PDI]

In a handler script inside a repeater, the item is at `event.context.item`, not at `api.item`. Its values are at `event.context.item.value`. One video reads `event.context.item.value.sys_id.value`. [VID Y8gfGxmj-zM 254:52] Test OPS-1 read the item this way on each press of a run with 171 presses. [TEST]

`event.elementId` is the node that has the handler. It is that node also when the user presses a child of a card (test OPS-1). [TEST] So one script can serve many buttons and all items of a repeater. Test PV110-T13 is a small game that a model built with prompt v1.10 as a scoped Fluent app (2026-12-24, `tests/prompt-v1.10/results-T13-T14.md`). One script serves its Start button, its "Play again" button and nine squares: [TEST]

```js
function handler({ api, event, helpers, imports }) {
  const game = imports['x_906694_uibm_k20.lights_game'](api, helpers);
  if (event.elementId === 'start_button') game.start();
  else if (event.elementId === 'play_again') game.playAgain();
  else if (event.elementId === 'square') game.press(event.context.item.value.id); // the square of the Repeater
}
```

## 6.5 The `api` object

The official reference documents `api.context`, `api.state`, `api.setState`, `api.emit` and `api.data`. [DOC] Instance scripts also use `api.item`, `api.elements` and `api.viewports`. [PDI] Section 6.5.8 gives the exact member lists of `api` and `helpers`, as read from the runtime code. [PDI]

Two limits of a client script come from our tests on dev435256. [TEST]

- **A client script has no `window`.** A script that reads `window` fails (tests UIBT-129 and UIBT-134). Use `api` and `helpers`. Section 6.3.9 lists the JavaScript names that do exist.
- **`api.data.<id>` cannot be listed.** `Object.keys(api.data.<id>)` and `JSON.stringify(api.data.<id>)` return nothing. The values come by name only, for example `api.data.<id>.output`. The values below the first level are plain objects (test UIBT-129).

Usage counts over the 12,258 client scripts on the instance: [PDI]

| Member | Scripts |
|---|---|
| `api.setState` | 4,393 |
| `api.context.props` | 2,181 |
| `api.emit` | 2,059 |
| `api.state` (bare) | 665, plus many named reads such as `api.state.isLoading` (55) |
| `api.item.value` | 561 |
| `api.context.session` | 285 |
| `api.data.gform` | 119 |
| `api.context.app` | 87 |
| `api.data.record` | 58 |
| `api.elements.builder_core` | 47 |
| `api.data.controller` | 40 |
| `api.viewports` | 36 |
| `api.data.list_controller` | 35 |

Usage counts over the 224 client scripts in the Share files: handler scripts use `api.setState` 71, `api.data` 48, `api.state` 45, `api.emit` 33 and `api.context` 16. Transform scripts use `api.state` 54, `api.data` 29, `api.item` 29 and `api.context` 12. [SHARE]

### 6.5.1 `api.context`

`api.context` holds read-only values that come from outside the page.

| Path | What it holds | Evidence |
|---|---|---|
| `api.context.props.<name>` | Page properties and URL parameters | [DOC] [PDI] |
| `api.context.session.isLoggedIn` | Boolean | [DOC] |
| `api.context.session.properties.awaEnabled` | From the property `glide.awa.enabled` | [DOC] |
| `api.context.session.properties.forgetMe.value` | From `glide.ui.forgetme` | [DOC] |
| `api.context.session.properties.sessionTimeLeft.value` | From `glide.ui.session_timeleft`, in minutes | [DOC] |
| `api.context.session.properties.sessionTimeout.value` | From `glide.ui.session_timeout`, in minutes | [DOC] |
| `api.context.session.properties.trackingEnabled.value` | From `glide.uxbuilder.tracking.enabled` | [DOC] |
| `api.context.session.user.avatar` | User avatar | [DOC] |
| `api.context.session.user.dateFormat`, `.timeFormat` | User formats | [DOC] |
| `api.context.session.user.domain` | User domain | [DOC] |
| `api.context.session.user.firstName`, `.fullName`, `.initials` | Name parts | [DOC] |
| `api.context.session.user.language` | User language | [DOC] [PDI] |
| `api.context.session.user.preferences` | Array of name and value objects from `sys_user_preference` | [DOC] |
| `api.context.session.user.roles` | User roles. The value is null when the user has no roles | [DOC] |
| `api.context.session.user.sys_id` | User sys_id | [DOC] [PDI] |
| `api.context.session.user.timeZone`, `.timeZoneOffset` | Time zone | [DOC] |
| `api.context.session.user.userName` | Read by 7 platform scripts (read-only case UIBT-145), not by one. Not in the docs. The formula help of UI Builder shows `@context.session.user.userName = "admin"`. Test UIBT-122 saw the key at run time. | [PDI] [TEST] |
| `api.context.deviceInfo`, `api.context.sysprops` | Two more keys of `api.context`. The runtime code builds them (section 6.5.8). Their content is not listed here. | [PDI] [TEST] UIBT-122 |
| `api.context.session.user.isImpersonating`, `.impersonatingUserId`, `.canImpersonate` | Seen at run time as `false`, `null` and `true` for `admin`. The values during impersonation were not read. | [TEST] UIBT-122 [UNSURE] |
| `api.context.app` | Experience-level values, used by 87 scripts. It holds the page properties of the experience plus `appId`. | [PDI] [TEST] UIBT-122 |

Test UIBT-122 read the whole object at run time. [TEST] `api.context` has the keys `props`, `app`, `session`, `deviceInfo` and `sysprops`. `session` has `isLoggedIn`, `user`, `properties` and `userPrefs`. `session.user` has 29 keys. `api.context.props` holds the root values of the screen, such as `label`, `bare` and `scrollable`, and `nowMacroponentSysId`.

Page parameters are at `api.context.props`. They are not at `api.params` or in `imports`. [VID O4mu-BL92Yo 44:38]

```js
function handler({api, event, helpers, imports}) {
    api.setState('commentQuery', 'post=' + api.context.props.sysId);
}
```
[VID O4mu-BL92Yo 44:38] (reconstructed from the video)

The matching bindings are `CONTEXT_BINDING` values with a `category`:

| `category` | Reads | Example |
|---|---|---|
| `props` | page properties and URL parameters | `{"type":"CONTEXT_BINDING","binding":{"address":["sysId"],"category":"props"}}` |
| `session` | session data | `{"type":"CONTEXT_BINDING","binding":{"address":["user","firstName"],"category":"session"}}` |
| `app` | values of the experience | `{"type":"CONTEXT_BINDING","binding":{"address":["view"],"category":"app"}}` |

[GH] [SHARE]

### 6.5.2 `api.state` and `api.setState`

`api.state.<name>` returns the current value of a client state parameter. It is read-only. [DOC]

`api.setState` has two forms: [DOC]

| Form | Meaning |
|---|---|
| `api.setState(String stateParam, Any value)` | Set the parameter to a value |
| `api.setState(String stateParam, Function callbackFn)` | Compute the new value from the current value |

Rules from the docs:

- The page must declare the parameter name.
- The value must match the declared type.
- The callback receives `{currentValue, api}` and returns the new value.
- The callback must not change `currentValue` or `api`.
- The call runs asynchronously. The page may not show the new value at once.
- Use the callback form when the new value depends on the current value.

```js
api.setState('loginParameters', ({currentValue}) => {
  return { ...currentValue, [name]: value };
});
```
[DOC]

**Timers and side effects (tests OPS-1, PV110-T13 and PV110-T14).** [TEST] PV110-T14 is a second small game from prompt v1.10, an update set in Global (same result file as PV110-T13).

- In a timer, use the callback form each time. A read of `api.state` there gives the old value (section 6.2.7).
- One call ran the callback one time. A callback that returns the same value changed nothing (OPS-1).
- **The callback runs at once, before the next line of the script.** [TEST PONDLIGHT] So a script, also a late timer, can read the newest state without a change:

```js
let hand;
api.setState('pond', ({ currentValue }) => { hand = currentValue.hand; return currentValue; });
if (hand !== 'touch') helpers.focus('key_pad');
```

- The callback should only work out the new value. An event, a focus change or a data call belongs in `helpers.timing.setTimeout(fn, 0)`, or after the call. Both small games do this. The end of a game in PV110-T13, shortened:

```js
api.setState('board', ({ currentValue: board }) => {
  if (Date.now() < board.endsAt) return board;
  helpers.timing.setTimeout(() => {
    resultWindow(true);                                    // api.emit, section 6.11.4
    api.data.save_score.execute({ score: String(board.points) });
  }, 0);
  return { ...board, running: false };
});
```

A real platform script uses the callback form with an include:

```js
function handler({api, event, helpers, imports}) {
    const lazyLoadedBlock = event.payload.data.output;
    if (!lazyLoadedBlock || !lazyLoadedBlock.block_id)
        return;

    const { patchLazyBlock } = imports["sn_ace.ACELazyBlocksUtil"]();
    api.setState("contentBlocks", ({ currentValue, api }) => {
        let contentBlocks = [...currentValue] || [];
        patchLazyBlock(contentBlocks, lazyLoadedBlock);
        return JSON.parse(JSON.stringify(contentBlocks)); // TODO
    });
}
```
[PDI]

Plain value forms from platform scripts:

```js
api.setState("stagedContentBlocks", api.data.ace_fetch_content_blocks.output);
api.setState('relatedRecordsDividerPosition', preferences[index].value);
api.setState('displayOptions', { size: size });
```
[PDI]

### 6.5.3 `api.emit`

`api.emit(String eventName, Object payload)` fires an event from a script. [DOC]

Rules from the docs:

- The event must be in the dispatched events list of the page (`sys_ux_macroponent.dispatched_events`). The page ignores an `api.emit` call for an event that is not declared. Test UIBT-110 narrows this rule: it holds for a custom event, and it does not hold for the shell name `NAV_ITEM_SELECTED` (see the end of this section). [TEST]
- Event names use upper snake case in the past tense, such as `ITEM_CHANGED`.
- The payload should be an object. A primitive payload can give inconsistent behaviour.

Platform scripts pass the event name without a scope prefix: [PDI]

```js
api.emit('NAV_ITEM_SELECTED', {
    route: "record",
    targetRoute: "current",
    fields: { table: event.payload.item.data.table, sysId: event.payload.item.data.sysId }
});

api.emit('CONTENT_UPDATED', {
    params: {
        selectedTabIndex: selectedTabIndex,
        query: api.context.props.query,
        views: api.context.props.views,
        extraParams: api.context.props.extraParams
    }
});

api.emit('SCREEN_STATUS_CHANGED', { title: event.payload.title });

api.emit('MACROPONENT_VIEWPORT_LOAD_REQUESTED', {
    viewportElementId: 'viewport_1',
    route: 'ai-worker'
});

api.emit('NOW_UXF_PAGE#ADD_NOTIFICATIONS', {items: notifications});
```
[PDI]

The docs give this pair to close a tab and open another page:

```js
function handler({api}) {
    api.emit('SCREEN_STATUS_CHANGED', {status: 'closed'});
    api.emit('NAV_ITEM_SELECTED', { route: 'dashboard-library', title: 'Dashboard Library' });
}
```
[DOC]

A script can also fire a handled event of the page with `api.emit`. [VID qZfch57NrbY 40:41] Test UIBT-110 confirms it: the script must use the full `event_name`, such as `UIBM_T110PAGE#PING`. The short name `PING` is not handled. [TEST]

**What `api.emit` needs (test UIBT-110).** [TEST]

- `api.emit('NAV_ITEM_SELECTED', payload)` navigates with no event row, no declaration and no mapping. The app shell takes the plain name.
- A custom relay event needs three things: a `sys_ux_event` row, its sys_id in `sys_ux_macroponent.dispatched_events`, and a mapping in `sys_ux_screen.event_mappings`. Without one of them, nothing happens.
- `api.emit` takes the `event_name`. The API name with the scope, such as `global.UIBM_T110_GO`, does nothing.
- `api.emit` never throws. An unknown name fails with no message. So a `try` and `catch` around it finds nothing.
- `api.emit` also works late and from an include. In tests PV110-T13 and PV110-T14 a timer inside an include sent the modal relay of the page, and the window opened (section 6.11.4).

Section 6.12 has the nine cases of the test.

### 6.5.4 `api.data.<data resource id>`

`api.data` holds one member for each data resource on the page. The member name is the `elementId` of the entry in `sys_ux_macroponent.data`. A data resource is one configured use of a data broker on a page (chapter 5). The editor autocompletes the ids. [VID P_y1r0GncR4 43:32]

Generic members: [DOC]

| Member | Meaning |
|---|---|
| `api.data.<id>.<output>` | Output values as plain properties |
| `api.data.<id>.lifecycle.lastFetchSucceeded` | Boolean |
| `api.data.<id>.refresh()` | Run the data resource again. For the types Composite, GraphQL, REST, Scriptlet and Transform. Only when the broker field `mutates_server_data` is false. Asynchronous |
| `api.data.<id>.execute(Object inputValues)` | Run a data resource that changes data. Same types. Only when `mutates_server_data` is true |

Test UIBT-111 confirms the two "only when" rules. [TEST] `refresh()` on a look-up or a read transform runs it again and fires `DATA_FETCH_INITIATED` and `DATA_FETCH_SUCCEEDED`. `execute()` on a mutating transform runs it and fires `DATA_OP_SUCCEEDED`. `EXECUTE` on a read transform does nothing, and `REFRESH` on a mutating transform in `EXPLICIT` mode does nothing. Neither shows an error. After `execute()`, the result is in `event.payload.data.output` of the `DATA_OP_SUCCEEDED` event. It is not in `api.data.<id>.output` (chapter 5, section 5.8.3).

`execute()` also works from a timer and from an include. In test PV110-T13 the timer that ends the game called `api.data.save_score.execute({ score })`. The server saved one row for each game. [TEST]

Output shapes seen in scripts:

| Expression | Source |
|---|---|
| `api.data.look_up_records_1.results` | Look up records, an array [VID P_y1r0GncR4 43:32] |
| `api.data.sys_user_lookup.results`, rows with `row._row_data.uniqueValue` and `row.name.displayValue` | [DOC] |
| `api.data.look_up_notes.results[0].sys_id.value` | [VID bv0gbgIizDc 46:30] |
| `api.data.look_up_user_preferences.result` | Look up one record [PDI] |
| `api.data.ace_fetch_content_blocks.output` | Transform data resource [PDI] |
| `api.data.evam_popular_articles.compositeDataViews` | Entity View Action Mapper (EVAM) data resource [GH] |
| `api.data.record.form.fields.manager.value` | Record controller [PDI] |
| `api.data.gform.nowRecordFormBlob` | Form data resource [PDI] |

Real calls:

```js
api.data.look_up_emergency_call.refresh();

api.data.create_record_1.execute({ table, templateFields: fields, useSetDisplayValue: '' });

api.data.sow_leap_playbook_content.execute({
    parent_record_id: api.context.props.parentSysId,
    user_language: api.context.session.user.language,
    action: 'fetchPlaybooks'
});
```
[GH] [SHARE] [PDI]

A controller also appears under `api.data`. A controller is a reusable bundle of data and logic that a page adds like a data resource (chapter 8). In the page `data` array its entry has `definition.type = "CONTROLLER"`. Scripts read it as `api.data.<id>`, for example `api.data.list_controller` or `api.data.controller`. [PDI]

#### GlideForm-style methods

A data resource based on GlideForm offers form methods. The docs use the id `gform`. [DOC] On the instance, 119 scripts use `api.data.gform`. [PDI]

| Method | Payload |
|---|---|
| `addErrorMessage`, `addInfoMessage`, `addWarningMessage` | `{message}` |
| `clearMessage()` | none. It removes all messages |
| `addOption` | `{fieldName, choiceLabel, choiceValue, choiceIndex?}` |
| `removeOption` | `{fieldName, choiceValue}` |
| `clearOptions` | `{fieldName}` |
| `executeUiAction` | `{actionSysId}`, a `sys_ui_action` sys_id |
| `showFieldMessage` | `{fieldName, message, type?}`. `type` is `error`, `info` (default) or `warning` |
| `hideFieldMessage` | `{fieldName, clearAll?}` |
| `showRelatedList`, `hideRelatedList` | `{listTableName}`, for example `'incident.parent_incident'` |
| `showRelatedLists()`, `hideRelatedLists()` | none |
| `reload()` | none. Same table and sys_id |
| `save()` | none. It uses the Save UI action |
| `submit` | `{submitActionName}`, for example `'sysverb_ws_save'` |
| `setMandatory` | `{fieldName, mandatory}` |
| `setReadOnly` | `{fieldName, readonly}` |
| `setValue` | `{fieldName, value, displayValue?}`. It changes the form only and does not save |
| `setVisible` | `{fieldName, visibility}` |

[DOC]

The same operations appear as `operationName` values in `DATABROKER_OP` targets: `SAVE`, `SET_MANDATORY`, `SET_VALUE` and `ADD_WARNING_MESSAGE` on the form data broker `dc6e87a5232200100e4bc50947bf654b`. [GH] [SHARE]

### 6.5.5 `api.item`

`api.item` is the current item of a repeater. Transform scripts use it. On the instance, 561 scripts read `api.item.value`. [PDI]

```js
return api.item.value && api.item.value.colSize != '6';
```
[PDI]

The matching binding is `REPEATER_ITEM_BINDING`. Its `category` is `value` for the item or `index` for the position. [SHARE]

`api.item` is not in the official reference that the notes cover. The runtime code shows that it is a real member (read-only case UIBT-145). [PDI] The runtime sets it for inline (transform) scripts only, and only when the node is inside a repeater. The `api` of a client script has no `item`. There the repeater item is in `event.context.item`, with its values in `event.context.item.value`. [PDI] [TEST] OPS-1 The script editor offers `api.item` when the node is in a repeater. [PDI]

### 6.5.6 `api.elements`

`api.elements.<elementId>` reads a value from another element of the page. On the instance, 47 scripts use `api.elements.builder_core`. [PDI]

```js
function evaluateProperty({api, helpers}) {
	return api.elements.builder_core.dataBrokerData;
}
```
[PDI]

The matching binding type is `ELEMENT_BINDING`. It occurs once in the GitHub apps and never in the Share files. [GH] [SHARE] `api.elements` is not in the official reference that the notes cover. The runtime code shows how it works (read-only case UIBT-145). [PDI] `api.elements` is a Proxy. A read of `api.elements.<elementId>.<property>` resolves an `ELEMENT_BINDING` with the address `[elementId, property]`. There is no fixed key list: any element id and any property name gives a lookup. Both script kinds get it. A transform script of a component preset does not: the runtime logs that `api.elements` is not supported there. [PDI]

### 6.5.7 `api.viewports`

`api.viewports` describes the viewports of the page. A viewport is a component that shows a sub page chosen by a route. On the instance, 36 scripts use it. [PDI]

```js
function evaluateProperty({api}) {
  const viewports = api.viewports;

  if (!viewports || !viewports.isRouteInitializationCompleted)
    return 'both';

  // hide the right side panel if there are no active routes.
  return viewports.contextual_sidebar.hasRoutes ? 'both' : 'left';
}
```
[PDI]

The script shows two members: `api.viewports.isRouteInitializationCompleted` and `api.viewports.<viewportElementId>.hasRoutes`. `api.viewports` is not in the official reference that the notes cover. The runtime code gives the full list (read-only case UIBT-145). [PDI] Each viewport element id has three members: `activeRoute`, `routeDefinitions` and `hasRoutes`. The object is read-only. An unknown viewport id gives `{hasRoutes:false}`. Section 6.5.8 has the table. [PDI]

### 6.5.8 The script API, read from the runtime code

The client code of the page runtime is stored on the instance. It is in `sys_ux_lib_asset.content` of the asset `@devsnc/library-uxf/index` (`c2ef75af56be4fd26ce0417b23b2b920`). The typings that the script editor shows are in the asset `@servicenow/sn-builder-core/index` (`2873052f2d9e7fff6fd49c7a06e79f96`). Read-only case UIBT-145 read both with `now-sdk`. [PDI]

A code read shows what the code says. It does not show a run. No script ran in a browser for this section. The code is minified, so the short names below (`Ja`, `Pa`, `za`) are not stable.

The code that builds the two `api` objects:

```js
// client script: function handler({api, event, helpers, imports})
return{helpers:s,api:g()({emit:r,viewports:c},p,l)}   // p = {setState, setStates}; l = Ja(...)
function Ja(...){...return{context:Pa(s,f),elements:h,data:qa(...),state:za(l)}}
function Pa(e,t){return{props:Aa(e,t),app:Na(e),session:ba(e),deviceInfo:Ra(e),sysprops:Ca(e)}}

// inline script: function evaluateProperty({api, helpers})
(s=Ja(!1,t,n,o,[],e,r,i,a),c.viewports=ls(a),H(l)||(c.item=l)),g()({},s,c)
const h=_u(...),m={translateSync(e){...return(0,Nt.t)(e,...o)}};return Eu(e,u,{api:h,event:t,helpers:m})
```
[PDI]

**Table 1: `api` of a client script** (`sys_ux_client_script.type` = `default`, function `handler`). These eight members are the whole list. [PDI]

| Member | What it is |
|---|---|
| `api.emit` | Fires an event (section 6.5.3) |
| `api.viewports` | The viewports of the page (table 4) |
| `api.setState` | Sets one state value (section 6.5.2) |
| `api.setStates` | Sets more than one state value in one call. No call was run. [UNSURE] |
| `api.context` | Read-only outside values (table 3) |
| `api.elements` | A Proxy that reads a property of another element (section 6.5.6) |
| `api.data` | The data resources of the page (section 6.5.4) |
| `api.state` | A read-only Proxy around the state (see below) |

There is no `api.item` in a client script. The repeater item of a handler is in `event.context.item`, with its values in `event.context.item.value` (section 6.4). [PDI] [TEST] OPS-1

**Table 2: `api` of an inline (transform) script** (`sys_ux_client_script.type` = `transform`, function `evaluateProperty`). [PDI]

| Member | Present |
|---|---|
| `api.context` | always |
| `api.elements` | always, but not in a transform script of a component preset |
| `api.data` | always |
| `api.state` | always |
| `api.viewports` | always |
| `api.item` | only when the node is inside a repeater |
| `api.emit`, `api.setState`, `api.setStates` | never |

**Table 3: `api.context`.** [PDI]

| Key | What it holds |
|---|---|
| `props` | Page properties and URL parameters |
| `app` | Values of the experience |
| `session` | The session object. The runtime passes on what the server sent. So the key list of `session.user` is not in the client code. |
| `deviceInfo` | Device values. Content not read. |
| `sysprops` | System property values. Content not read. |

**Table 4: `api.viewports`.** The whole object is read-only. Both script kinds get it. [PDI]

| Member | Type | What it holds |
|---|---|---|
| `api.viewports.isRouteInitializationCompleted` | boolean | `true` when the routes are ready |
| `api.viewports.<viewportElementId>.activeRoute` | object | `routeType`, `fields`, `optionalParameters` of the route shown now |
| `api.viewports.<viewportElementId>.routeDefinitions` | object | One entry for each route type: `name`, `icon`, `order`, `fields`, `optionalParameters`, `metadata` |
| `api.viewports.<viewportElementId>.hasRoutes` | boolean | `true` when `routeDefinitions` has an entry |
| `api.viewports.<unknown id>` | object | `{hasRoutes:false}` |

**`api.state` is a Proxy.** The code wraps a plain copy of the state. The copy lacks the keys `behaviors` and `properties`. A write to `api.state` does nothing but log a warning: [PDI]

```js
const Xa=["behaviors","properties"];
function za(e){const t=be()(e,Xa);return new Proxy(t,{get:(e,t)=>Reflect.get(e,t),
  set(){console.warn("Use setState for state updates. Operation was ignored.")}})}
```
[PDI]

**Table 5: `helpers` of a client script.** The runtime builds one object with these members. [PDI]

| Member | Signature and effect, as the code states it | In the editor typings |
|---|---|---|
| `helpers.snHttp` | Section 6.6.4 | not checked |
| `helpers.navigate` | `to` has eight arguments (table 7); `setRouteParams` | yes |
| `helpers.modal` | Section 6.6.2 | not checked |
| `helpers.modeless` | Members `open`, `close`, `show`, `minimize`, `dirty`, `select` and more. The chapter lacked this helper. | not checked |
| `helpers.screen` | Section 6.6.3 | not checked |
| `helpers.timing` | Section 6.6.5 | not checked |
| `helpers.focus(elementId, ...args)` | Fires `MACROPONENT_FOCUS_ELEMENT_REQUESTED` with `{elementId, restParams}`. `args` is for a component inside a repeater. | yes |
| `helpers.translate` | Section 6.6.6. Returns a Promise. | not checked |
| `helpers.hasRole(roleName)` | Async. The same as `hasAllRoles([roleName])`. | no |
| `helpers.hasAllRoles(roleNames)` | Async. `true` when the user has every role of the list. | no |
| `helpers.hasAnyRole(roleNames)` | Async. `true` when the user has one role of the list. | no |
| `helpers.getMatchingRoles(roleNames)` | Async. Returns the roles of the list that the user has. An error gives `[]`. | no |
| `helpers.writeText(text)` | Calls `navigator.clipboard.writeText(text)`. Returns a Promise. | yes |
| `helpers.getBaseUrl()` | Returns `window.origin`. | not checked |
| `helpers.copyUrlToClipboard()` | Async. Writes `window.location.href` to the clipboard. | not checked |
| `helpers.getCurrentExperienceUrl()` | Returns the origin plus the site name of the experience, with no fields or parameters. | not checked |

The four role helpers post one GraphQL query to `/api/now/graphql`: `query { now { sessionUser { matchedRoles: getMatchingRoles(roleNames:[…]) } } }`. [PDI]

**`helpers.translateSync` is not a member of this object.** It is not a client script helper. [PDI] On the instance, 11 scripts with `function handler` call `helpers.translateSync`. By this code that call fails there. Nobody ran it. [UNSURE]

**Table 6: `helpers` of an inline (transform) script.** The JSDoc type is `TransformApiHelpers`. It has one member. [PDI]

| Member | Signature |
|---|---|
| `helpers.translateSync` | `translateSync(template: string, ...args: string[]): string` |

**Table 7: the eight arguments of `helpers.navigate.to`.** [PDI]

| Position | Argument | Type in the editor typings | Default in the runtime code |
|---|---|---|---|
| 1 | `route` | string | |
| 2 | `fields` | object | |
| 3 | `params` | object | `{}` |
| 4 | `redirect` | boolean | `false` |
| 5 | `passiveNavigation` | boolean | `false` |
| 6 | `targetRoute` | string | `null` |
| 7 | `external` | object | none |
| 8 | `title` | string | none |

The call fires `NAV_ITEM_SELECTED` with these eight values as top-level keys of the payload. The shell reads `passiveNavigation` at the top level of that payload. Two code places read it: the root behaviour in the asset `sn-canvas-core-addon/30.0.26/index`, and the tab shell in the asset `sn-canvas-chrome/index`. Nothing in the three assets reads `params.passiveNavigation`. [PDI] A click with the meta key or the control key also gives a passive navigation. [PDI] The call was not run with the value in both positions. [UNSURE]

## 6.6 The `helpers` object

The docs say that `helpers` is available only to page scripts. They say it is not available in property value scripts, visibility scripts, event payload scripts or client script includes. [DOC]

The sources disagree on one point. The docs' own `evaluateProperty({ api, helpers })` examples list `helpers`. [DOC] On the instance, 4,917 transform scripts take `{api, helpers}`. Their JSDoc type is `TransformApiHelpers`, and they call `helpers.translateSync`. [PDI] So a transform script gets a smaller `helpers` object. The runtime code and the editor typings confirm it (read-only case UIBT-145). [PDI] `TransformApiHelpers` has one member: `translateSync(template: string, ...args: string[]): string`. [PDI]

One correction follows. `helpers.translateSync` is not a client script helper. The `helpers` object of a client script (function `handler`) has no `translateSync`. [PDI] The count of 1,094 scripts in the table below is mostly transform scripts. 11 scripts with `function handler` also call it. By the code, that call fails there. Nobody ran it. [UNSURE] Section 6.5.8 has the full member lists of both `helpers` objects.

Usage counts over the 12,258 client scripts on the instance: [PDI]

| Member | Scripts | In the official reference |
|---|---|---|
| `helpers.translateSync` | 1,094 | no |
| `helpers.translate` | 996 | yes |
| `helpers.timing.setTimeout` | 349 | yes |
| `helpers.navigate.to` | 296 | yes |
| `helpers.modal.close` | 252 | yes |
| `helpers.modal.open` | 244 | yes |
| `helpers.snHttp` | 122 | yes |
| `helpers.timing.clearInterval` | 57 | yes |
| `helpers.timing.setInterval` | 46 | yes |
| `helpers.screen.updateStatus` | 38 | yes |
| `helpers.timing.clearTimeout` | 23 | yes |
| `helpers.navigate.setRouteParams` | 23 | yes |
| `helpers.writeText` | 9 | no |
| `helpers.getCurrentExperienceUrl` | 4 | no |
| `helpers.hasRole` | 4 | no |
| `helpers.focus` | 4 | no |
| `helpers.copyUrlToClipboard` | 2 | no |

"In the official reference" means the helpers reference page that the notes cover. [DOC]

### 6.6.1 `helpers.navigate`

`helpers.navigate.to(route, fields, params, redirect, passiveNavigation, targetRoute)` opens a page of the experience. [DOC] The runtime code has eight arguments, not six: `to(route, fields, params, redirect, passiveNavigation, targetRoute, external, title)` (read-only case UIBT-145). [PDI] Section 6.5.8, table 7, lists them with their defaults.

| Argument | Meaning |
|---|---|
| `route` | The route name. It must exist in `sys_ux_app_route` |
| `fields` | Object with the required parameters of the route |
| `params` | Object with the optional parameters of the route |
| `redirect` | `true` replaces the last entry of the browser history |
| `passiveNavigation` | `true` loads the page in the background, in an inactive tab |
| `targetRoute` | `'current'` makes a sub-navigation. An object such as a `NAV_ITEM_SELECTED` payload is also accepted |

[DOC]

```js
helpers.navigate.to('record', {
    'table': event.payload.table,
    'sysId': event.payload.sysId
});

helpers.navigate.to('deflection-settings', {}, {"timestamp": Date.now()});

helpers.navigate.to("step", {
    "setupId": api.context.props.setupId,
    "categoryId": categories[currentIndex + 1]._row_data.uniqueValue
});
```
[PDI]

The sources disagree on `passiveNavigation`. The docs give it as the fifth argument. [DOC] One video description puts `passiveNavigation: true` inside the third argument, next to `selectedTabIndex` and `extraParams`. That code is not complete. [VID SAydCzulFzk 1:35] The runtime code agrees with the docs (read-only case UIBT-145). [PDI] The fifth argument becomes the top-level payload key `passiveNavigation`, and the shell reads that key. A value inside the third argument is passed on as a plain parameter. No code reads it there. [PDI] Nobody ran the call with the value in both positions. [UNSURE]

A Text link with a URL built by a script opens the page with a full reload. A navigation handler or `helpers.navigate.to` avoids the reload. [VID WZOMQ0tZxJ0 18:50]

`helpers.navigate.setRouteParams(Object params)` changes the optional parameters in the URL of the current page. [DOC]

- The values must be flat and primitive.
- The keys must be declared optional parameters of the route.
- The URL key takes a dashed form. `selectedTabIndex` becomes `selected-tab-index`.

```js
helpers.navigate.setRouteParams({'params': {'selectedTabIndex': 2}});
```
[DOC]

```js
helpers.navigate.setRouteParams({ params: { 't' : Date.now() } });

helpers.navigate.setRouteParams({'params': {'draftId': sysId, 'replyType': replyType, 'replyId': replyId}});
```
[PDI]

URL examples from the helpers reference: `/record/incident/12345/params/selectedTabIndex/4`, and for a sub-navigation `/record/incident/123/sub/record/problem/567`. [DOC]

### 6.6.2 `helpers.modal`

`helpers.modal.open(String modalId, Object options)` opens a modal of the page. `helpers.modal.close(String modalId)` closes it. [DOC]

The docs describe `modalId` as a selector on the component id, for example `"[component-id$='alert_modal']"`. [DOC] Share scripts use that form: `helpers.modal.open("[component-id$='custom_2']")`. [SHARE] Platform scripts pass the plain element id: [PDI]

```js
helpers.modal.open('create_ace_app_modal', {bare: true});
helpers.modal.open("confirm_and_destroy_1", {});
helpers.modal.close('plugin_type_selection');
helpers.modal.close();
```
[PDI]

Both forms occur in working apps. A call to `helpers.modal.close()` with no argument also occurs. [PDI] [SHARE]

Options from the docs: [DOC]

| Option | Meaning |
|---|---|
| `content` | Modal content |
| `contentFullWidth` | Default `false` |
| `headerLabel` | Header text |
| `size` | `sm` (default), `md`, `lg` or `fullscreen` |

A platform script also passes `bare: true`. [PDI] The docs say that a page can show only one modal at a time. [DOC] The event `sn_canvas_core.MODAL_SELECTED` does not guard this. In test OPS-1 a second such event for a window that was open already put a second window over the first. We did not run the same case with `helpers.modal.open`. [UNSURE] The user had to close both, one by one. [TEST] So a script must know that a window is open before it opens it again. Keep that in client state.

### 6.6.3 `helpers.screen`

`helpers.screen.updateStatus(Object statusObj)` reports the state of the screen to the workspace chrome or the app shell. [DOC]

| Key | Meaning |
|---|---|
| `title` | Tab title |
| `icon` | Tab icon |
| `message` | Message |
| `status` | `inserted`, `deleted`, `saved` or `closed` |
| `isDirty` | The screen has unsaved changes |
| `hasError` | The screen has errors |
| `hasUpdate` | The screen has an update |
| `dirtyModalId` | Modal to show for a dirty screen |
| `screenKey` | Id of the screen |
| `tooltipPreview` | `{ primaryTitle, secondaryContent: {} }` |

[DOC]

```js
async function handler({api, event, helpers, imports}) {
    const translatedTitle = await helpers.translate('BAW:Search results');
    helpers.screen.updateStatus({title: translatedTitle});
}
```
[PDI]

The same keys are the payload of the event `sn_canvas_core.SCREEN_STATUS_CHANGED` (section 6.11.9).

**The name of the tab (test OPS-1).** [TEST] `helpers.screen.updateStatus({ title: 'Runbook', icon: 'change-outline' })` on "Page ready" gives the tab its name. The game sends it at once and again after 100 ms. The source of PV110-T13 has the call too, but its result file does not name the tab. PV110-T14 has no such call. The second call comes from a platform script, because the shell can write its own name a moment later. We did not test the case with one call only. [UNSURE]

**The unsaved mark** has a rule of its own. Section 6.11.9 gives it.

### 6.6.4 `helpers.snHttp`

`helpers.snHttp(String url, Object options)` sends an HTTP request to the instance. It returns a Promise. [DOC]

| Option | Meaning |
|---|---|
| `method` | `GET` (default), `POST`, `PUT`, `PATCH` or `DELETE` |
| `body` | Request body |
| `headers` | Request headers |
| `batch` | Default `true` |

The Promise resolves with `{response}`. It rejects with `{error}`, which has `data`, `message`, `options`, `status` and `statusText`. The docs list one known issue: the response drops objects named `options`. [DOC]

```js
helpers.snHttp(`api/sn_ads_setup/build/setup/${api.context.props.setupId}/plugins/${api.context.props.categoryId}`, {
            method: 'POST',
            batch: false,
            body: body
        })
        .then(({ response }) => {
            api.setState('pluginSetupType', body);
            helpers.modal.close('plugin_type_selection');
        })
        .catch(({ error }) => {
            console.log(error);
        });
```
[PDI]

```js
helpers.snHttp('/api/now/doc/table/schema', {method: 'GET'})
  .then(({response}) => {
      if (response && response.result) { /* build a list, then api.setState */ }
  })
  .catch(({error}) => {
      const message = `Error: ${error.data.error.message}`;
      console.error(message);
  });
```
[PDI] (shortened)

### 6.6.5 `helpers.timing`

| Member | Meaning |
|---|---|
| `helpers.timing.setTimeout(fn, delay)` | Run `fn` once after `delay` milliseconds |
| `helpers.timing.clearTimeout(id)` | Cancel it |
| `helpers.timing.setInterval(fn, delay)` | Run `fn` every `delay` milliseconds |
| `helpers.timing.clearInterval(id)` | Cancel it |

The first argument must be a function. The helper does not accept a string of code. [DOC]

```js
var interval = helpers.timing.setInterval(function() {
    helpers.timing.clearInterval(interval);
    helpers.modal.close('next_category_modal');
    helpers.navigate.to("step", { "setupId": api.context.props.setupId, "categoryId": nextId });
    return;
}, 4000);
```
[PDI] (shortened: `nextId` stands for the original expression)

A page timer can keep the interval id in a client state parameter. A "Page ready" script starts the interval and writes the time to state each second. [VID T4s4rCz5iVw 48:15]

**Measured timers.** [TEST]

- Ten timers of test OPS-1 fired 1 to 3 ms late. Twenty timers were cleared, and none of them fired. The timer id is a number.
- Timers go on while the user is on another page of the workspace (OPS-1). So a page must stop its own clock when the user leaves (section 6.9.2).
- A clock of single timers stays right. In test PV110-T14 each timer aimed at the planned time of the next step, not at "one second from now". The steps were 996 to 1003 ms apart. A second press on Start did not start a second clock.

```js
const left = board.endsAt - Date.now();
const secondsLeft = Math.ceil(left / 1000);
const wait = left - (secondsLeft - 1) * 1000;   // the rest of this second
helpers.timing.setTimeout(() => tick(seq), wait);
```
[TEST] (PV110-T13, shortened)

**A page that moves all the time (test PONDLIGHT).** The game draws seven bodies, their trails, a light and a moon with stock components only: 26 Stylized text layers and one `setState` every 50 ms. It ran at 120 frames a second in desktop Chrome. In one game of 9,681 frames, 99 percent took 17 ms or less, and one took more than 50 ms. [TEST PONDLIGHT] The way it works:

- The script writes 20 times a second. A css `transition` on `transform` that is a little longer than one step (80 ms for 50 ms) fills the time between.
- One timer sets the next one, and each step is one `setState` in its function form:

```js
const tick = () => {
  api.setState('scene', ({ currentValue }) => step(currentValue)); // step() gives the same object when nothing changed
  next = Math.max(next + 50, Date.now() + 4);
  helpers.timing.setTimeout(tick, next - Date.now());
};
```

- Each write builds the node tree of the whole page again and then changes only what is different. So keep the page small. [PDI]
- Keep each list at one length, and each thing at its own place in it. A repeater matches its children by their place. [PDI]
- Never send an empty `css` to a Stylized text. The part is built again when `css` goes from empty to not empty. [PDI]

### 6.6.6 `helpers.translate` and `helpers.translateSync`

`helpers.translate(String message, String tokens)` returns a Promise with the translated text. Tokens fill the places `{0}`, `{1}` and so on. [DOC]

```js
helpers.translate('Text {0} {1}', 'to', 'translate')
```
[DOC]

```js
var text = await helpers.translate(
    "This will remove the quick link '{0}'. This action can't be undone.",
    api.state.currentEditableItemDisplayText);
api.setState('deleteLinkModalText', text);
```
[PDI]

`helpers.translateSync(message, token)` returns the text at once. Transform scripts use it, because `evaluateProperty` must return a value. [PDI] [GH] Only a transform script has it. The `helpers` object of a client script has no `translateSync` (section 6.5.8). [PDI]

```js
model.detailValueTwo = helpers.translateSync("{0} out of 5", model.model.rating);
```
[GH]

A script that calls `translateSync` lists the message in `sys_ux_client_script.required_translations`. [GH]

### 6.6.7 Helpers seen only on the instance

These members occur in platform scripts. The official reference that the notes cover does not list them. Read-only case UIBT-145 read their code and their typings. [PDI] That case ran no call. Test OPS-1 later ran `helpers.focus`, and it works (section 6.11.8). [TEST]

| Member | Use seen | Contract, as the code states it |
|---|---|---|
| `helpers.writeText(text)` | Copies text to the clipboard. Called with `await` | Calls `navigator.clipboard.writeText(text)`. Returns a Promise. |
| `helpers.copyUrlToClipboard()` | Copies the page URL. Called with `await` | Async. Writes `window.location.href`. |
| `helpers.getCurrentExperienceUrl()` | Returns the URL of the experience. A script tests `url.indexOf('now/sgw')` | The origin plus the site name, with no fields or parameters. |
| `helpers.hasRole(roleName)` | Called with `await`. Used in an `if` test | Async. The same as `hasAllRoles([roleName])`. An error gives `false`. |
| `helpers.focus(elementId, ...args)` | Moves focus to an element of the page | Fires `MACROPONENT_FOCUS_ELEMENT_REQUESTED`. `args` is for a component in a repeater. |

The list lacked five members that the runtime object also has: [PDI]

| Member | Contract, as the code states it |
|---|---|
| `helpers.getBaseUrl()` | Returns `window.origin`. |
| `helpers.hasAllRoles(roleNames)` | Async. `true` when the user has every role. |
| `helpers.hasAnyRole(roleNames)` | Async. `true` when the user has one of the roles. |
| `helpers.getMatchingRoles(roleNames)` | Async. Returns the matching roles. An error gives `[]`. |
| `helpers.modeless` | An object with `open`, `close`, `show`, `minimize`, `dirty`, `select` and more. |

The role helpers are not in the editor typings: `ApiHelpers` has no `hasRole`. [PDI]

[PDI]

```js
async function handler({api, event, helpers, imports}) {
    if (await helpers.hasRole("sn_sow_srm.srm_admin"))
        return false;
    …
}
```
[PDI]

```js
function handler({api, event, helpers, imports}) {
    helpers.timing.setTimeout(() => {
        helpers.focus('card_base_container_2');
    }, 0);
}
```
[PDI]

```js
function handler({api, event, helpers, imports}) {
    var url = helpers.getCurrentExperienceUrl();
    if (url.indexOf('now/sgw') > -1) {
        api.setState('workspace', 'sgw');
    } else {
        api.setState('workspace', 'cmdbws');
    }
}
```
[PDI]

## 6.7 Client script includes: `sys_ux_client_script_include`

### 6.7.1 What an include is

A client script include is a reusable block of client code. A client script imports it. It is not a server Script Include. It works only in UI Builder client scripts. [VID KaB-zywNRTo 3:30] [VID jFENqplU9bE 26:49]

The official docs say little about includes. They say that the script editor can add a "Script include" and that it shows up in the `imports` parameter. [DOC]

### 6.7.2 Fields

The table `sys_ux_client_script_include` has the label "UX Client Script Include". Its parent is `sys_metadata`. The instance holds 216 rows in 41 scopes. [PDI]

| Field | Label | Type | Default | What it holds | Example |
|---|---|---|---|---|---|
| `name` | Name | string(255), mandatory | | Include name | `mergePARFilters` |
| `api_name` | API Name | string(273), calculated (`sys_dictionary.virtual` = `true`), unique | | A written value, else `<scope>.<name>` | `global.mergePARFilters` |
| `access` | Accessible from | string(40), mandatory | `package_private` | `package_private` (This application scope only) or `public` (All application scopes) | `public` |
| `script` | Script | script_client | `function include({imports}) { }` | The function source | see below |
| `includes` | Client Script Include Dependencies | glide_list of `sys_ux_client_script_include` | | Other includes this include imports | `cea0e2794310b11017b739603ab8f22a` |
| `script_api_version` | API version | string(40), mandatory | `javascript:gs.getProperty('com.glide.uxf.script_api_version', '2.0.0')` | Scripting API version | `2.0.0` |
| `required_translations` | Required translations | json_translations | | Messages the include translates | `[]` |

[PDI]

Of the 216 rows, 146 have `access=package_private` and 70 have `access=public`. 66 rows import other includes through `sys_ux_client_script_include.includes`. [PDI]

The `api_name` can contain a space when the name does. One platform include has the API name `sn_km_uib.Article actions include`. [SHARE]

**`api_name` is a calculated field (test UIBT-226).** [TEST] `sys_dictionary.virtual` is `true` for `sys_ux_client_script_include.api_name`. The calculation returns a written value first, else `<scope>.<name>`.

- A read of the row always shows a value.
- The stored column is empty when nothing wrote the value. This is the state after an update set commit and after a Fluent install of a row with no `api_name`.
- A query does not compute. `api_name=global.UIBM T116 IncAuto` finds no row, although a read of that commit row shows the value. `api_nameISEMPTY` finds it.
- Only a Table API insert stored a value that nobody wrote.
- So write `api_name` on every include that a tool generates.
- Whether `imports["<api_name>"]` finds an include by a computed name is not tested. It needs a browser. [UNSURE]

A Fluent install with no `script_api_version` in the source left that field empty, although the dictionary has a script default. `access` got its default `package_private` (test UIBT-226). [TEST] So write `script_api_version` = `2.0.0` in a Fluent source.

### 6.7.3 The contract

An include is a function named `include`. It returns an object with the exported members. [GH] [SHARE]

```js
function include() {
    return {
        copyOutput: function(data) { copyToClipboard(data); },
        evaluate: function(data) { var content = eval(data); return content; }
    };
}
```
[SHARE] (`global.CodeNowUtils`, `access=package_private`)

A client script uses an include in two steps:

1. The script row lists the include sys_id in `sys_ux_client_script.includes`.
2. The script code calls `imports["<api_name>"]()`. The call returns the exported object.

```js
const { copyOutput, evaluate } = imports["global.CodeNowUtils"]();
```
[SHARE]

```js
function handler({api, event, helpers, imports}) {
    const inputJSON = JSON.parse(event.payload.json.json);
    const { handleImport } = imports['x_759224_menu_bu_0.MenuBuilderUtils']();
    const [menu, menuTree] = handleImport(inputJSON);
    api.setState('menu', menu);
    api.setState('menuTree', menuTree);
}
```
[GH] (`includes = c1568f8f971aa1107720f0571153af8f`)

On the instance, 6,790 client scripts mention `imports` and 1,600 rows fill `includes`. [PDI]

Test UIBT-39 wrote an include and its caller by hand in Global. [TEST] The `sys_ux_client_script_include` row had `api_name` = `global.UIBM T39 Utils`, `access` = `package_private` and `script_api_version` = `2.0.0`. The `sys_ux_client_script` row named the include sys_id in `includes`. Its code called `imports['global.UIBM T39 Utils']()`. A click showed the result of the include function. So an api name with spaces works as the `imports[...]` key. The script dialog of UI Builder listed the include on the tab "Client script includes". The test did not run a case with two scopes. Tests UIBT-116 and UIBT-120 ran that case later. [TEST] They found three rules.

- `access` = `package_private` did not block an import from another scope for `admin` (section 6.3.11).
- The platform fills `imports` for the whole page. A script with an empty `includes` field gets an include that another script of the page lists.
- On a page where no script lists an include, `imports` has no entry. The scripts of that page did not reach `api.setState`. No message showed, and the console had no line. So list each include in `sys_ux_client_script.includes` of the script that uses it.
- `sys_ux_client_script_include.api_name` is unique in the database. A second row with the same value is refused or dropped (chapter 14, section 14.7). The index sees only stored values. Two includes with an empty stored column can show one `api_name`. A Fluent install drops a second include only when both rows have a stored `api_name`; the key in the `syslog` error is `api_name_2` (test UIBT-226). [TEST]
- An include keeps nothing between two calls. Each `imports[...]()` runs the function again. So the values of a game or a form belong in client state (test OPS-1). [PDI]
- All 235 includes on the instance start with `function include` or `async function include`. [PDI]
- **Write no `'use strict'` in an include that has `{ imports }` or a default value in its brackets.** The page compiles the include with `Function`, and JavaScript refuses the line: "Illegal 'use strict' directive in function with non-simple parameter list". The page still opened, but the script that needs the include did not run, and no console error named it. [TEST PONDLIGHT] In test AD2027 Node refused such an include too. The TypeScript parser says nothing about the line. The same rule of JavaScript holds for `function handler({api, event, helpers, imports})`; that case was not tried in a page.
- **A long include works.** The dictionary gives `sys_ux_client_script_include.script` 8,000 characters. A Fluent install wrote one of 151,663 characters. A query gave back all of them, and the page runs with it. [TEST AD2027]

### 6.7.4 Passing `api` and `helpers` into an include

The docs say that `helpers` is not available inside an include. [DOC] A platform include solves this with extra arguments. The caller passes `api` and `helpers` in.

```js
// include sn_ace.ACEClientScriptUtils, access = public
function include({ imports }, api, helpers) { … }

// caller
const aceUtils = imports["sn_ace.ACEClientScriptUtils"](api, helpers);
```
[PDI]

The runtime itself gives an include only `{ imports }`. [PDI] Tests OPS-1, PV110-T13 and PV110-T14 pass `api` and `helpers` in the same way. Inside the include, `api.setState`, `api.emit`, `api.data.<id>.execute()` and `helpers.timing` all worked, also in a scoped app. [TEST] So the logic of a page can sit in one include, and each client script only calls one member of it.

An include that needs nothing takes no arguments:

```js
// include sn_cmdb_ws.cmdbWSCommonUtil, access = package_private
function include() { const CMDB_TABLE_NAMES = {…}; … }

// caller
const { SERVICE_GRAPH_WS } = imports["sn_cmdb_ws.cmdbWSCommonUtil"]();
```
[PDI]

An include receives its own `imports` in the first argument. It uses them when its `includes` field lists other includes. [PDI]

**An include that calls another include.** [TEST PONDLIGHT] Inside `pond_control` the call `imports['x_906694_pondlight.pond_engine']()` works. The client script of the page must name every include of the chain in its own `includes`, not only the first one. The game fills the field `includes` of the include row too.

### 6.7.5 Patterns

- **Shared helper.** `mergePARFilters` (`global.mergePARFilters`) merges filters for a data visualization. A video attaches it to a client script named "Apply PAR filters". [PDI] [VID rK7JuNJrLEw 18:38]
- **Read-only base plus editable copy.** Service Operations Workspace ships a read-only include whose name ends in "Utils SNC". An editable include extends it. A customer overrides members in the editable one. [VID eF0aM1i9uEY 9:10]
- **Custom controller logic.** The NextForm app ships one include next to its controller scripts. [GH]

## 6.8 Events: `sys_ux_event`

### 6.8.1 What an event record is

A `sys_ux_event` row defines one event: its name, its label and the schema of its payload. A payload is the data object that travels with the event. Pages, components, controllers and add-on mappings refer to these rows.

The table has the label "UX Event". Its parent is `sys_metadata`. The instance holds 4,507 rows in 282 scopes. The largest scopes are `sn_now_list_common` (352), `sn_now_record_form` (340), `sn_cmdb_ws` (264) and `global` (261). [PDI]

### 6.8.2 Fields

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `event_name` | Event Name | string(255), mandatory | The name inside the scope | `SCHEDULED_EXPORT_DELETED`, `NOW_BUTTON#CLICKED` |
| `label` | Label | translated_field, mandatory | The label UI Builder shows | `Export deleted` |
| `description` | Description | translated_text | Free text | `Dispatched when the user deletes the scheduled export` |
| `props` | Properties | json | The payload schema, a JSON array | see 6.8.4 |
| `explicit_api_name` | Explicit API Name | string(255) | Overrides the computed API name | `sn_uib_base_aw.SRP_UI_CTRL#SET_SIDE_BY_SIDE_MODE` |
| `interfaces` | UX Interfaces | glide_list of `sys_ux_interface` | Empty or `[]` on every row | `[]` |
| `required_translations` | Required translations | json_translations | Messages to translate | empty |
| `schema_version` | Schema version | string(40), mandatory | Schema version. The default is a `gs.getProperty` call on a `com.glide.uxf` property | `1.0.0` |

[PDI]

### 6.8.3 The API name: `<scope>.<event_name>`

The name is in the field `event_name`; the table has no `name` field. A pre-flight query for a free event name therefore reads `event_name=<name>`. [TEST] (prompt v1.1 rerun of test T6, `tests/prompt-v1.1/T6/A/result.md`)


JSON on a page refers to an event by its API name. The API name is the scope name, a dot, and `sys_ux_event.event_name`. The row does not store it. [PDI] [GH] [SHARE]

| Scope | `event_name` | API name |
|---|---|---|
| `sn_button` | `NOW_BUTTON#CLICKED` | `sn_button.NOW_BUTTON#CLICKED` |
| `sn_uxf` | `DATA_FETCH_SUCCEEDED` | `sn_uxf.DATA_FETCH_SUCCEEDED` |
| `sn_canvas_core` | `NAV_ITEM_SELECTED` | `sn_canvas_core.NAV_ITEM_SELECTED` |
| `x_104095_dashboa_0` | `MY_TASKS_APPROVE` | `x_104095_dashboa_0.MY_TASKS_APPROVE` |
| `global` | `NAV_ITEM_SELECTED_RELAY_<sys_id>` | `global.NAV_ITEM_SELECTED_RELAY_<sys_id>` |

The same `event_name` can exist in more than one scope. `NOW_BUTTON#CLICKED` has 4 rows, `GFORM#SET_VALUE` has 5 and `ACE_ACTION_PERFORMED` has 12. The scope makes each one unique. [PDI]

37 rows set `sys_ux_event.explicit_api_name`. One row in the scope `sn_record_page` has `explicit_api_name=sn_uib_base_aw.SRP_UI_CTRL#SET_SIDE_BY_SIDE_MODE`. Another has `now-visual-board.NOW_VISUAL_BOARD#LANE_MOVED`. [PDI] So the first part of an API name is not always a scope name. Page JSON also uses `now_uxf_tab_set.UXF_TAB_SET#TAB_SELECTED` and `now_resizable_pane.NOW_RESIZABLE_PANES#PANE_SIZES#CHANGED`. [GH]

Name patterns:

- 2,977 names contain `#`. The form is `COMPONENT#EVENT`, such as `NOW_BUTTON_ICONIC#CLICKED` or `LIST_CTRL#CREATE_NEW_RECORD`. [PDI]
- Relay events have the form `<EVENT>_RELAY_<page sys_id>` (section 6.12). [PDI]
- Some global rows use dots, such as `ON.ALERT.DISMISS` and `BACK.BUTTON.CLICKED`. [PDI]
- The docs advise upper snake case in the past tense for custom events, such as `BUTTON_CLICKED`. [DOC]
- Custom component events in Share files are free text: `CLICKABLE_WRAPPER#CLICKED`, `DRAWER_OPENED`. [SHARE]

### 6.8.4 The payload schema: `sys_ux_event.props`

`sys_ux_event.props` is a JSON array. Each entry describes one payload field. 3,484 rows have a non-empty array. [PDI]

| Key | What it holds | Example |
|---|---|---|
| `name` | Payload key | `"route"` |
| `label` | Label in the handler dialog | `"Route type"` |
| `description` | Help text | `"Option to load record in background"` |
| `fieldType` | Editor type: `string`, `boolean`, `number`, `json`, `choice`, `table_name`, `object` | `"json"` |
| `valueType` | Value type. `"string"` on most platform rows | `"string"` |
| `typeMetadata` | JSON schema of the value, under `schema` | `{"schema":{"type":"boolean"}}` |
| `interfaceApiName` | A builder interface that gives the field a special picker | `"global.route"`, `"global.modal"` |
| `defaultValue` | Default in the dialog | `true` |
| `disabled` | The dialog shows the field as disabled | `true` |
| `mandatory`, `readOnly` | Flags on custom events | `false` |
| `type` | Present in the newer form of relay events | |

[PDI] [GH] [SHARE]

`interfaceApiName` values seen: `global.route`, `global.modal`, `global.popover`, `sn_uibtk_events_pa.updateClientStateParameter`, `sn_uibtk_events_pa.viewport`, `sn_uibtk_events_pa.focus_management` and `sn_uibtk_events_pa.addNotifications`. [PDI] Their effect on the handler dialog is an inference from the labels. [UNSURE]

A simple component event:

```json
[{"name":"value","label":"Value","fieldType":"boolean",
  "typeMetadata":{"schema":{"type":"boolean"}},"valueType":"string"}]
```
[PDI] (`sn_button.NOW_BUTTON_STATEFUL#SELECTED_SET`)

A custom page event:

```json
[{"name":"sysId","fieldType":"string","label":"Sys ID","interfaceApiName":null,
  "typeMetadata":null,"mandatory":false,"readOnly":false},
 {"name":"table", ...}]
```
[SHARE]

An event with no payload has `props` set to `[]`. `sn_button.NOW_BUTTON_ICONIC#CLICKED` is one example. [PDI]

A custom component event can have a very short schema. `DRAWER_OPENED` has `props=[{"valueType":"string"}]`. `CHOICE_SELECTED` has `[{"name":"choiceId","label":"Id","valueType":"string"}]`. [SHARE] [GH]

Some components expose no schema, or a dynamic one. Then the binding picker shows no payload fields. The author types `@payload.<field>` by hand. [VID NxDBVxHlNJU 36:39] [VID o_B8bIiOTOU 47:55]

### 6.8.5 Who refers to an event row

| Referrer | Field or key |
|---|---|
| A page or component | `sys_ux_macroponent.dispatched_events` (comma list of sys_ids) |
| A page or controller | `sys_ux_macroponent.handled_events` (comma list of sys_ids) |
| An event mapping target | `targets[].event.sysId` and `targets[].event.apiName` |
| An event mapping source | `sourceEventApiName` (by name only; `sourceEventSysId` is null) |
| An add-on event mapping | `sys_ux_addon_event_mapping.target_event` |
| A proxy data broker or controller | the API name as a string |

[PDI] [GH] [SHARE]

## 6.9 Kinds of events

One community video names four kinds of events: component, page, data resource and declarative action. It names three groups of handlers: application level, page level and data resource. [VID jBj--hef6LY 0:01] The official docs use the same split. [DOC]

### 6.9.1 Component events

Each component declares the events it can fire. A component record is a `sys_ux_macroponent` row. Its `dispatched_events` field lists the `sys_ux_event` rows. [PDI]

A Button has one event. A List has more than twenty. A Simple list has six. A plain container and a Stylized text have none. [VID qZfch57NrbY 20:37] [VID 42ZmioVMfzA 22:45]

A component can also handle events inside itself. An author cannot see those. [VID tEdB-0AZzyU 36:16]

Most used source events in the Share pages: [SHARE]

| Source event API name | Mappings |
|---|---|
| `sn_button.NOW_BUTTON#CLICKED` | 52 |
| `sn_button.NOW_BUTTON_ICONIC#CLICKED` | 38 |
| `sn_input.NOW_INPUT#INPUT` | 11 |
| `sn_button.NOW_BUTTON_BARE#CLICKED` | 9 |
| `sn_input.NOW_INPUT#VALUE_SET` | 8 |
| `now_uxf_tab_set.UXF_TAB_SET#TAB_SELECTED` | 7 |
| `now_resizable_pane.NOW_RESIZABLE_PANES#PANE_SIZES#CHANGED` | 7 |
| `sn_uxf_page.CANVAS_MODAL#CLOSED` | 6 |
| `sn_toggle.NOW_TOGGLE#CHECKED_SET` | 6 |
| `sn_radio_buttons.NOW_RADIO_BUTTONS#VALUE_SET` | 6 |
| `sn_content_tree.NOW_CONTENT_TREE#ITEM_CLICKED` | 6 |
| `sn_select.NOW_SELECT#SELECTED_ITEM_SET` | 5 |

The GitHub apps add `sn_card.NOW_CARD#CLICKED`, `sn_textarea.NOW_TEXTAREA#VALUE_SET`, `sn_breadcrumbs.NOW_BREADCRUMBS#ITEM_CLICKED`, `sn_dropdown.NOW_DROPDOWN#ITEM_CLICKED` and `sn_record_list_con.NOW_RECORD_LIST_CONNECTED#ROW_CLICKED`. [GH]

Section 6.17 lists payloads by component.

### 6.9.2 Page lifecycle events

A page has events of its own. In UI Builder they sit on the **Body** element. Every page has a Body. [VID lTDa8nFRvmU 4:02]

| Builder label | Key in `internal_event_mappings` | `sys_ux_event` row | When it fires |
|---|---|---|---|
| Page ready | `MACROPONENT_READY` | `sn_uxf.MACROPONENT_READY`, label "UXF Macroponent Ready", sys_id `64304f42ff7a10109046e490703bf18c` | When the page has loaded |
| Page property changed | `MACROPONENT_PROPERTY_CHANGED` | `sn_uxf.MACROPONENT_PROPERTY_CHANGED`, label "UXF Macroponent Property Changed", sys_id `81008b42ff7a10109046e490703bf146` | When a page property or URL parameter changes |
| (label not confirmed) | `MACROPONENT_VIEWPORT_ROUTE_INITIALIZATION_COMPLETED` | `sn_uxf.MACROPONENT_VIEWPORT_ROUTE_INITIALIZATION_COMPLETED`, sys_id `e87cde6ac35f2010818432920c40dd4a` | Seen on one Share page |

[PDI] [GH] [SHARE]

The instance screenshot shows the labels "Page ready" and "Page property changed" on the Body. [PDI] The keys in `internal_event_mappings` have no scope prefix for these events. [GH] [SHARE]

The payload of `MACROPONENT_READY` has `options` and `elementId`. [VID nJF6zyjL0M0 32:20] Both `sys_ux_event` rows have an empty `props` array. [PDI] In a workspace the shell can keep a page alive. When the user comes back to such a page, `MACROPONENT_READY` does not fire again (code read, test OPS-1). [PDI] The part "Leaving and returning" below shows what to use.

"Page ready" is the place for scripts that set up the page. [VID O4mu-BL92Yo 48:48] A handler on "Page ready" that opens a modal opens it on every page load. [VID ak2cGXClaJ0 41:49]

"Page property changed" lets a page react when a URL parameter changes while the page stays open. [VID VoUZar4CRUk 21:21] A real mapping refreshes a data resource on this event (section 6.10.6).

A platform script on this event reads three payload keys: `name`, `value` and `previousValue`. `name` is the name of the page property that changed. [GH]

```js
function handler({ api, event: { payload, payload: { name, value, previousValue } }, helpers, imports }) {
      if (name === 'screen' &&
          value.isActive != previousValue.isActive
          && value.isActive
          && api.state.hasRecordChanges) {
          api.setState('hasRecordChanges', false);
          api.setState('listRefresh', { timestamp: Date.now(), background: true });
      }
      …
}
```
[GH] (client script "Refresh List" of the List page, shortened; line breaks of the signature removed)

**Leaving and returning: the page property `screen`.** [TEST] A workspace keeps some pages alive when the user opens another one (chapter 9, section 9.4.6). The page then stays in the browser with its state, and its timers go on. The shell tells the page about this through a page property with the name `screen`. The value has the key `isActive`: `true` on the screen, `false` when it is hidden. Tests OPS-1, PV110-T13 and PV110-T14 used it to stop a clock and to go on later. In the two small games the user left for 5 to 15 seconds and came back. The clock went on at the same second, with the same points and the same square.

The page must have the property in `sys_ux_macroponent.props`. That need comes from a read of the runtime code. [PDI] The entry of both small games:

```json
{"name": "screen", "label": "screen", "description": null, "readOnly": false, "fieldType": "json",
 "mandatory": false, "defaultValue": null, "valueType": "string", "typeMetadata": null, "selectable": false}
```

**Only a change of `isActive` is a leave or a return.** The shell sends `screen` often, also for a press inside the open page, with the same `isActive`. In test OPS-1 a script opened a "Paused" window on each such event. A second window came over the first one. So keep the last value in client state and act only on a change. The handler of PV110-T14 on `MACROPONENT_PROPERTY_CHANGED`: [TEST]

```js
function handler({ api, event, helpers, imports }) {
  const { name, value } = event.payload || {};
  if (name !== 'screen' || !value || typeof value.isActive !== 'boolean') return;
  const game = imports['global.uibm_k21_lights_game'](api, helpers);
  api.setState('was_here', ({ currentValue: before }) => {
    if (before !== value.isActive) helpers.timing.setTimeout(value.isActive ? game.comeBack : game.leave, 0);
    return value.isActive;
  });
}
```

The script "Refresh List" above does the same with other means: it compares `value.isActive` with `previousValue.isActive`. [GH]

**A new optional parameter reaches the same open page.** The shell looks for a kept page by its route and its required fields. A new value of an optional parameter does not make a new page. It comes as "Page property changed" with the name of the parameter (code read, and a run of that code outside the browser, test OPS-1). [PDI] So a page that is opened again with another optional parameter must read it in this handler, not in "Page ready".

Other platform events of the page: [PDI]

| API name | Label | Payload fields |
|---|---|---|
| `sn_uxf.MACROPONENT_PAGE_ERROR_OCCURRED` | UXF Macroponent Page Error Occurred | `status`, `statusText`, `message`, `data` |
| `sn_uxf.MACROPONENT_VIEWPORT_LOAD_COMPLETED` | UXF Macroponent Viewport Load Completed | `viewportElementId`, `route` |
| `sn_uxf.MACROPONENT_FOCUSED` | UXF Macroponent FOCUSED | none |
| `sn_uxf_page.CANVAS_MODAL#OPENED` | Modal opened | `modalInstanceId` |
| `sn_uxf_page.CANVAS_MODAL#CLOSED` | Modal closed | `modalInstanceId` |
| `sn_uxf_page.CANVAS_MODAL#RESIZED` | Modal resized | `height`, `width`, `fields` |
| `sn_uxf_page.NOW_UXF_PAGE#LOADING_STATUS_CHANGED` | Page Loading Status Changed | `loading` |
| `sn_uxf_page.NOW_UXF_PAGE#NOTIFICATIONS_UPDATED` | Page Notification Updated | `notifications` |
| `sn_uxf_page.NOW_UXF_PAGE#NOTIFICATION_ACTION_CLICKED` | Page Notification Action Clicked | `action`, `alertId` |
| `sn_uxf_page.NOW_UXF_PAGE#RECORD_LINK_CLICKED` | Page Notification Record Link Clicked | `table`, `sysId` |
| `sn_uxf_page.NOW_UXF_PAGE#LOADER_ACTION_CLICKED` | Page Loader Action Clicked | `action` |
| `sn_uxf_page.NOW_UXF_VIEWPORT_MODAL#MODAL_CONTENT_LOADED` | Viewport Modal Content Loaded | `modalId`, `displayOptions`, `bare` |
| `sn_uxf_page.NOW-UXF-PAGE-CONTAINER#COLLAPSED_SET` | Collapsed set | `value` |

`sn_uxf_page.NOW_UXF_PAGE#RECORD_LINK_CLICKED` is a key of `internal_event_mappings` on 8 pages in the GitHub apps. [GH] Its description says that the page catches a link to a platform record inside a notification and fires this event. [PDI]

### 6.9.3 Data resource events

Each data resource fires lifecycle events. An author maps them in the data resource's own event section. The page stores the mapping in the `eventMappings` key of the entry in `sys_ux_macroponent.data`. [PDI]

| API name | Label | sys_id |
|---|---|---|
| `sn_uxf.DATA_FETCH_INITIATED` | UXF Data Fetch Initiated | `19cb7eceff3a10109046e490703bf1ae` |
| `sn_uxf.DATA_FETCH_SUCCEEDED` | UXF Data Fetch Succeeded | `584ff642ff7a10109046e490703bf19c` |
| `sn_uxf.DATA_FETCH_FAILED` | UXF Data Fetch Failed | `b249f28eff3a10109046e490703bf15d` |
| `sn_uxf.DATA_OP_INITIATED` | UXF Data Op Initiated | `279fb642ff7a10109046e490703bf1df` |
| `sn_uxf.DATA_OP_SUCCEEDED` | UXF Data Op Succeeded | `37cffa42ff7a10109046e490703bf1a6` |
| `sn_uxf.DATA_OP_FAILED` | UXF Data Op Failed | `c08fb642ff7a10109046e490703bf1d9` |

[PDI]

All six rows have an empty `props` array. [PDI] The payload still carries data. One script reads `event.payload.data.output`. Another reads `event.payload.data.output.data.GlideRecord_Mutation` after a create. [PDI] [GH]

Most common source events on data entries of 65 Service Operations Workspace pages: `sn_uxf.DATA_FETCH_SUCCEEDED` 94, `sn_uxf.DATA_OP_SUCCEEDED` 22, `sn_ace.ACE_CONTROLLER_DATA_FETCH_SUCCEEDED` 8, `sn_uxf.DATA_FETCH_FAILED` 7, `sn_record_watcher.RECORD_WATCHER#MESSAGE_RECEIVED` 7, `sn_now_list_common.LIST_CTRL#CREATE_NEW_RECORD` 4. [PDI]

A controller or a special data broker adds its own events. `sn_ace.ACE_CONTROLLER_DATA_FETCH_SUCCEEDED`, `sn_record_watcher.RECORD_WATCHER#MESSAGE_RECEIVED` and `sn_now_list_common.LIST_CTRL#CREATE_NEW_RECORD` are examples. [PDI] One video says that a custom controller can dispatch events. The page maps them under "controller event mappings". [VID K1cJ5m9NsFg 6:31]

Because handlers on one event may not run in order, authors chain steps through these events. Handler 1 runs a data resource. A handler on its "Op Succeeded" event runs the next step. [VID h24e-6Db9Y8 6:09]

### 6.9.4 Handled events and dispatched events of a page

A **handled event** is an event that a page accepts from outside. A **dispatched event** is an event that a page fires to its parent. Both are `sys_ux_event` rows. The page lists them in `sys_ux_macroponent.handled_events` and `sys_ux_macroponent.dispatched_events`. Section 6.13 gives the details.

### 6.9.5 Declarative action events

A declarative action is a button or menu item defined as a record, not on the page (chapter 10). When a user clicks it, a `sys_ux_addon_event_mapping` row turns the click into a handled event of the page. Section 6.15 gives a short view.

## 6.10 Event mapping JSON

### 6.10.1 Where mappings sit

| Source of the event | Stored in |
|---|---|
| A component on the page | the `eventMappings` array of the node in `sys_ux_macroponent.composition` |
| A data resource | the `eventMappings` array of the entry in `sys_ux_macroponent.data` |
| The page itself, or a handled event | `sys_ux_macroponent.internal_event_mappings` |
| A dispatched event of the page | `sys_ux_screen.event_mappings` of the variant |
| A controller, through a preset | `sys_ux_controller_preset.event_handlers` |
| A component, through a component preset | `sys_ux_component_preset.event_handlers` |

[PDI] [GH] [SHARE]

### 6.10.2 The mapping wrapper

A mapping on a node or a data entry has eight keys. All 248 node mappings and all 95 data mappings in the Share files have all eight. [SHARE]

| Key | What it holds | Example |
|---|---|---|
| `eventMappingId` | A free string id | `"clltccwhhahaaccluddeehhwaajcggqfftii"` |
| `sourceEventApiName` | API name of the source event | `"sn_button.NOW_BUTTON#CLICKED"` |
| `sourceEventDefinition` | `{"apiName": …, "id": null, "type": "UXEVENT"}` | |
| `sourceEventSysId` | `null` in every row | `null` |
| `sourceEventCorrelationId` | `null` in every row seen | `null` |
| `isConfiguration` | `false` inside a macroponent; `null` in some screen mappings | `false` |
| `offRowStorageId` | `null` in every row seen | `null` |
| `targets` | Array of targets | see 6.10.3 |

[GH] [SHARE] [PDI]

Older rows in `sys_ux_screen.event_mappings` lack `isConfiguration`, `offRowStorageId`, `sourceEventDefinition` and `sourceEventCorrelationId`. [GH]

A full mapping:

```json
{"eventMappingId":"clltccwhhahaaccluddeehhwaajcggqfftii","isConfiguration":false,"offRowStorageId":null,
 "sourceEventApiName":"now-visual-board.NOW_VISUAL_BOARD#CARD_MOVED","sourceEventCorrelationId":null,
 "sourceEventDefinition":{"apiName":"now-visual-board.NOW_VISUAL_BOARD#CARD_MOVED","id":null,"type":"UXEVENT"},
 "sourceEventSysId":null,
 "targets":[{"broker":null,"clientScript":{"sysId":"21b2b61b97b43110059cbfb3f153af34"},"conditional":null,
   "declarativeAction":null,"event":null,"operation":null,
   "targetId":"clltccwhhahaacclvddeehhwbbtsgnsdv","type":"CLIENT_SCRIPT"}]}
```
[SHARE]

Id shapes. `eventMappingId` and `targetId` are free strings. In the Share files, 326 mapping ids are lower case and start with `c`. 80 are mixed-case letters. 25 are readable names such as `srp_on_load_notification`. [SHARE] A copy of the Standard record page has the mapping id `srp_related_list_tab_selected` and the target id `srp_related_list_tab_selected_target_id`. [GH] So a writer can choose its own unique strings. Test UIBT-101 proved this at runtime, in the editor and through a Save. [TEST] The test used the ids `m3`, `t4`, `dup` and `dup_t`. A Save kept all of them as written.

### 6.10.3 The target

Each target is one handler. One mapping can hold several targets.

| Key | What it holds |
|---|---|
| `type` | `CLIENT_SCRIPT`, `EVENT`, `DATABROKER_OP` or `INTERACTION` (the last one from test B1-07) |
| `targetId` | A free string id |
| `clientScript` | Filled when `type` is `CLIENT_SCRIPT` |
| `event` | Filled when `type` is `EVENT` |
| `operation` | Filled when `type` is `DATABROKER_OP` |
| `conditional` | A typed value, or `null`. The target runs only when it is true |
| `broker` | `null` in every target seen |
| `declarativeAction` | `null` in every target seen |
| `clientTransformScript` | Newer files only. A string with the script text, or `""`. UI Builder 30.1.12 always writes it (test B1-07) |
| `interaction` | Written by UI Builder 30.1.12 on every target. Filled when `type` is `INTERACTION`, else `null` (test B1-07) |
| `clientTransformScriptUxValue` | Only in `sys_ux_screen.event_mappings`, on 23 of 88 targets |
| `bundleLinks` | Only on targets that belong to a bundle, for example `[{"bundleInstanceId":"form_1","elementType":"eventMappingTarget"}]` |

[GH] [SHARE] [PDI]

Of 589 targets in the Share macroponents, all have the first eight keys. 124 have `clientTransformScript`. 4 have `bundleLinks`. [SHARE] A target that UI Builder 30.1.12 writes has 10 keys: the first eight, `clientTransformScript` and `interaction`. [TEST] Section 6.11.13 shows one.

Target type counts:

| Source | `EVENT` | `CLIENT_SCRIPT` | `DATABROKER_OP` |
|---|---|---|---|
| GitHub apps, all mappings | 159 | 167 | 148 |
| Share, node mappings | 226 | 94 | 70 |
| Share, data resource mappings | 71 | 54 | 13 |

[GH] [SHARE]

### 6.10.4 Target type `CLIENT_SCRIPT`

```json
{"broker":null,
 "clientScript":{"payload":{"type":"JSON_LITERAL","value":{}},"sysId":"f32f820043410210aca28772d9b8f2bc"},
 "conditional":null,"declarativeAction":null,"event":null,"operation":null,
 "targetId":"cltsdobfftaacccnddbhhpuaaiddysed","type":"CLIENT_SCRIPT"}
```
[PDI]

`clientScript.sysId` points to a `sys_ux_client_script` row of the same page. The builder label is "Execute client script". [VID P_y1r0GncR4 31:13] A value in `clientScript.payload` does not reach the script. The script gets the payload of the event that started it (code read, test OPS-1). [PDI] To tell two buttons apart, read `event.elementId`.

### 6.10.5 Target type `EVENT`

An `EVENT` target fires another event. Most standard handlers are `EVENT` targets on a platform event.

```json
{"type":"EVENT",
 "event":{"apiName":"sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED",
          "payload":{"type":"JSON_LITERAL","value":{"propName":"startSelection","value":null}},
          "sysId":"32408b42ff7a10109046e490703bf176"},
 "targetId":"clnnhuqbbfaabbarddbhhotddkoweeqcc"}
```
[GH] (other keys left out)

| Key in `event` | What it holds |
|---|---|
| `apiName` | API name of the target event |
| `sysId` | sys_id of the `sys_ux_event` row. It is `null` on 8 Share targets that still have `apiName` |
| `payload` | A typed value that builds the payload |

[GH] [SHARE]

Test UIBT-101 checked a target with `sysId` = `null`. [TEST]

- The runtime sends the event by `apiName`. It does not need `sysId`. The test proved this for two events: set client state parameter and add alert notifications.
- The runtime does not follow a wrong `sysId`. A target with the `apiName` of the set-state event and the `sysId` of `NAV_ITEM_SELECTED` still set the state.
- The Events tab names the handler by `sysId` when one is there. It showed "Open page or URL" for that target. With `sysId` = `null` it names the handler by `apiName`.
- UI Builder reports one error issue for each `EVENT` target with `sysId` = `null`. The issue counter next to Preview showed 2 errors for 2 such targets.
- A Save keeps the `null`. It does not fill the id.

The issue comes from the editor rule "Remove orphaned page event handlers" (`sys_ux_macroponent_rule` `b9411a0efff82210763dffffffffff70`). It looks up each `EVENT` target by `event.sysId` (test UIBT-102). [TEST] So write the real `sysId`.

Test UIBT-204 checked `"sysId": null` for ten more platform events. [TEST] All ran at runtime with no console error: remove alert notifications, clear alert notifications, focus element, ARIA live region update, viewport load, the modal relay and its screen target `sn_canvas_core.MODAL_SELECTED`, set loading state, add parameters to URL (`sn_canvas_core.CONTENT_UPDATED`) and open page (`sn_canvas_core.NAV_ITEM_SELECTED`). Chapter 4, section 4.5.2, lists the payloads. With test UIBT-101 that is 12 events and no failure. Other events of the instance are not tried. [UNSURE]

- UI Builder showed 12 error issues for 12 page-level `null` targets. A `null` in `sys_ux_screen.event_mappings` gives no error. [TEST]
- A relay target with `sysId` `null` shows "This handler is not valid" in the Events tab. So for a relay event the editor needs the `sysId`. [TEST]
- Two mappings with one `eventMappingId` in one node both run. Two targets with one `targetId` both run. The Events tab shows only the first of the two mappings, but both targets. A Save keeps all of them. [TEST]

The payload has three forms:

**Literal.** One `JSON_LITERAL` with the whole object.

```json
"payload":{"type":"JSON_LITERAL","value":{"propName":"codeSearchInProgress","value":true}}
```
[SHARE]

**Bound.** A `MAP_CONTAINER` whose members are typed values. A member is often an `EVENT_PAYLOAD_BINDING`, which reads the payload of the source event.

```json
"payload":{"type":"MAP_CONTAINER","container":{
   "table":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["table"]}},
   "sys_id":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["sysId"]}}}}
```
[PDI]

In UI Builder the author writes this binding as `@payload.table`. [VID jPsoEgePh_I 36:43]

**Scripted.** A `CLIENT_TRANSFORM_SCRIPT` with an inline function named `evaluateEvent`. The function returns the payload object.

```json
"payload":{"script":{"apiVersion":"1.0.0",
   "inlineScript":"function evaluateEvent({api, event}) {\n\treturn {\n    params: {\n\t\t\ttinyId: event.payload.tinyId,\n\t\t\tlistId: event.payload.listId\n\t\t}\n  };\n}"},
 "type":"CLIENT_TRANSFORM_SCRIPT"}
```
[GH]

Newer files add the keys `controllerElementId`, `scriptSysId` and `target` to `script`, all `null`. They also repeat the code in the sibling key `clientTransformScript`, as a string that starts with `javascript(`. [SHARE]

In the builder this is the script mode of a handler. Most handlers offer a form mode and a script mode. In script mode the script returns the whole configuration object of the handler. [VID qZfch57NrbY 32:17] [VID V-wu7gaAzuc 87:20]

### 6.10.6 Target type `DATABROKER_OP`

A `DATABROKER_OP` target calls an operation of a data resource or a controller on the page.

```json
{"broker":null,"clientScript":null,"clientTransformScript":"","conditional":null,"declarativeAction":null,"event":null,
 "operation":{"dataBrokerId":"2f217af2c3ae6e100c8e9d777d01316e","operationName":"EXECUTE",
   "parentResourceId":"switch_app_scope",
   "payload":{"container":{"appSysId":{"binding":{"address":["_row_data","uniqueValue"],"category":"value"},
                                        "type":"REPEATER_ITEM_BINDING"}},"type":"MAP_CONTAINER"}},
 "targetId":"eehhhggtbeehhjVBUkWeeddKAPzDhwFfFq","type":"DATABROKER_OP"}
```
[SHARE]

| Key in `operation` | What it holds |
|---|---|
| `parentResourceId` | The `elementId` of the entry in `sys_ux_macroponent.data` |
| `dataBrokerId` | The sys_id of the data broker definition, equal to that entry's `definition.id` |
| `operationName` | The operation to call |
| `payload` | A typed value with the inputs |

[GH] [SHARE]

Inside a controller preset, `dataBrokerId` is the `sys_ux_controller` sys_id, not a macroponent sys_id. [GH]

`operationName` values:

| Value | Meaning | Counts |
|---|---|---|
| `REFRESH` | Run a read data resource again | 29 [GH], 29 [SHARE], 21 [PDI] |
| `EXECUTE` | Run a data resource that changes data | 8 [GH], 12 [SHARE], 2 [PDI] |
| `SAVE` | Save the form (form data broker) | 11 [GH], 12 [SHARE] |
| `SET_MANDATORY` | Form data broker, payload `{"fieldName":"comments","mandatory":true}` | 6 [GH], 7 [SHARE] |
| `SET_VALUE` | Form data broker | 1 [SHARE], seen [PDI] |
| `ADD_WARNING_MESSAGE` | Form data broker, payload `{"message":"Settings Updated"}` | 1 [GH], 1 [SHARE] |
| `REMOVE_FORM_MESSAGE` | Form | seen [PDI] |
| `SUBSCRIBE`, `UNSUBSCRIBE` | Seen twice each | [SHARE] |
| `RECORD#NAV_ITEM_SELECTED`, `RECORD#CLOSE_MODAL` | Record controller operations | 19 and 8 [GH] |
| `LIST_CTRL#NAV_ITEM_SELECTED` | List controller operation | [SHARE] |
| `CTRL_RECORD#ADD_NOTIFICATION_REQUESTED` | Form controller operation | [GH] [SHARE] |
| `SRP_UI_CTRL#HANDLE_UXF_TAB_SET#TAB_SELECTED`, `SRP_UI_CTRL#SAVE_USER_PREFERENCES`, `SRP_UI_CTRL#RECORD_LINK_CLICKED` and others | Record page UI controller operations | [GH] [SHARE] |
| `ACE_INVOKE_DEFAULT_CONTROLLER`, `ACE_CONTROLLER_UPDATED` | Controller operations | [PDI] |

A page-level example. When a page property changes, the page refreshes a "Look up multiple records" data resource:

```json
{"MACROPONENT_PROPERTY_CHANGED":[{"broker":null,"clientScript":null,"conditional":null,
   "declarativeAction":null,"event":null,
   "operation":{"dataBrokerId":"b997a84053021010cbc2ddeeff7b1228","operationName":"REFRESH",
                "parentResourceId":"look_up_activity_execution_records",
                "payload":{"type":"JSON_LITERAL","value":{}}},
   "targetId":"clewrgnxccaaddaalddbhhuixaffyhhaff","type":"DATABROKER_OP"}]}
```
[PDI]

### 6.10.7 The `conditional` key

Any target can carry a condition. The target runs only when the condition is true. In UI Builder the option sits under **Advanced** in older releases. Newer releases show a section named "When to trigger". [VID gIePb4VuGaY 49:19] [VID 5c1Jn3ZhxgI 26:37] The default choice is "always". [VID 0twp-VosLpo 4:23]

31 Share targets have a `conditional`. 24 are `BINARY` or `UNARY` values. 4 are a bare binding. 3 are `CLIENT_TRANSFORM` formulas. [SHARE]

```json
"conditional":{"operation":{"left":{"binding":{"address":["dividerPosition"]},"type":"EVENT_PAYLOAD_BINDING"},
               "operator":">","right":{"type":"JSON_LITERAL","value":5}},"type":"BINARY"}
```
[SHARE]

```json
"conditional":{"operation":{"operand":{"binding":{"address":["scope"],"category":"props"},"type":"CONTEXT_BINDING"},
               "operator":"NOT"},"type":"UNARY"}
```
[SHARE]

A condition can read data resource output:

```json
"conditional":{"operation":{"left":{"binding":{"address":["record","inputs","isMappedToAppShell"]},"type":"DATA_OUTPUT_BINDING"},
               "operator":"EQUAL","right":{"type":"JSON_LITERAL","value":true}},"type":"BINARY"}
```
[GH]

To branch, add two handlers on one event with opposite conditions. [VID gIePb4VuGaY 49:19] A video writes conditions such as `@data.look_up_items.results.length > 0` and uses a double equals sign for equality. [VID h24e-6Db9Y8 7:49]

Test UIBT-43 wrote a `conditional` by hand: a `BINARY` with the operator `EQUAL`, a `STATE_BINDING` on the left and a `JSON_LITERAL` `true` on the right. The `CLIENT_SCRIPT` target ran only after the state value became true. UI Builder showed the badge "Conditional" on the handler. [TEST]

### 6.10.8 `sys_ux_macroponent.internal_event_mappings`

This field holds the page event mappings. Its type is `json`. [PDI] 57 of 65 Service Operations Workspace pages fill it. [PDI]

The value is a JSON object. Each key is an event name. Each value is an array of targets. There is no mapping wrapper. [PDI] [GH] [SHARE]

A new page from scratch stores an empty string in this field, not `{}`. Three exported pages show this. The first save with content writes `{}`. [GH] So a writer can use either form for a page with no page event mappings.

Keys seen:

| Key | Meaning | Count |
|---|---|---|
| `MACROPONENT_READY` | Page ready | 7 pages [GH], 8 [SHARE] |
| `MACROPONENT_PROPERTY_CHANGED` | Page property changed | 5 pages [GH], 6 [SHARE] |
| `MACROPONENT_VIEWPORT_ROUTE_INITIALIZATION_COMPLETED` | Viewport routes are ready | 1 [SHARE] |
| `sn_uxf_page.NOW_UXF_PAGE#RECORD_LINK_CLICKED` | Link to a record in a notification | 8 [GH], 1 [SHARE] |
| `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED`, `sn_uib_base_aw.LIST#OPEN_MODAL` | Handled events copied from the platform List page | [GH] |
| `<app scope>.<EVENT>` | The app's own handled events, such as `x_104095_dashboa_0.MY_TASKS_APPROVE` | 24 keys [SHARE] |
| `x_snc_nf.CTRL_NEXTFORM#CHANGE_SCREEN_NEXT` | An operation of a custom controller | [GH] |

A key for a handled event is legal only when the event is in `sys_ux_macroponent.handled_events`. [GH]

A real page with four keys:

```json
{"MACROPONENT_PROPERTY_CHANGED":[
    {"clientScript":{"sysId":"fd4a21aa4742f110984fc88bd36d433e"},"type":"CLIENT_SCRIPT","targetId":"ckhnzdnaaaaaaaasddhiiggsiibhabuii",…},
    {"clientScript":{"sysId":"394a21aa4742f110984fc88bd36d431a"},"type":"CLIENT_SCRIPT",…}],
 "MACROPONENT_READY":[
    {"clientScript":{"sysId":"394a21aa4742f110984fc88bd36d431a"},"type":"CLIENT_SCRIPT",…}],
 "sn_uib_base_aw.LIST#NAV_ITEM_SELECTED":[
    {"event":{"apiName":"sn_canvas_core.NAV_ITEM_SELECTED","payload":{…},"sysId":"8b82bf18e5276c8e423b6e4e0889b463"},"type":"EVENT",…}],
 "sn_uib_base_aw.LIST#OPEN_MODAL":[
    {"clientScript":{"sysId":"394a21aa4742f110984fc88bd36d431e"},"type":"CLIENT_SCRIPT",…}]}
```
[GH]

One handled event can run several targets. This page runs a script, sets a form field mandatory and opens a modal:

```json
"x_759224_menu_bu_0.MY_TASKS_APPROVE":[
  {"clientScript":{"sysId":"2622bd0497a93110900c4413962fbb9c"},"type":"CLIENT_SCRIPT",…},
  {"operation":{"dataBrokerId":"dc6e87a5232200100e4bc50947bf654b","operationName":"SET_MANDATORY",
                "parentResourceId":"glide_form_1",
                "payload":{"type":"JSON_LITERAL","value":{"fieldName":"comments","mandatory":null}}},"type":"DATABROKER_OP",…},
  {"event":{"apiName":"x_759224_menu_bu_0.MODAL_SELECTED_RELAY_2222bd04b5a93110412682a4b42d8ca9",
            "payload":{"type":"JSON_LITERAL","value":{"bare":true,"displayOptions":null,
                       "modalId":"[component-id$='custom_3']","showModal":true,
                       "viewportElementId":null,"viewportFields":null,"viewportRoute":null}},
            "sysId":"9e22bd049da93110bb8c03639f228083"},"type":"EVENT",…}]
```
[GH]

Two write tests confirm the field. [TEST] Test UIBT-37 wrote `{"MACROPONENT_READY":[<CLIENT_SCRIPT target>]}`. The target has no mapping wrapper. It has the same eight keys as a target on a component. The script ran right after load. UI Builder showed it under "Page event mappings" as "Page ready" > "Execute - Client script". Test UIBT-38 wrote a key of the form `<scope>.<EVENT>` for a handled event (section 6.13.1). UI Builder 30.1.12 also lists an empty "Page error" entry under "Page event mappings" on every page. [PDI]

### 6.10.9 Event mappings on a data entry

```json
{"definition":{"id":"69ceb6a4537031102f10ddeeff7b1249","type":"TRANSFORM"},
 "elementId":"impact_details_1","elementLabel":"Impact Details 1",
 "eventMappings":[{"eventMappingId":"cltsdobfftaacccmddbhhpvffughhcsgg","isConfiguration":false,"offRowStorageId":null,
    "sourceEventApiName":"sn_uxf.DATA_FETCH_SUCCEEDED","sourceEventCorrelationId":null,
    "sourceEventDefinition":{"apiName":"sn_uxf.DATA_FETCH_SUCCEEDED","id":null,"type":"UXEVENT"},"sourceEventSysId":null,
    "targets":[{"broker":null,
       "clientScript":{"payload":{"type":"JSON_LITERAL","value":{}},"sysId":"f32f820043410210aca28772d9b8f2bc"},
       "conditional":null,"declarativeAction":null,"event":null,"operation":null,
       "targetId":"cltsdobfftaacccnddbhhpuaaiddysed","type":"CLIENT_SCRIPT"}]}],
 "inputValues":{"sysId":{"binding":{"address":["sysId"],"category":"props"},"type":"CONTEXT_BINDING"}},
 "readEvaluationMode":"EAGER"}
```
[PDI]

The data resource `impact_details_1` runs when the page loads. When the fetch succeeds, client script `f32f8200…` runs. [PDI]

Test UIBT-28 wrote such a mapping by hand on a Look Up Records entry. The source event was `sn_uxf.DATA_FETCH_SUCCEEDED`. The client script ran after the fetch. [TEST] The wrapper has the same eight keys as a mapping on a component.

### 6.10.10 Presets and controllers

A controller preset stores event handlers for a controller in three fields: [PDI]

| Field | Help text |
|---|---|
| `sys_ux_controller_preset.event_handlers` | "JSON Array, specifying the Event Handlers this Preset applies to the Controller's outbound Events" |
| `sys_ux_controller_preset.connected_controller_event_handlers` | The same for the connected controller |
| `sys_ux_controller_preset.host_event_handlers` | "JSON Object, specifying the Event Handlers this Preset applies to the Host Page's standard lifecycle Events, e.g. MACROPONENT_READY" |

The entries use the mapping wrapper of 6.10.2. One sample starts with `{"eventMappingId":"GKhhhhOPzrBaaycceeddNYGzfJreebbxii","isConfigu…`. [PDI]

A preset's event mappings are read-only in UI Builder. An author can set one to **Disabled**. [DOC] Chapter 8 covers presets.

## 6.11 The standard event handlers

The handler picker lists four groups: [VID nJF6zyjL0M0 42:20] [DOC]

1. Client scripts of the page.
2. Handled events of the page ("Page-level event handlers").
3. Operations of the data resources and controllers on the page.
4. Handlers that the platform or the app shell provides.

The list differs from page to page, because data resources add their own operations. [VID xEb6-E0Xk1w 40:39] In the Quebec release, every component offered the same set. [VID Akpc0xarW6s 94:26]

![The handler picker, opened from a custom component. The step "Select a response" shows handler groups and filter chips.](../images/req-ch06-02.jpg)

Labels changed between releases. The table gives the label on the instance first, then older labels.

| Handler label | Older or other labels | Stored as | Event API name | Event sys_id |
|---|---|---|---|---|
| Set client state parameter | Update client state parameter | `EVENT` | `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED` | `32408b42ff7a10109046e490703bf176` |
| Open page or URL | Link to destination | `EVENT` through a relay | `sn_canvas_core.NAV_ITEM_SELECTED` | `8b82bf18e5276c8e423b6e4e0889b463` |
| Add parameters to URL | Add/update parameters to URL | `EVENT` through a relay | `sn_canvas_core.CONTENT_UPDATED` | `75f3815fb0d9c38bb6df1626a0f284c4` |
| Open or close modal dialog | Open modal, Close modal (Quebec) | `EVENT` through a relay | `sn_canvas_core.MODAL_SELECTED` | `882eed4091382d3a41f1bb3f382ae089` |
| Add alert notifications | Add alert notification | `EVENT` | `sn_uxf_page.NOW_UXF_PAGE#ADD_NOTIFICATIONS` | `49fe7d575f983bb3f8eea3fa8d40694c` |
| Remove alert notifications | | `EVENT` | `sn_uxf_page.NOW_UXF_PAGE#REMOVE_NOTIFICATIONS` | `1ec283e2d558a88b2ffcb09147b04e70` |
| Clear alert notifications | | `EVENT` | `sn_uxf_page.NOW_UXF_PAGE#CLEAR_NOTIFICATIONS` | `e1270f814da9399ec7c51a2cf36ecfa8` |
| Set loading state | | `EVENT` | `sn_uxf_page.NOW_UXF_PAGE#SET_LOADING_STATE` | `0404f68486f1baab1dc7ef2a27a3de50` |
| Viewport load request | UXF Macroponent Viewport Load Requested | `EVENT` | `sn_uxf.MACROPONENT_VIEWPORT_LOAD_REQUESTED` | `f49aa75023071010b1e3c50947bf65de` |
| Open popover | | `EVENT` | `sn_uxf.MACROPONENT_POPOVER_OPEN_REQUESTED` | `f8988b50c3602110ebed34897940dd57` |
| Set focus on | | `EVENT` | `sn_uxf.MACROPONENT_FOCUS_ELEMENT_REQUESTED` | `e94be7ee9fc4121064726021580a1c36` |
| Focus parent page | | `EVENT` | `sn_uxf.MACROPONENT_FOCUS_PARENT_REQUESTED` | `13c78a849f10121064726021580a1cfe` |
| Add event tracking | | `EVENT` | `sn_uxf.MACROPONENT_TRACK_USAGE_REQUESTED` | `66375ab240edff20524ba9b56584fad0` |
| Measure interaction time | | `EVENT` | `sn_uxf.MACROPONENT_TIME_TO_IDLE_MEASUREMENT_REQUESTED` | `90e07d6743000210eb8b21c256b8f291` |
| Screen Status Changed | Screen status changed to dirty | `EVENT` | `sn_canvas_core.SCREEN_STATUS_CHANGED` | `f71f58643791ec0183da148626eb757d` |
| Screen Close Confirmed | | `EVENT` | `sn_canvas_core.SCREEN_CLOSED_CONFIRMED` | `d4c3209ef757fc21350ea825c8189028` |
| Form Header Updated | | `EVENT` | `sn_canvas_core.FORM_UPDATE_HEADER` | `de3df583c720101072b211d4d8c26023` |
| USER_PREF_UPDATED | User preference updated | `EVENT` | `sn_canvas_core.USER_PREF_UPDATED` | `ad55cc4c536910105a20ddeeff7b12bb` |
| Close dialog, Set dirty state, Set heading | dialog handlers; the link to modeless dialogs is not confirmed | `EVENT` | `sn_uxf.UXF#CLOSE_DIALOG_REQUEST`, `sn_uxf.UXF#DIRTY_DIALOG_REQUEST`, `sn_uxf.UXF#SET_DIALOG_HEADING_REQUEST` | `19943fa6ff1b2210b8b2ffffffffff0b`, `fe333b66ff1b2210b8b2ffffffffff3e`, `ff972f66ffd72210b8b2ffffffffffb9` |
| Execute - Client script | Scripts, Execute client script | `CLIENT_SCRIPT` | none | none |
| `<data resource>` Refresh | | `DATABROKER_OP`, `REFRESH` | none | none |
| `<data resource>` Execute | | `DATABROKER_OP`, `EXECUTE` | none | none |
| `<controller>` operation | for example the form controller's field set value | `DATABROKER_OP` | none | none |
| `<handled event>` | Page-level event handlers | `EVENT` | `<scope>.<event_name>` | the app's own row |

All event names, labels and sys_ids in this table are [PDI]. The "Stored as" column is [GH] and [SHARE]. The older labels are from videos and docs. [DOC] [VID Akpc0xarW6s 52:44] [VID P_y1r0GncR4 31:13]

A row in `sys_ux_event` proves that the event exists. It does not prove that the picker shows it on every page. Test B1-07 read the picker contents for one page on UI Builder 30.1.12. [TEST] Section 6.11.13 lists them. Other pages and other shells can show other entries.

The docs also name "Breadcrumb URL changed" as an inherited handler, with no description. [DOC] One video names an "Open record" handler. [VID yZVH38ikxcg 8:47] Neither is matched to an event row here. [UNSURE] The list of test B1-07 has neither entry. [TEST]

Now Assist can configure three handlers: Link to destination, Open or close modal dialog and the viewport load request. [DOC]

### 6.11.1 Set client state parameter

Event: `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED`. Description: "Make updates to an existing client state parameter or define and set value to a new client state parameter". [PDI]

| Payload key | Label | Type |
|---|---|---|
| `propName` | Client State Parameter Name | string |
| `value` | New Value | string in the schema. Real payloads hold any JSON value |

[PDI]

Dialog fields: "Client state parameter name" and "Value to use after triggering event". The picker shows only the parameters of the current page. [VID 5M5nXTmNZS4 0:00] [VID qG32iNGKDg8 2:27]

This is the most used event target: 221 targets in the Share files and 40 in the GitHub apps. [SHARE] [GH]

Three stored forms: [SHARE]

```json
"payload":{"type":"JSON_LITERAL","value":{"propName":"codeSearchInProgress","value":true}}
```

```json
"payload":{"type":"MAP_CONTAINER","container":{"propName":{...},"value":{...}}}
```

```json
"payload":{"script":{"apiVersion":"1.0.0","controllerElementId":null,
   "inlineScript":"function evaluateEvent({api, event}) {...return {propName: \"selectedItem\", value: favEditorItem};}",
   "scriptSysId":null,"target":null},"type":"CLIENT_TRANSFORM_SCRIPT"}
```

Counts in the Share files: literal 85, bound 67, scripted 69. [SHARE]

Values that videos bind: `@payload.value`, `@payload.sys_id`, `@item.value.sys_id.value`, a NOT of a state value, and a script that returns the time. [VID lzUVJGqse2E 3:16] [VID cXkMWtMmHL8 31:08] [VID T4s4rCz5iVw 45:50]

The usual no-code chain: Input event "Input value set", then this handler, with the new value bound to the payload value. [VID ELScILWb-LA 1:40]

Test UIBT-24 wrote this handler by hand with three payload forms. All three set the state. [TEST] The forms are a `JSON_LITERAL`, a `MAP_CONTAINER` with a `STATE_BINDING` value, and a `CLIENT_TRANSFORM_SCRIPT` with an inline `evaluateEvent` function. The script form needs no second copy of the code in `clientTransformScript`. Chapter 4, section 4.5.2, has the shapes.

### 6.11.2 Open page or URL (Link to destination)

Event: `sn_canvas_core.NAV_ITEM_SELECTED`. Label "Open page or URL". Description "To trigger screen navigation". [PDI] A second row with the same `event_name` exists in the scope `global`. Its label is "Link to destination" and its sys_id is `479e5a80536230106d43ddeeff7b1266`. [PDI]

| Payload key | Label | Type | Meaning |
|---|---|---|---|
| `route` | Route type | string | Route name from `sys_ux_app_route` |
| `fields` | Route fields | json | Required parameters of the route |
| `params` | Optionals parameters | json | Optional parameters of the route |
| `redirect` | Remove previous URL from browser history | boolean | |
| `passiveNavigation` | Load in background (advanced) | boolean | "Option to load record in background" |
| `title` | Title (advanced) | string | "Name of tab and browser title" |
| `multiInstField` | Multi-instance field (advanced) | string | Names the route field that allows several instances of a new record |
| `targetRoute` | Sub-navigation route (advanced) | string | "Entering "current" opens a record in a sub-tab" |
| `external` | External URL object | json | `{url, target}`. `target` defaults to `_blank` |
| `navigationOptions` | Navigation Options object | json | `{navigateExternal, targetWindowRef, windowOptions}` |

[PDI]

![The Configure step of the handler "Open page or URL". The page `home` is selected. It has no URL parameters, so no parameter inputs show.](../images/req-ch06-03.jpg)

The `global` row has the first nine keys. It lacks `navigationOptions`. [PDI] Relay rows in older exports also have nine. [GH] Real relay rows on the instance have all ten keys, with `navigationOptions` as the tenth (test UIBT-34). [TEST] [PDI]

Rule: required page parameters go under `fields`. Optional page parameters go under `params`. The key is the parameter name. A missing required parameter gives an error. [VID d12QpbiARCs 10:30] [VID Y8gfGxmj-zM 42:00]

Dialog: "Select destination" offers a page of the experience or an external URL. After the author picks a page, its parameters appear as inputs. [VID xEb6-E0Xk1w 39:24] A newer picker has a guided mode with "Open in new tab" and an Advanced mode. [VID 5c1Jn3ZhxgI 20:48]

Script mode starts from this template: [DOC]

```js
return {
    route: null, /* Page route, e.g. 'record' */
    fields: null, /* Required params, e.g. {"table":"incident","sysId":"X"} */
    params: null, /* Optional params, e.g. {"selectedIndex" : 1} */
    redirect: null,
    passiveNavigation: null, /* Load in background, e.g. 'false' */
    title: null,
    multiInstField: null,
    targetRoute: null,
    external: null
};
```

(The source has question marks as comments on `redirect`, `targetRoute` and `external`. This chapter leaves them out.)

A script-mode example, reconstructed from a video:

```js
function evaluateEvent({api, event}) {
    return {
        route: 'list-item',
        fields: { table: event.payload.params.table },
        params: { queryFilter: event.payload.params.query },
        redirect: null, passiveNavigation: null, title: null,
        multiInstField: null, targetRoute: null, external: null
    };
}
```
[VID m2b6L9BL5ns 10:30] (route and key names [UNSURE])

Common no-code mapping: List "Row clicked", then this handler, with `table` bound to `@payload.table` and `sysId` bound to `@payload.sys_id`. The payload key has an underscore. The page parameter is `sysId`. [VID jPsoEgePh_I 36:43] [VID 7oKVhkdLDqE 25:48]

This handler does not act on the page alone. It goes through a relay event and the variant (section 6.12).

Limits and gotchas:

- An external URL must start with `https://`. The platform added a bare host name to the end of the instance URL. [VID hQPiCLRBzz0 12:07]
- Required route fields must be under `fields`. Test UIBT-121 sent the two required values of the route `record` under `params`, with `fields` = `null`. On the Workspace App Shell nothing happened: no navigation and no error. [TEST] One video filled a required `table` parameter under `params`, and the navigation still worked. [VID 4RE0EzG6bjk 11:36] The video may be out of date, or it may show another shell.
- One speaker says a key in the payload makes the target replace the current page. Without it, the target opens in a new workspace tab. The notes do not give the key name. [VID D_1qP3bbP34 52:24] Test UIBT-121 did not find such a key. `redirect`, `passiveNavigation`, `title` and `navigationOptions.replace` did not replace the tab. [TEST] [UNSURE for other keys]

**The payload keys, one by one (test UIBT-121).** Ten buttons sent a ten-key payload to `sn_canvas_core.NAV_ITEM_SELECTED` on the Workspace App Shell. The target was the route `record` with the required fields `table` and `sysId`. Keys that the row does not name were `null`. [TEST]

| Payload | Result |
|---|---|
| `route` `record`, `fields` {`table`, `sysId`} | The URL is `/record/incident/<id>`. The record opens in its own workspace tab. The tab of the page stays. |
| The two required values under `params`, `fields` `null` | No navigation, no error |
| + `redirect` `true` | As the first row |
| + `targetRoute` `"current"` | The URL is `/<current route>/sub/record/incident/<id>`. The record opens as a sub-tab of the current tab. |
| + `multiInstField` `"sysId"` | The same sub-tab URL |
| + `passiveNavigation` `true` | Nothing visible. URL and tab stay. |
| + `navigationOptions` `{"replace":true}` | As the first row |
| + `navigationOptions` `{"navigateExternal":true,"target":"_blank"}` | The shell calls `window.open(<record URL>, '_blank', '')`. The workspace stays on the page. |
| `route` `null`, `external` `{"url":"https://..."}` | The shell calls `window.open(<url>, '_blank', 'noreferrer')`. The workspace stays on the page. |
| + `title` | As the first row |

The same test checked the URL form of an optional parameter. `/params/selectedTabIndex/4`, `/params/selected-tab-index/4` and `/params/SelectedTabIndex/6` all fill the parameter `selectedTabIndex`. The address bar keeps the form that was typed. [TEST]
- The handler does nothing when the destination was not really selected. Open it again and check that the route name shows. [VID M7AHY6ZNamk 3:14]
- One Xanadu report: form mode opened the page but passed no parameters. Script mode worked. [VID m2b6L9BL5ns 9:48]
- A link component's own link property wins over this handler. [DOC]
- Copies of page templates hold "Link to destination Relay" handlers that do not work. They still show the right `@payload.*` values. [DOC]
- A script-mode body failed until the speaker removed a semicolon after the returned expression. [VID qZfch57NrbY 32:17]

### 6.11.3 Add parameters to URL

Event: `sn_canvas_core.CONTENT_UPDATED`. Description: "To communicate changes in content and update url(No navigation)". [PDI]

| Payload key | Label | Type |
|---|---|---|
| `params` | Parameters | json object. The schema names `selectedIndex` as a sample property |

[PDI]

Docs sample: `{ "selectedTabIndex" : 0 }`. [DOC] Platform scripts fire it with `api.emit('CONTENT_UPDATED', {params: {...}})` (section 6.5.3). [PDI]

### 6.11.4 Open or close modal dialog

Event: `sn_canvas_core.MODAL_SELECTED`. Description: "To show/hide modal". [PDI]

| Payload key | Label | Type | Notes |
|---|---|---|---|
| `modalId` | Modal | string | "Select an available modal dialog" |
| `headerLabel` | Header Label | string | Title of the modal, read by screen readers |
| `showModal` | Open modal dialog | boolean | Default `true` in the schema |
| `preserveState` | Preserve modal state | boolean | Default `false`. When true, the modal content keeps its state. Without it, a Custom modal puts the old properties of its content back when it closes (chapter 7, section 7.14.5) |
| `displayOptions` | Display options (advanced) | json | For example `{ "size": "lg" }`. For a bare modal: `{ "disableDismiss": true }`, `{ "enableFullscreenInMobile": true }` |
| `bare` | Use bare modal | boolean | "Hide padding" |
| `viewportElementId` | Viewport ID | string | Shown disabled |
| `viewportRoute` | Viewport Route | string | Shown disabled |
| `viewportFields` | Viewport Fields | json | Required fields of the viewport content |
| `viewportParams` | Viewport Params | json | Optional parameters of the viewport content |

[PDI]

The `modalId` value is a selector on the component id:

```json
{"bare":false,"displayOptions":null,"headerLabel":"Select an App",
 "modalId":"[component-id$='select_app_modal']","preserveState":false,"showModal":true,
 "viewportElementId":null,"viewportFields":null,"viewportParams":null,"viewportRoute":null}
```
[SHARE]

Older payloads have seven keys: `bare`, `displayOptions`, `modalId`, `showModal`, `viewportElementId`, `viewportFields`, `viewportRoute`. [GH]

One handler opens and closes. The "Open modal dialog" toggle on means open. Off means close. [VID 9cmCOxE2gaY 38:40] A submit button often has two handlers: run a script, then close the modal. [VID ak2cGXClaJ0 36:57] In the Quebec release there were separate "Open modal" and "Close modal" handlers that asked for a modal instance id. [VID Akpc0xarW6s 60:01]

This handler also goes through a relay event (section 6.12).

When an author deletes a modal, the "open modal" handler on a button stays behind. Delete it and add a new one. [VID 9pZ3WQDjwVs 5:08]

Test UIBT-35 wrote this handler by hand. [TEST] The page had a relay row `MODAL_SELECTED_RELAY_<page sys_id>` in `dispatched_events`. A button had an `EVENT` target to the relay. The payload had `modalId` = `[component-id$='custom_modal_1']`, `showModal` = `true` and a `headerLabel`. `sys_ux_screen.event_mappings` mapped the relay to `sn_canvas_core.MODAL_SELECTED` (sys_id `882eed4091382d3a41f1bb3f382ae089`) with ten pass-through keys. The modal opened. The same relay with `showModal` = `false` closed it. Chapter 7, section 7.14, has the modal node.

**Open a modal from a script, a timer or an include.** [TEST] Tests PV110-T13 and PV110-T14 used the same relay with `api.emit`. A window opened when the time of the game was over, with nobody pressing a button. It needs the three things of section 6.5.3: the `sys_ux_event` row, its sys_id in `dispatched_events` and the screen mapping to `sn_canvas_core.MODAL_SELECTED`. The function in the include of PV110-T13:

```js
function resultWindow(showModal) {
  api.emit('MODAL_SELECTED_RELAY_f87ec2d361ef4ef9b51aefdf91071bd0', { bare: null, displayOptions: null,
    headerLabel: showModal ? 'Time is up' : null, modalId: "[component-id$='result_modal']",
    preserveState: null, showModal, viewportElementId: null, viewportFields: null,
    viewportParams: null, viewportRoute: null });
}
```

`resultWindow(false)` closes the window. This form has a fault. When a script closes the window and changes a state that the window shows in the same run, the text in the window can keep the old value (second run of PV110-T13). [TEST] Send `preserveState` `true` with the request that opens the window, and the fault is gone (test PV110-PROBE; chapter 7, section 7.14.5). [TEST] Opening a window that is open already puts a second one over it (section 6.6.2).

**The four viewport keys work only through a relay.** In test OPS-1 a button sent `sn_canvas_core.MODAL_SELECTED` itself, with `viewportElementId` and `viewportRoute` filled. The window opened and said "No content available." [TEST] The runtime code reads the four viewport keys only when the event name contains `MODAL_SELECTED_RELAY`. Stock pages use another way: they first send the viewport load request (section 6.11.7), then open the modal. [PDI] We did not record a run of either form in a window. [UNSURE]

**One button that runs a script and sometimes opens a window (test AD2027).** One press event has two targets: a client script, and the open event of a Custom modal with a `conditional` on a state value. While the value was `true`, the window opened. [TEST AD2027] While it is `false`, only the script should run. That half ran only outside the instance, in a stand-in page. [UNSURE]

### 6.11.5 Add, remove and clear alert notifications

Event: `sn_uxf_page.NOW_UXF_PAGE#ADD_NOTIFICATIONS`. Description: "Add notifications to the page level notification list." The payload has one key, `items`, an array of notification objects. [PDI]

Schema of one item: [PDI]

| Key | Type | Values |
|---|---|---|
| `id` | string | Label "Alert ID" |
| `status` | string | `critical`, `high`, `moderate`, `warning`, `info`, `positive`, `low` |
| `icon` | string | Icon name |
| `content` | string, translatable | Label "Message" |
| `header` | string | |
| `expanded` | boolean | |
| `showShadow` | boolean | |
| `enableFocus` | boolean | |
| `action` | object | `type`: `dismiss`, `acknowledge` or `open`; `href`; `label` |
| `autoDismiss` | object | `enabled` (boolean), `timeout` (number) |
| `configAria` | object | Accessibility properties (ARIA, Accessible Rich Internet Applications) |
| `textLinkProps` | object | `label`, `href`, `variant` (`primary`, `secondary`), `iconStart`, `iconEnd`, `underlined`, `opensWindow`, `download`, `configAria` |

Real scripts also pass `content` as an object: `{type: 'html', value: …}` or `{type: 'string', value: …}`. [PDI] [DOC]

A stored `EVENT` target is a different case. Test UIBT-101 wrote a plain string in the key `content` of a `JSON_LITERAL` payload. The alert showed the text. Then a Save in UI Builder rewrote the value to `translate(UIBM T101 alert)`. After the Save the alert showed that text, with the word `translate`. [TEST] So a plain string in this translatable key does not survive a UI Builder Save. Write the payload in the form that UI Builder writes. The test did not find which form that is. [UNSURE]

```js
api.emit("NOW_UXF_PAGE#ADD_NOTIFICATIONS", { items: [{
    id: "submitCommentAlert", status: "info", icon: "info-circle-outline",
    content: "Comment posted.", action: { type: "dismiss" } }] });
```
[SHARE]

The sources disagree on the item shape. The docs sample for the handler is `{"type" : "info", "message" : "Info message", "id" : "optionalID"}` with types `info`, `warning` and `error`. [DOC] Videos from 2021 show `[{ "type": "info", "message": "hey this worked" }]` working. [VID lWDXcAZCqfM 2:00] The event schema and platform scripts use `status` and `content`. [PDI] A later video names `id`, `status`, `icon` and `content` as the handler fields. [VID h24e-6Db9Y8 10:17] Test UIBT-144 settled it: both shapes are accepted in a stored target. [TEST] The test wrote three hand-made `EVENT` targets for `sn_uxf_page.NOW_UXF_PAGE#ADD_NOTIFICATIONS`.

| Payload | What showed |
|---|---|
| `JSON_LITERAL` `{items:[{id, status:"info", icon, content:"...", action:{type:"dismiss"}}]}` | blue info alert with the text and a close button |
| `JSON_LITERAL` `{items:[{type:"warning", message:"...", id}]}` | yellow warning alert with the text and a close button |
| the builder shape: `MAP_CONTAINER` > `items` `LIST_CONTAINER` > `MAP_CONTAINER` with `content` (`TRANSLATION_LITERAL`), `header`, `icon`, `status` "positive" | green alert with bold header and text, and no close button |

So the `type`/`message` item got a close button by itself. The builder shape with no `action` key got none. Three alerts at once are stacked under a bar "Show alerts" / "Dismiss All". [TEST] The page property `alert_auto_dismiss_config` decides whether an alert of a status goes away by itself (test UIBT-137, chapter 17c, F-WSP-038). [TEST]

Test T4 of prompt v1.0 (2026-11-29) used `status` = `success`, which is not in the schema list above. [TEST] The alert showed the text with a check icon, in a neutral outlined look, not green. The detail is in `tests/prompt-v1/T4/A/result.md`. Test PV110-T4 saw the same white box on both paths. [TEST] For a green alert use `positive`, as the builder shape in the table does. Round 2 of PV110-T4 sent `status` = `positive` with `icon` = `circle-check-outline`, and the alert was green on both paths. [TEST] The rerun of test T4 with prompt v1.1 showed `status` = `warning` with an empty `icon` as a yellow alert with no icon. [TEST] The detail is in `tests/prompt-v1.1/T4/A/result.md`. The rerun of test T4 with prompt v1.2 showed `status` = `critical` as a red message. [TEST] The detail is in `tests/prompt-v1.2/T4/A/result.md`.

Test T12 of prompt v1.2 (2026-11-29) sent this event with `api.emit('NOW_UXF_PAGE#ADD_NOTIFICATIONS', {items: [...]})` from a page client script. [TEST] It worked in four scopes: Global, a named global app, an `x_` app from an update set, and a Fluent `x_` app. So the event is not only for Global pages. The item had `status` = `info` and `icon` = `circle-info-outline`. It showed a light blue banner at the top centre of the page, with an info icon and a dismiss X. A second click sent the same notification `id` while the first banner still showed. The page still had one banner, not two (tested on the Global page). The detail is in `tests/prompt-v1.2/results-T12.md`.

[TEST] The text alone has the same effect. In prompt v1.9 test T4 (2026-11-30, both paths), a second empty Save sent a message with the same text as the red message already on screen. The page did not add a second `now-alert`; the same element stayed, so the user saw no change. Close the first message before you check the second one (`tests/prompt-v1.9/results-T4.md`).

A user can dismiss an alert only when `action.type` is `dismiss`. [VID h24e-6Db9Y8 11:07] The value must be an array. The handler rejected an object without array brackets. [VID ak2cGXClaJ0 45:06]

`sn_uxf_page.NOW_UXF_PAGE#REMOVE_NOTIFICATIONS` takes `items`, an array of objects with `id`. `sn_uxf_page.NOW_UXF_PAGE#CLEAR_NOTIFICATIONS` takes no payload and clears all notifications. [PDI]

In stored targets, `event.sysId` for the add event is `49fe7d575f983bb3f8eea3fa8d40694c` on 3 targets and `null` on 5. For remove and clear it is `null`. [SHARE]

A `global` row named `NOW_UXF_PAGE#ADD_NOTIFICATIONS` also exists, with empty `props` (sys_id `5ba3b6f2835022102896518d022bc043`). [PDI]

### 6.11.6 Set loading state

Event: `sn_uxf_page.NOW_UXF_PAGE#SET_LOADING_STATE`. Description: "Option to display loading state". [PDI]

| Payload key | Label | Type | Notes |
|---|---|---|---|
| `loading` | Loading | boolean | Default `false` |
| `label` | Loading text | string | "Text shown below the loading indicator icon" |
| `action` | Action button | string | "Label for the action button" |
| `nonBlocking` | Non blocking | boolean | Default `false` |

[PDI]

A usual pair: set `loading` to true on the click, and to false on the data resource's "Operation succeeded" event. [VID 9pZ3WQDjwVs 10:57] When the user clicks the action button, the page fires `sn_uxf_page.NOW_UXF_PAGE#LOADER_ACTION_CLICKED`. Test UIBT-144 confirms it. [TEST] The click fires `NOW_LOADER#ACTION_CLICKED` and `NOW_UXF_PAGE#LOADER_ACTION_CLICKED`, both with `{action:"<the action text>"}`. The click does NOT end the loading state. The loader stays until a handler sets `loading` to false. [TEST]

The test ran three hand-written targets for the event. [TEST]

| Payload | What showed |
|---|---|
| `{loading:true, label, action:"UIBM T144 stop", nonBlocking:false}` | The page is greyed out. A spinner, the label and a button with the action text show. |
| `{loading:true, label, nonBlocking:true}` | A thin progress bar shows at the top edge of the page. The page stays usable. No label shows. |
| `{loading:false, nonBlocking:false}` | Ends both kinds. |

The page also fires `NOW_UXF_PAGE#LOADING_STATUS_CHANGED`. Its payload has the lists `loaders_blocking` and `loaders_non_blocking`. [TEST]

### 6.11.7 Viewport load request

Event: `sn_uxf.MACROPONENT_VIEWPORT_LOAD_REQUESTED`. Label "Viewport load request". [PDI]

| Payload key | Label | Type |
|---|---|---|
| `viewportElementId` | Select a viewport | string |
| `route` | Viewport Route | choice |
| `fields` | Viewport Fields | json |
| `params` | Optionals Parameters | json |

[PDI]

```js
api.emit('MACROPONENT_VIEWPORT_LOAD_REQUESTED', {
    viewportElementId: 'viewport_1',
    route: 'ai-worker'
});
```
[PDI]

The docs name the handler "UXF Macroponent Viewport Load Requested" and say to set `viewportElementID`, for example `"viewport_1"`. [DOC] The schema key is `viewportElementId`. [PDI]

Test UIBT-12 wrote this event by hand as a target under `MACROPONENT_READY` in `internal_event_mappings`. [TEST] The event part of the target was:

```json
"event":{"apiName":"sn_uxf.MACROPONENT_VIEWPORT_LOAD_REQUESTED",
 "sysId":"f49aa75023071010b1e3c50947bf65de",
 "payload":{"type":"CLIENT_TRANSFORM_SCRIPT","script":{"apiVersion":"1.0.0",
   "controllerElementId":null,
   "inlineScript":"function evaluateEvent({api, event}) { return { viewportElementId: \"viewport_1\", route: \"child\", fields: null, params: null }; }",
   "scriptSysId":null,"target":null}}}
```

With this target the nested page showed at the URL of the parent page. `fields` and `params` may be `null`. The shape comes from store pages. Chapter 7, section 7.12.1, has the full result.

**One sub-page under two parents.** [TEST] In test OPS-1 one sub-page had two `sys_ux_screen` rows, each with another `parent_macroponent`. Under the first parent it loaded. Under the second parent the viewport said "No content available." with no error. The fix was one `sys_ux_macroponent`, one `sys_ux_screen` and one route for each parent. The two `sys_ux_screen` rows are the likely cause. We did not test them alone. [UNSURE]

### 6.11.8 Open popover and focus handlers

`sn_uxf.MACROPONENT_POPOVER_OPEN_REQUESTED` has the label "Open popover". Payload keys: `popoverElementId` ("Popover"), `popoverTargetElementId` ("Popover Target") and `popoverTriggerElement` ("Popover Trigger Element"). [PDI] A stored target uses the selector form `"[component-id$='reference_info_popover']"`. [GH] Test B1-07: the builder writes the same selector form in `popoverElementId`. [TEST] In test AD2027 this event opened a popover at the pressed button, with `null` for the two other keys. [TEST AD2027] Chapter 7, section 7.14.6, has the details.

`sn_uxf.MACROPONENT_FOCUS_ELEMENT_REQUESTED` has the label "Set focus on". Its payload key is `elementId`. `sn_uxf.MACROPONENT_FOCUS_PARENT_REQUESTED` has the label "Focus parent page" and no payload. [PDI] [DOC]

**Focus in a real page (test OPS-1).** [TEST]

- When a press hides its own button, the focus is lost. This came from a run of the page scripts outside the browser. [PDI]
- `helpers.timing.setTimeout(() => helpers.focus('<elementId>'), 100)` puts it on the next button. The wait gives that button time to show. The focus went to the right button each time in a full run.
- A mouse click on a clickable card does not give the card the focus. After Tab, Enter works on it.
- A Heading cannot take the focus. This comes from a read of the component code. [PDI]
- `helpers.focus` also reaches an input field in a Container of 1 by 1 pixel with `opacity` 0. It worked 300 ms after `MACROPONENT_READY`, with no click first (section 6.19.11). [TEST PONDLIGHT]

### 6.11.9 Screen status changed

Event: `sn_canvas_core.SCREEN_STATUS_CHANGED`. Description: "To communicate the screen changes to chrome". [PDI]

Payload keys: `screenKey`, `status`, `title`, `icon`, `message`, `isDirty` ("Screen is dirty"), `hasError`, `hasUpdate`, `dirtyModalId`, `tooltipPreview`, `color` ("Tab color"), `highlightedValue`, `clearStyles`, `secondaryTitle` and `closeIfCleanNotifications`. [PDI]

The description of `closeIfCleanNotifications` names one more status value: `attempt_close_if_clean`. [PDI] The docs name the status values `inserted`, `deleted`, `saved` and `closed`. [DOC]

The docs describe a handler "Screen status changed to dirty" with a check box "Screen is dirty". [DOC] On UI Builder 30.1.12 the entry is "Screen Status Changed". Test B1-07: its form writes these 15 keys through a relay. [TEST] Test UIBS-41 ticked **Advanced > Screen is dirty**. The builder writes `"isDirty": true` in the payload of `SCREEN_STATUS_CHANGED_RELAY_<mp>`. The other 14 keys stay `null`. [TEST]

**Set and clear the unsaved mark in one place (test OPS-1).** [TEST] `helpers.screen.updateStatus({ isDirty: true })` puts a dot on the tab, and the browser asks before the page closes. A later `isDirty: false` from another component did not clear the dot. The runtime code keeps the mark under the component that began the chain of events. [PDI] So the same event must set the mark and clear it. The game does both in one script that runs on an event of the page, `MACROPONENT_VIEWPORT_LOAD_COMPLETED`:

```js
helpers.screen.updateStatus({ isDirty: isOn() || isUnsaved() });
```

After this change the dot went away when the score was saved.

### 6.11.10 Add event tracking and Measure interaction time

`sn_uxf.MACROPONENT_TRACK_USAGE_REQUESTED` has the label "Add event tracking" and the description "Monitor and record user interactions". [PDI]

| Payload key | Label | Type |
|---|---|---|
| `event` | Event Name | string |
| `value` | Event Data | json. The schema names `applicationId`, `businessObjectiveId`, `navigatingTo`, `page` and `type` |

[PDI]

In form mode the handler takes static values only. Script mode builds the data from the event payload. [VID nJF6zyjL0M0 25:55] One video's reconstructed script returns the keys `name` and `data`. The schema keys are `event` and `value`. [PDI] Test B1-07: the builder writes the keys `event` and `value`. [TEST] The video text is not exact. Test UIBT-144 ran a hand-written target with a static `JSON_LITERAL` `{event:"UIBM T144 tracked", value:{type, page}}`. The page dispatched the event with `event`, `value` and `__uxfCompositionElId` (the screen sys_id). Nothing visible happened, and no network request left the browser in 6 seconds. [TEST] Script mode was not tested. [UNSURE]

The sources do not show where the platform stores a tracked event. The table `sys_uxa_event` has the label "Usage Insights Event". It has 0 rows on the instance. [PDI] After the tracked event of test UIBT-144 the table still had 0 rows, 4 minutes later and again about 10 minutes later. [TEST] So the link from this handler to that table is not confirmed. The event may need a Usage Insights set-up. [UNSURE] Chapter 16 (section 16.15) lists the usage tables.

`sn_uxf.MACROPONENT_TIME_TO_IDLE_MEASUREMENT_REQUESTED` has the label "Measure interaction time". Its payload keys are `name` and `data`. [PDI] A hand-written target with `{name, data:{a:1}}` dispatched the event (test UIBT-144). Nothing visible happened and no network request followed. [TEST]

All eight hand-written targets of test UIBT-144 used the 10-key target shape of the builder with `type` "EVENT". The ids `eventMappingId` and `targetId` were plain texts made by hand, for example "uibmT144mapping1". The insert filled `sys_ux_macroponent.required_translations` with the button labels. [TEST]

### 6.11.11 Execute client script

Stored as a `CLIENT_SCRIPT` target (section 6.10.4). The picker shows the scripts of the current page. [PDI]

### 6.11.12 Data resource and controller operations

Stored as `DATABROKER_OP` targets (section 6.10.6). The picker shows Refresh for a read data resource and Execute for one that changes data. [VID cHo_uWPeoec 33:40]

One video puts three handlers on one click: Execute a create, then two Refresh handlers. [VID 1Hcr4odti6A 47:34]

### 6.11.13 The handler catalogue of UI Builder 30.1.12 (test B1-07)

Tests B1-07, B1-08 and B1-13 ran on dev435256 on 2026-11-28. [TEST] They are interactive sweeps. The tester added each handler in the editor and clicked Save. Then the tester read the rows. So this section says what the builder writes. No handler was run. The sweeps prove nothing about runtime behaviour.

Test B1-07 put 30 handlers on one Button. Test B1-08 put 14 more on a second page. The full table with every payload is in `tests/uibt/B1-07/handlers.md`. The file `tests/uibt/B1-07/handlers.json` holds the same data with the screen targets.

#### The list "Add event handler"

The dialog showed these groups for a Button: Most used (2), Notifications (3), URL (1), Overlays (3), Other (14) and UI interactions (13). After them it showed one group for each data resource. A group "Client Scripts" shows when the page has a client script. A group "Modeless dialog" (5) shows when the page has a modeless dialog. The list had no handled event entry, because the page had no handled event.

The list has no entry "Link to destination". The entry is "Open page or URL". The list of this page had no entry "Breadcrumb URL changed" and no entry "User preference updated". Section 6.11 said that the picker contents of a page are not in the notes. This list answers that for one page of one experience.

`<mp>` is the `sys_ux_macroponent.sys_id` of the page. "Relay" means that the target on the component names a relay event. "Direct" means that the target names the real event or operation. Every payload is one `JSON_LITERAL`, except where the table says another type.

| Label in the editor | Group | Target `type` | Event name or operation | Relay or direct | Payload keys that the builder wrote |
|---|---|---|---|---|---|
| Set client state parameter | Most used | `EVENT` | `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED` | direct | `propName`, `value` |
| Open page or URL | Most used | `EVENT` | `global.NAV_ITEM_SELECTED_RELAY_<mp>`; the screen maps it to `sn_canvas_core.NAV_ITEM_SELECTED` | relay | `external`, `fields`, `multiInstField`, `navigationOptions`, `params`, `passiveNavigation`, `redirect`, `route`, `targetRoute`, `title` |
| Add alert notifications | Notifications | `EVENT` | `sn_uxf_page.NOW_UXF_PAGE#ADD_NOTIFICATIONS` | direct | a `MAP_CONTAINER` with `items`; `items` is a `LIST_CONTAINER` of `MAP_CONTAINER` values with `content`, `header`, `icon`, `status` |
| Remove alert notifications | Notifications | `EVENT` | `sn_uxf_page.NOW_UXF_PAGE#REMOVE_NOTIFICATIONS` | direct | `items` |
| Clear alert notifications | Notifications | `EVENT` | `sn_uxf_page.NOW_UXF_PAGE#CLEAR_NOTIFICATIONS` | direct | none (`{}`) |
| Add parameters to URL | URL | `EVENT` | `global.CONTENT_UPDATED_RELAY_<mp>`; the screen maps it to `sn_canvas_core.CONTENT_UPDATED` | relay | `params` |
| Open or close modal dialog | Overlays | `EVENT` | `global.MODAL_SELECTED_RELAY_<mp>`; the screen maps it to `sn_canvas_core.MODAL_SELECTED` | relay | `bare`, `displayOptions`, `headerLabel`, `modalId`, `preserveState`, `showModal`, `viewportElementId`, `viewportFields`, `viewportParams`, `viewportRoute` |
| Open popover | Overlays | `EVENT` | `sn_uxf.MACROPONENT_POPOVER_OPEN_REQUESTED` | direct | `popoverElementId`, `popoverTargetElementId`, `popoverTriggerElement` |
| Viewport load request | Overlays | `EVENT` | `sn_uxf.MACROPONENT_VIEWPORT_LOAD_REQUESTED` | direct | `fields`, `params`, `route`, `viewportElementId` |
| CHAT_SCREEN_ACTION_TO_APP_SHELL | Other | `EVENT` | `global.CHAT_SCREEN_ACTION_TO_APP_SHELL_RELAY_<mp>`; the screen maps it to `sn_app_shell_aw.CHAT_SCREEN_ACTION_TO_APP_SHELL` | relay | `chatRenderedPayload` |
| Screen Status Changed | Other | `EVENT` | `global.SCREEN_STATUS_CHANGED_RELAY_<mp>`; the screen maps it to `sn_canvas_core.SCREEN_STATUS_CHANGED` | relay | 15 keys: `clearStyles`, `closeIfCleanNotifications`, `color`, `dirtyModalId`, `hasError`, `hasUpdate`, `highlightedValue`, `icon`, `isDirty`, `message`, `screenKey`, `secondaryTitle`, `status`, `title`, `tooltipPreview` |
| Content Items Selected | Other | `EVENT` | `global.CONTENT_ITEMS_SELECTED_RELAY_<mp>`; the screen maps it to `polaris_app_shell.CONTENT_ITEMS_SELECTED` | relay | `items`, `options`, `sysId`, `table` |
| Opens the call dialer | Other | `EVENT` | `global.RECORD#OPEN_CALL_RELAY_<mp>`; the screen maps it to `polaris_app_shell.RECORD#OPEN_CALL` | relay | `fields` (`{"opened":true}`), `iconSelected` (true), `params` (`{}`), `route` ("cti") |
| Refresh Polaris app shell navigator menu | Other | `EVENT` | `global.MENU_MODIFIER#MENU_REFRESH_REQUESTED_RELAY_<mp>`; the screen maps it to `polaris_app_shell.MENU_MODIFIER#MENU_REFRESH_REQUESTED` | relay | `options` |
| Page title update requested | Other | `EVENT` | `global.UNIFIED_NAVIGATION#PAGE_TITLE_UPDATE_REQUESTED_RELAY_<mp>`; the screen maps it to `polaris_app_shell.UNIFIED_NAVIGATION#PAGE_TITLE_UPDATE_REQUESTED` | relay | `bypassExperienceTitle` (false), `label` (""), `url` ("") |
| History event fired from Magellan | Other | `EVENT` | `global.HISTORY_EVENT_FIRED_FROM_MAGELLAN_RELAY_<mp>`; the screen maps it to `polaris_app_shell.HISTORY_EVENT_FIRED_FROM_MAGELLAN` | relay | none (`{}`) |
| Add History Entry | Other | `EVENT` | `global.SN_POLARIS_APPSHELL_ROOT#ADD_HISTORY_ENTRY_RELAY_<mp>`; the screen maps it to `polaris_app_shell.SN_POLARIS_APPSHELL_ROOT#ADD_HISTORY_ENTRY` | relay | `createdString`, `description`, `id`, `label`, `prettyTitle`, `timestamp`, `timestampOffset`, `url` (all "") |
| Add event tracking | Other | `EVENT` | `sn_uxf.MACROPONENT_TRACK_USAGE_REQUESTED` | direct | `event`, `value` |
| Set focus on | Other | `EVENT` | `sn_uxf.MACROPONENT_FOCUS_ELEMENT_REQUESTED` | direct | `elementId` |
| Focus parent page | Other | `EVENT` | `sn_uxf.MACROPONENT_FOCUS_PARENT_REQUESTED` | direct | none (`{}`) |
| Measure interaction time | Other | `EVENT` | `sn_uxf.MACROPONENT_TIME_TO_IDLE_MEASUREMENT_REQUESTED` | direct | `data`, `name` |
| ARIA LIVE UPDATE | Other | `EVENT` | `sn_uxf.SEISMIC_ARIA_LIVE_REGION_UPDATE_REQUESTED` | direct | `message` (""), `replaceContent` (false), `triggers` (""), `type` ("polite") |
| Set loading state | Other | `EVENT` | `sn_uxf_page.NOW_UXF_PAGE#SET_LOADING_STATE` | direct | `action`, `label`, `loading` (false), `nonBlocking` (false) |
| a UI interaction (13 listed, 1 added) | UI interactions | `INTERACTION` | `interaction.sysId` = a `sys_ui_interaction.sys_id` | direct | `interaction.inputValues` (`{}`), `interaction.controllerDependencyMap` (`{}`) |
| a client script of the page | Client Scripts | `CLIENT_SCRIPT` | `clientScript.sysId` = a `sys_ux_client_script.sys_id` | direct | `clientScript.payload` (`{}`) |
| REFRESH of a page data resource | named after the data resource | `DATABROKER_OP` | `operationName` `REFRESH`, `parentResourceId` = the `elementId` of the data resource | direct | none (`{}`) |
| REFRESH of UXR App Shell Data Source 1 ("Added by controller") | named after the data resource | `EVENT` | `global.UXR_APP_SHELL_DATA_SOURCE_1_REFRESH_RELAY_<mp>`; the screen maps it to a `DATABROKER_OP` `REFRESH` | relay | none (`{}`) |
| EXECUTE of Save User Preference 1 ("Added by controller") | named after the data resource | `EVENT` | `global.SAVE_USER_PREFERENCE_1_EXECUTE_RELAY_<mp>`; the screen maps it to a `DATABROKER_OP` `EXECUTE` | relay | `name`, `value` |
| Open modeless dialog | Modeless dialog | `DATABROKER_OP` | `UXF#OPEN_DIALOG` on `modeless_dialog_controller` | direct | `category`, `compositionId`, `dialogTitle`, `hideOthers`, `instanceId`, `minimizedTitle`, `payload` |
| Close modeless dialog | Modeless dialog | `DATABROKER_OP` | `UXF#CLOSE_DIALOG` on `modeless_dialog_controller` | direct | `instanceId` |
| Minimize modeless dialog | Modeless dialog | `DATABROKER_OP` | `UXF#HIDE_DIALOG` on `modeless_dialog_controller` | direct | `instanceId` |
| Update modeless dialog | Modeless dialog | `DATABROKER_OP` | `UXF#UPDATE_DIALOG` on `modeless_dialog_controller` | direct | `category`, `compositionId`, `dialogTitle`, `instanceId`, `isDirty`, `minimizedTitle`, `payload` |
| Dirty modeless dialog | Modeless dialog | `DATABROKER_OP` | `UXF#DIRTY_DIALOG` on `modeless_dialog_controller` | direct | `instanceId`, `isDirty` |

[TEST] B1-07, B1-08

Limits of the table. The test added 1 of the 13 UI interactions. The other 12 should differ only in the `sysId`; this is not proven for each. The test skipped one of the three controller operations, REFRESH of "Look Up User Preferences 1". The five modeless dialog rows come from test B1-08. Their `dataBrokerId` is `7cac5d4077343110c9d933c1fa5a99a6`. Chapter 7, section 7.14.8 describes the dialog.

Three payload details:

- In form mode the builder writes every payload key of the event. An unset key is `null`, or the default of its `sys_ux_event.props` entry.
- "Add alert notifications" writes the text as a `TRANSLATION_LITERAL`. The text also goes to `required_translations`.
- "Open page or URL" with a page of the experience writes `route`, such as `"b108"`. With an external URL it writes `external` = `{"url":"..."}` and `route` = `null`. The tick box "Open in new tab" was on by default. With the box ticked, no payload key shows it. Test UIBS-41 unticked it. [TEST] The builder then writes `external` = `{"target":"_self","url":"..."}`. So "Open in new tab" unticked is `external.target` = `"_self"`, and ticked is no `target` key. The handler dialog in Advanced mode shows only `route`, `fields` and `params` for this handler. The URL and the tick box are on the form view only. [TEST]

#### Which events go direct and which go through a relay

The builder writes a direct target for an event of the page framework:

- every `sn_uxf.*` event: state update, popover open, viewport load, track usage, focus element, focus parent, time to idle and ARIA live;
- the four `sn_uxf_page.NOW_UXF_PAGE#...` events: the three notification handlers and Set loading state;
- an operation of a data resource of the page itself (`DATABROKER_OP`);
- a client script (`CLIENT_SCRIPT`) and a UI interaction (`INTERACTION`).

The builder writes a relay for an event that belongs to the shell. The scopes seen are `sn_canvas_core`, `polaris_app_shell` and `sn_app_shell_aw`. It also writes a relay for every operation of a shell data resource. The editor marks those data resources "Added by controller".

#### The three things that a Save writes for a shell event

For each relay the Save writes three things. Section 6.12.2 counts four parts, because it counts `dispatched_events` on its own.

1. A new `sys_ux_event` row in Global. `event_name` is `<EVENT_NAME>_RELAY_<mp>`. The label is "<handler label> Relay (<page name>)", such as "Open page or URL Relay (UIBM S07 b107 Handlers default)". The builder copies `props` from the real event. It also adds the sys_id of the row to `sys_ux_macroponent.dispatched_events`.
2. The target on the component. `event.apiName` is `global.<EVENT_NAME>_RELAY_<mp>`. `event.sysId` is the new row.
3. One mapping in `sys_ux_screen.event_mappings`. Its source is the relay. Its target is the real event or the real operation.

For an event the screen target is an `EVENT` target. Its payload is a `MAP_CONTAINER` with one `EVENT_PAYLOAD_BINDING` for each payload key. For a shell data resource the screen target is a `DATABROKER_OP` target on that data resource, such as `REFRESH` on `uxr_app_shell_data_source_1`.

The relay name for a data resource operation is `<RESOURCE_ID>_<OPERATION>_RELAY_<mp>`, in capital letters, such as `SAVE_USER_PREFERENCE_1_EXECUTE_RELAY_<mp>`.

Two handlers of the same kind on one page share one relay row. Both "Open page or URL" handlers of the test use `NAV_ITEM_SELECTED_RELAY_<mp>`. The page of test B1-07 got 13 relay rows. The page of test B1-08 got 1. All 14 are in Global, because the test experience is in Global.

A screen target has another key set than a component target. It has `clientTransformScriptUxValue` and no `interaction`. In the screen mapping `clientTransformScript` is `null` and the wrapper key `isConfiguration` is `null`.

#### The target with 10 keys

One mapping holds all handlers of one event. The wrapper has the 8 keys of section 6.10.2. Each handler is one entry of `targets[]`, in the order of adding. `eventMappingId` and `targetId` are random letter strings of 27 to 37 characters.

Every target that the builder wrote has the same 10 keys: `broker`, `clientScript`, `clientTransformScript`, `conditional`, `declarativeAction`, `event`, `interaction`, `operation`, `targetId` and `type`. The key `interaction` is not in the older samples of section 6.10.3. `clientTransformScript` is always there. It is `""` in form mode. One target type differs: the `INTERACTION` target has no `broker` key, so it has 9 keys.

The target of "Open page or URL" for the page `b108`, as the builder saved it:

```json
{"broker":null,"clientScript":null,"clientTransformScript":"","conditional":null,
 "declarativeAction":null,
 "event":{"apiName":"global.NAV_ITEM_SELECTED_RELAY_4374c4ebf98b9928d521e2379965e440",
   "payload":{"type":"JSON_LITERAL","value":{"external":null,"fields":null,
     "multiInstField":null,"navigationOptions":null,"params":null,
     "passiveNavigation":null,"redirect":null,"route":"b108",
     "targetRoute":null,"title":null}},
   "sysId":"b61b4dd283741710d6401665eeaad32d"},
 "interaction":null,"operation":null,
 "targetId":"mHaarNPboBkhhheeddEMIgmmgeeAWjj","type":"EVENT"}
```

#### The `conditional` key

The handler form has the choice "When to trigger". With "Always" the builder writes `conditional` = `null`. With "Conditionally" and the typed text `true` it wrote `{"type":"JSON_LITERAL","value":"true"}`. The value is a string, not a boolean. A bound condition was not tested. Section 6.10.7 shows the typed values that the samples hold.

#### The target type `INTERACTION`

`INTERACTION` is a fourth target type. Section 6.10.3 lists three. The builder writes it when the author picks a UI interaction, a row of `sys_ui_interaction`.

```json
{"clientScript":null,"clientTransformScript":"","conditional":null,"declarativeAction":null,
 "event":null,
 "interaction":{"controllerDependencyMap":{},"inputValues":{"type":"JSON_LITERAL","value":{}},
   "sysId":"16cf70ca83f09310d6401665eeaad386"},
 "operation":null,"targetId":"TZCSieehhfddDUBljjjaaJPLKTdvvW","type":"INTERACTION"}
```

`interaction.sysId` is the `sys_ui_interaction.sys_id`. The test did not fill `inputValues` or `controllerDependencyMap`.

Test UIBT-204 ran two such targets with `inputValues` `{}`. [TEST] The runtime loads the interaction from an "interaction response registry" by `interaction.sysId`. For the test row above the load failed with three console errors, such as "Registry did not populate", and nothing happened. For "DEMO Create new record" there was no error. The click sent `POST /api/now/uxf/databroker/exec` and `POST /api/now/v1/batch`, but nothing visible opened. In both cases the next target of the mapping still ran. What a working interaction shows was not seen. [UNSURE]

#### Scripted values (test B1-13)

Test B1-13 added a script in two places and a formula. [TEST] The builder stores each one in another way.

| Where the script is | Stored as | Row in `sys_ux_client_script` |
|---|---|---|
| A component property ("Use script") | `scriptSysId`, with `apiVersion` `2.0.0` and `inlineScript` = `null` | One row: `type` `transform`, `target` `macroponent`, `macroponent` = the page |
| A handler payload (Script mode) | `inlineScript`, with `apiVersion` `1.0.0` and `scriptSysId` = `null` | None |
| A formula | Neither. A `CLIENT_TRANSFORM` value with `operator` and `operands` | None |

The rules:

- The builder names the row of a property script `<elementId>/<queryId>/<property>`. At the default breakpoint the `queryId` is `now_default`, as in `button_1/now_default/label`. A scripted property at a custom breakpoint was not tested.
- Both forms have five keys in `script`: `apiVersion`, `controllerElementId`, `inlineScript`, `scriptSysId` and `target`.
- For a payload script the builder also fills `clientTransformScript` on the target. The value is `javascript(` plus the script text plus `)`.
- The script row is deleted with the component. The test deleted the Button and saved. The row was gone from `sys_ux_client_script`. A new `sys_metadata_delete` row named it. The inline payload script went away with the node.
- A client script of the page (`type` `default`) has no owner component. The test did not check whether the builder deletes it with its last handler.
- A client script that the author makes in the editor gets its `sys_ux_client_script` row at the same Save (`type` `default`, `target` `macroponent`).

The payload of the script handler, as the builder saved it (script text cut):

```json
{"type":"CLIENT_TRANSFORM_SCRIPT",
 "script":{"apiVersion":"1.0.0","controllerElementId":null,
   "inlineScript":"function evaluateEvent({api, event}) { ... }",
   "scriptSysId":null,"target":null}}
```

## 6.12 Relay events: how a page reaches the app shell

The app shell handles navigation and modals. For a handler such as "Open page or URL", UI Builder does not put the shell event on the component. UI Builder creates a relay event for the page. The variant then maps the relay to the shell event. The variant is the `sys_ux_screen` row that places the page on a route (chapter 3). Some platform pages use a second path with no variant mapping. Section 6.12.6 describes it.

![The records behind one "Open page or URL" handler](../diagrams/ch06-relay-chain.svg)

### 6.12.1 The relay event row

UI Builder makes one relay `sys_ux_event` row for each page and each shell handler: [GH] [SHARE]

| `event_name` | `label` |
|---|---|
| `NAV_ITEM_SELECTED_RELAY_<page sys_id>` | "Link to destination Relay (Default)" |
| `MODAL_SELECTED_RELAY_<page sys_id>` | "Open or close modal dialog Relay (Default)" |
| `CONTENT_UPDATED_RELAY_<page sys_id>` | relay for Add parameters to URL |
| `CONTENT_ITEMS_SELECTED_RELAY_<page sys_id>` | props `table`, `sysId`, `items`, `options` |
| `SCREEN_STATUS_CHANGED_RELAY_<page sys_id>` | seen on the instance |

`<page sys_id>` is the `sys_ux_macroponent.sys_id` of the page. The text in brackets in the label is the name of the page or variant. [GH] [SHARE] [PDI] Test B1-07 saw the builder make 13 such rows for one page at Save. [TEST] On UI Builder 30.1.12 the first label is "Open page or URL Relay (<page name>)". The builder also makes a relay for an operation of a shell data resource. Section 6.11.13 lists every relay of the test.

The relay row sits in the scope of the app. Its `props` copy the payload schema of the shell event:

```json
[{"name":"route","fieldType":"string","interfaceApiName":"global.route","label":"Route type"},
 {"name":"fields","fieldType":"json","interfaceApiName":"global.route","label":"Route fields"},
 {"name":"params","fieldType":"json","interfaceApiName":"global.route","label":"Optionals parameters"},
 {"name":"redirect","fieldType":"boolean","interfaceApiName":null,"label":"Remove previous URL from browser history"},
 {"name":"passiveNavigation","fieldType":"boolean","interfaceApiName":null,"label":"Load in background (advanced)"},
 {"name":"title","fieldType":"string","interfaceApiName":null,"label":"Title (advanced)"},
 {"name":"multiInstField","fieldType":"string","interfaceApiName":null,"label":"Multi-instance field (advanced)"},
 {"name":"targetRoute","fieldType":"string","interfaceApiName":null,"label":"Sub-navigation route (advanced)"},
 {"name":"external","fieldType":"json","interfaceApiName":"global.route","label":"External URL object"}]
```
[GH]

A newer form of relay props adds `defaultValue`, `description`, `type`, `typeMetadata` and `valueType` to each entry. [SHARE]

The list of nine props is short by one for a current instance. Real `NAV_ITEM_SELECTED_RELAY_*` rows on dev435256 have ten props. The tenth is `navigationOptions`, of type json. Real screen mappings pass ten keys. [PDI] Test UIBT-34 wrote a relay row with ten props and the label "Link to destination Relay (UIBM T34 Link default)". It works. [TEST] The test did not try a row with nine props.

52 of the 76 `sys_ux_event` rows in the Share files are relays. [SHARE]

### 6.12.2 The four parts of one navigation handler

A button that opens a page needs four things: [SHARE] [GH]

1. A relay row in `sys_ux_event`, named `NAV_ITEM_SELECTED_RELAY_<page sys_id>`.
2. The relay's sys_id in `sys_ux_macroponent.dispatched_events` of the page.
3. An `EVENT` target on the button node. Its `event.apiName` is `<scope>.NAV_ITEM_SELECTED_RELAY_<page sys_id>`. Its `event.sysId` is the relay row.
4. An entry in `sys_ux_screen.event_mappings` that maps the relay to `sn_canvas_core.NAV_ITEM_SELECTED`.

The docs say that the builder creates the variant mapping on page save, when a component event is mapped to a session handler. [DOC]

Test UIBT-34 wrote the four parts by hand with the Table API, and the button opened the other page. [TEST] The target on the button was:

```json
{"broker":null,"clientScript":null,"conditional":null,"declarativeAction":null,
 "event":{"apiName":"global.NAV_ITEM_SELECTED_RELAY_74bdeeda0fd796a8efe0b3de58810178",
   "payload":{"type":"JSON_LITERAL","value":{"route":"t34b","fields":null,"params":null,
     "redirect":null,"passiveNavigation":null,"title":null,"multiInstField":null,
     "targetRoute":null,"external":null,"navigationOptions":null}},
   "sysId":"e0afac4b37d4dde5a9db5e5bd8931242"},
 "operation":null,"targetId":"uibt34_target_nav","type":"EVENT"}
```

The entry in `sys_ux_screen.event_mappings` mapped the relay to `sn_canvas_core.NAV_ITEM_SELECTED` (sys_id `8b82bf18e5276c8e423b6e4e0889b463`). Its payload was a `MAP_CONTAINER` with ten `EVENT_PAYLOAD_BINDING` values, one for each key. UI Builder showed the relay under "Variant event mappings" and under "Dispatched events". [TEST] Real screen targets on the instance carry two more keys, `clientTransformScript` and `clientTransformScriptUxValue`, and `isConfiguration` = `null`. [PDI] The test wrote the eight-key target with `isConfiguration` = `false`.

### 6.12.3 `sys_ux_screen.event_mappings`

```json
[{"eventMappingId":"ckhffjjisfyaaaabboddhhhmwraaxeeaft",
  "isConfiguration":false,"offRowStorageId":null,
  "sourceEventApiName":"x_snc_bam_you_i_0.NAV_ITEM_SELECTED_RELAY_034dbba3d60f42107487b2169cc93fee",
  "sourceEventCorrelationId":null,
  "sourceEventDefinition":{"apiName":"x_snc_bam_you_i_0.NAV_ITEM_SELECTED_RELAY_034dbba3d60f42107487b2169cc93fee","id":null,"type":"UXEVENT"},
  "sourceEventSysId":null,
  "targets":[{"broker":null,"clientScript":null,"conditional":null,"declarativeAction":null,
     "event":{"apiName":"sn_canvas_core.NAV_ITEM_SELECTED",
              "payload":{"type":"MAP_CONTAINER","container":{
                 "route":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["route"]}},
                 "fields":{...},"params":{...},"redirect":{...},"passiveNavigation":{...},
                 "title":{...},"multiInstField":{...},"targetRoute":{...},"external":{...}}},
              "sysId":"8b82bf18e5276c8e423b6e4e0889b463"},
     "operation":null,"targetId":"ckhffjjisfyaaaabbnddhhhmsoffggkjjsjj","type":"EVENT"}]}]
```
[GH]

The payload passes each key through with an `EVENT_PAYLOAD_BINDING` of the same name. [GH] [SHARE]

Shell target events seen in variant mappings: `sn_canvas_core.NAV_ITEM_SELECTED`, `sn_canvas_core.MODAL_SELECTED` and `sn_canvas_core.CONTENT_UPDATED`. One direct source, `sn_uib_base_aw.ROW_CLICKED`, also occurs. [GH] [SHARE]

18 of 57 Share variants hold `[ ]`, an empty array. [SHARE]

In `sys_ux_screen.event_mappings`, `isConfiguration` is `null` in the Share files and `false` in the GitHub example above. [SHARE] [GH]

### 6.12.4 Nested pages

A page inside a viewport has its own variant. That variant maps the child's relay to an event of the parent page. The parent then relays again. One Share app maps a child relay to the parent event `x_104095_dashboa_0.SET_SHARE_MODAL_VIEWPORT`. The relay row is named `SET_SHARE_MODAL_VIEWPORT_RELAY_7980c9962f8121101dc093acf699b64c`, with the label "SET SHARE MODAL VIEWPORT Relay (Manage Dashboards v1.0)". [SHARE]

### 6.12.5 Variant event mappings in the docs

The docs describe three levels: [DOC]

- **Component events** sit on each component.
- **Page event mappings** are saved on `sys_ux_macroponent`. Source events are "Page ready" and "Page property changed".
- **Variant event mappings** are saved on `sys_ux_screen`. Source events are the dispatched events of the page.

### 6.12.6 A page that reaches the shell with no variant mapping

The platform List page does not follow the four parts of section 6.12.2 for navigation. Its sys_id is `2c08111d0fc21010036a83fa68767ef6`. Its scope is `sn_uib_base_aw`. [PDI]

The page has three relay rows in `sys_ux_event`. Their labels differ from the labels that UI Builder writes for a new page. [PDI]

| `event_name` | `label` | sys_id |
|---|---|---|
| `NAV_ITEM_SELECTED_RELAY_2c08111d0fc21010036a83fa68767ef6` | Nav item selected relay | `f008951d0fc21010036a83fa68767e1c` |
| `CONTENT_UPDATED_RELAY_2c08111d0fc21010036a83fa68767ef6` | Content updated relay | `b408951d0fc21010036a83fa68767e21` |
| `MODAL_SELECTED_RELAY_2c08111d0fc21010036a83fa68767ef6` | Toggle modal relay | `7008951d0fc21010036a83fa68767e37` |

The page also has three handled events in the scope `sn_uib_base_aw`: `LIST#NAV_ITEM_SELECTED` (`8c1321d50f1310107d20409dc4767e52`), `LIST#OPEN_MODAL` (`2640a5150f1310107d20409dc4767e8a`) and `LIST#CLOSE_MODAL` (`f7d18e2cb7735010cd8af8e32e11a90b`). [PDI]

Navigation on this page takes this path: [GH]

1. The list fires `sn_record_list_con.NOW_RECORD_LIST_CONNECTED#ROW_CLICKED`.
2. The client script "Open Record From List" runs. It builds a payload with `route = 'record'` and calls `api.emit('NAV_ITEM_SELECTED', payload)`.
3. The key `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED` in `internal_event_mappings` has an `EVENT` target. The target is the shell event `sn_canvas_core.NAV_ITEM_SELECTED`, with the sys_id `8b82bf18e5276c8e423b6e4e0889b463`.

So a page event mapping can target a shell event directly. The page of section 6.10.8 shows the same target. [GH]

The variants agree with this. The instance has 7 `sys_ux_screen` rows for the platform List page. 4 have an empty `event_mappings` field. None maps the relay `NAV_ITEM_SELECTED_RELAY_2c08111d0fc21010036a83fa68767ef6`. The variants that fill the field map `CONTENT_UPDATED_RELAY_2c08111d0fc21010036a83fa68767ef6` to `sn_canvas_core.CONTENT_UPDATED`. [PDI]

A copy of the List template behaves the same way. One exported app has five variants. All five have an empty `event_mappings` field. The videos of that app show navigation working. [GH]

The copy keeps the event names of the template. The copied page has a new sys_id, but its events still carry the sys_id of the template, as in `sn_uib_base_aw.NAV_ITEM_SELECTED_RELAY_2c08111d0fc21010036a83fa68767ef6`. The copy makes no new `sys_ux_event` rows. Its `handled_events` and `dispatched_events` fields point at the platform rows. [GH]

The List page lists five dispatched events: `ROW_CLICKED`, the three relay rows and `CONTENT_ITEMS_SELECTED` of the scope `polaris_app_shell`. No row in that list has the plain name `NAV_ITEM_SELECTED`. [PDI] The docs rule of section 6.5.3 says that `api.emit` needs a declared dispatched event. The script still calls `api.emit('NAV_ITEM_SELECTED', payload)`. [GH]

Test UIBT-110 settled both open points. [TEST]

- **No step links the `api.emit('NAV_ITEM_SELECTED', …)` call to the key `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED`.** The plain emit reaches the app shell directly. It needs no event row, no entry in `dispatched_events`, no screen mapping and no `internal_event_mappings` key. The test took the platform event out of `handled_events` and the key out of `internal_event_mappings`. The emit still navigated.
- So the key `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED` is not on the path of the script. It serves other senders of the handled event, for example add-on event mappings of declarative actions.
- **A relay that no variant maps does nothing.** No navigation, no error and no message.

The nine cases of the test, on one page with nine buttons: [TEST]

| # | Name in `api.emit` | `sys_ux_event` row | In `dispatched_events` | Screen mapping | Result |
|---|---|---|---|---|---|
| 1 | `UIBM_T110_NOMAP_RELAY_<page>` | yes | yes | no | Nothing |
| 2 | `UIBM_T110_NO_ROW` | no | no | no | Nothing. `api.emit` does not throw. |
| 3 | `UIBM_T110_NOTDECLARED` | yes | no | yes | Nothing |
| 4 | `UIBM_T110_GO` (no relay suffix) | yes | yes | yes | Navigates |
| 5 | `NAV_ITEM_SELECTED_RELAY_<page>` | yes | yes | yes | Navigates |
| 6 | `PING` (short name of a handled event) | | | | Not handled |
| 7 | `UIBM_T110PAGE#PING` (the full `event_name`) | yes | handled, not dispatched | | The page handles it itself. |
| 8 | `NAV_ITEM_SELECTED` | no | no | no | Navigates |
| 9 | `global.UIBM_T110_GO` (the API name) | yes | yes | yes | Nothing |

- A custom relay needs three things: the `sys_ux_event` row, its sys_id in `dispatched_events`, and a screen mapping. Its name is free.
- `api.emit` takes the `event_name`, not the API name with the scope.
- `api.emit` never threw. An unknown name fails with no message.
- A page script can raise a handled event of its own page by its full `event_name`.
- So the docs rule of section 6.5.3 holds for a custom event (case 3). It does not hold for the shell name `NAV_ITEM_SELECTED` (case 8).

Not tested: other plain shell names such as `CONTENT_UPDATED`, `SCREEN_STATUS_CHANGED` and `MODAL_SELECTED`, and the Portal App Shell. [UNSURE] For a modal there is a tested way from a script: the relay of the page (tests PV110-T13 and PV110-T14, section 6.11.4). [TEST]

For a transpiler, the four parts of section 6.12.2 stay the rule for a new page. That is the form UI Builder writes. The direct target is a second form that platform pages use.

Test UIBT-34 wrote all the forms by hand, and all of them work. [TEST] The four-part form is in section 6.12.2. The two short forms had no relay row and an empty `sys_ux_screen.event_mappings`.

1. An `EVENT` target on a component that names the shell event directly:

```json
{"broker":null,"clientScript":null,"conditional":null,"declarativeAction":null,
 "event":{"apiName":"sn_canvas_core.NAV_ITEM_SELECTED",
   "payload":{"type":"JSON_LITERAL","value":{"route":"t34b","fields":null,"params":null,
     "redirect":null,"passiveNavigation":null,"title":null,"multiInstField":null,
     "targetRoute":null,"external":null,"navigationOptions":null}},
   "sysId":"8b82bf18e5276c8e423b6e4e0889b463"},
 "operation":null,"targetId":"uibt34c_direct_t","type":"EVENT"}
```

2. A handled event of the page. The button fires `global.UIBM_T34_GO`. The entry `internal_event_mappings["global.UIBM_T34_GO"]` holds the same `EVENT` target to `sn_canvas_core.NAV_ITEM_SELECTED`.

UI Builder shows the first form as the normal handler "Open page or URL". For the second form, "Variant event mappings" says "No events available." [TEST] So a page reaches the shell with an empty `sys_ux_screen.event_mappings` when a target names the shell event directly. Test UIBT-110 closed the two points that were open here. The `api.emit('NAV_ITEM_SELECTED', payload)` call of the platform List page reaches the shell with no row and no mapping. A relay that no variant maps does nothing (section 6.12). [TEST]

## 6.13 Handled events and dispatched events on a page

### 6.13.1 Handled events

A handled event is a new event that the page defines for itself. Many places can fire it: a component on the page, a client script, or a declarative action outside the page. The page reacts in one place. [VID gIePb4VuGaY 13:29]

![The Events tab of "Page configuration" on the SOW Record page. The sections "Dispatched events" and "Handled events" are open.](../images/req-ch06-05.jpg)

Steps in UI Builder: [VID gIePb4VuGaY 13:29] [VID x08tAVE3SbQ 3:10]

1. Select **Body** and open the **Events** tab.
2. Under "Handled events", select **Add**. Enter a name. Add payload fields (name, label, type). The docs say payload fields are manual or come from a template. [DOC]
3. Under "Page event mappings", add a mapping for the new event and pick handlers.
4. Save.

The event then shows under "Page-level event handlers" in the handler picker of every component. A component handler that picks it must fill its payload fields. [VID FSf0qUo4qPQ 21:43] [VID ktoBZ_GBg3I 44:27]

A quick test: add a temporary button, map it to the handled event and give a fixed payload. [VID Y8gfGxmj-zM 187:25]

Records that result: [GH] [SHARE]

| Record | Content |
|---|---|
| `sys_ux_event` row in the app scope | `event_name` such as `MY_TASKS_APPROVE`, `label` "My tasks approve", `props` with `sysId` and `table` |
| `sys_ux_macroponent.handled_events` | the sys_id of that row, in the comma list |
| `sys_ux_macroponent.internal_event_mappings` | a key `<scope>.MY_TASKS_APPROVE` with an array of targets |
| A component node `eventMappings` target | `type` `EVENT`, `event.apiName` `<scope>.MY_TASKS_APPROVE`, with a payload |

Speakers advise this pattern: define page events and call them from many places, in place of long scripts on button events. [VID x08tAVE3SbQ 3:10] [VID nJF6zyjL0M0 43:30]

For a controller, `handled_events` lists the operations that a page may call. The NextForm controller lists 8. [GH]

Test UIBT-38 wrote the four records by hand in Global. [TEST] The `sys_ux_event` row had `event_name` = `UIBM_T38_PING` and one prop `text`. A button had an `EVENT` target with `apiName` = `global.UIBM_T38_PING`, the sys_id of the row and the payload `{"text":"hello from button"}`. The entry `internal_event_mappings["global.UIBM_T38_PING"]` held one `CLIENT_SCRIPT` target. The script read `event.payload.text`, and the page showed the text. So the api name of a Global event is `global.<event_name>`. UI Builder listed the event under "Handled events".

### 6.13.2 Dispatched events

A dispatched event lets a sub page tell its parent that something happened. [VID PwZLd2phUZQ 43:23]

Steps in UI Builder: [VID PwZLd2phUZQ 43:23] [DOC]

1. On the sub page, select **Body**, open **Events** and add a dispatched event with a name and payload fields.
2. The dialog can copy payload fields from a "Target parent event handler". [DOC]
3. On a component of the sub page, add a handler, pick the dispatched event and fill the payload.
4. On the parent page, add a handled event with the same name.
5. On the parent, map that handled event to handlers. They read `@payload.<field>`.

Records that result: a `sys_ux_event` row, and its sys_id in `sys_ux_macroponent.dispatched_events` of the sub page. [GH] The variant of the sub page maps the dispatched event to the parent event (section 6.12.4). [SHARE]

`sys_ux_macroponent.dispatched_events` is a plain comma list of sys_ids, not JSON. [GH] Its type is `glide_list`. [PDI]

```
dispatched_events = 9f7de88fc3d6e6900c8e9d777d0131b7,5ae29bc0c32622100c8e9d777d013124
```
[SHARE] (the two relay events of one page)

`api.emit` works only for events in this list. [DOC]

Fill rates on 65 Service Operations Workspace pages: `handled_events` 43, `dispatched_events` 40. [PDI]

### 6.13.3 Other event fields on the macroponent

| Field | Help text | State in samples |
|---|---|---|
| `sys_ux_macroponent.interactions` | "JSON Array, describing interactive and automated behavior for this Macroponent" | empty |
| `sys_ux_macroponent.keyboard_shortcuts` | JSON object. Keys are sys_ids of `sys_ux_keyboard_shortcut` rows. Values are arrays of targets | empty; filled and working in test OPS-1 |
| `sys_ux_macroponent.da_relay_models` | The macroponent relays declarative action client actions from the listed models as its own dispatched events | empty |
| `sys_ux_macroponent.output_prop_mapping` | "Maps internal binding values to external API" | empty on pages; filled on a custom controller |
| `sys_ux_macroponent.ext_controller_dep` | "JSON Array, describing all the External Controller Dependencies" | empty |

[PDI] [GH]

A keyboard shortcut does not use a `sys_ux_event` row. The table `sys_ux_keyboard_shortcut_definition` names an `action_key` and an optional `action_payload`. The component code registers the action key. One row has `action_key=TRIGGER_ACTION` and `action_payload={ "actionName": "create-new-uxf" }`. The help text says that `action_payload` does not support data binding. [PDI] Chapter 11 (section 11.16) covers the shortcut tables. A page can also have shortcuts of its own. [TEST] Test OPS-1 filled `sys_ux_macroponent.keyboard_shortcuts`, and Alt+P, Alt+1 and Alt+2 worked in Chrome on a Mac. Each key of the object is the sys_id of a shortcut with the type `page_level`. Its value is a list of targets with the same eight keys as in `internal_event_mappings`. The types `CLIENT_SCRIPT` and `EVENT` both work. Chapter 11, section 11.16.7, has the rows, the JSON and one trap. A viewport node can also hold `triggers` entries with `"type": "SHORTCUT"`. [GH] Chapter 4 (section 4.4.13) covers that key.

## 6.14 Events of a custom component

A custom component fires an event with `dispatch`. The payload object passed to `dispatch` becomes the event payload. [GH]

```js
createCustomElement('x-85636-props-demo', {
	actionHandlers: {
		'NOW_BUTTON#CLICKED': ({ dispatch }) => {
			dispatch('EVENT_FIRED', {
				'event-payload': 'I cannot believe this worked'
			});
		}
	},
	renderer: {type: snabbdom},
	view,
	styles
});
```
[GH] (shortened)

The file `now-ui.json` declares the event under `components.<tag>.actions`. Older sample projects use the keys `action`, `label`, `description` and `payload`. [GH] The validation code of the command line package `@servicenow/cli` 24.0.1 accepts four keys: `name` (required), `label`, `description` and `payload`. `payload` is an array of objects. The old key `action` fails that validation. The transform code still reads `action || name`. Version 30.2.0 also accepts a plain string as an action. [NPM] So a new project uses `name`.

On the instance the event needs two things: a `sys_ux_event` row, and its sys_id in `sys_ux_macroponent.dispatched_events` of the component. Then UI Builder shows the event in the Events tab. [GH] [SHARE] [VID fyBVjuAY1wo 3:20]

The package source shows how a deploy makes these records: [NPM]

- The deploy builds one `sys_ux_event` row for each action. It fills `event_name`, `label` and `description`. It fills `props` from `payload`.
- From version 24, the deploy fills `dispatched_events` of the component macroponent from `actions`. The manual step "add the events to Dispatched events" belongs to older versions.
- The deploy makes only one `sys_ux_event` row for each event name. It warns when two components declare the same action.
- The deploy computes each sys_id. It does not let the instance assign one. The sys_id of an event row is `md5("tectonic-mvp:<tag>:event:<event name>")`. So the same tag and event name give the same sys_id on every instance.
- A second deploy without `--force` updates the row. A deploy with `--force` deletes the row first and creates it again with the same sys_id.

Our deploy test with version 30.2.0 confirmed three of these points. [TEST]

- The deploy made one `sys_ux_event` row with the computed sys_id. [TEST]
- The deploy filled `dispatched_events` with no manual step. [TEST]
- A second deploy without `--force` updated the row. [TEST]

Round 2 of the test ran `--force`. [TEST]
The forced deploy deleted the event row and created it again with the same sys_id. [TEST]

One fact from the same source is a safety rule. A deploy with `--force` deletes every `sys_ux_event` row and every `sys_ux_macroponent` row in the target scope that is not part of the build. [NPM] A test proved this with one decoy row in each table. [TEST] A UI Builder page is a `sys_ux_macroponent` row. Its handled events and relay events are `sys_ux_event` rows. So a forced deploy into a scope that holds pages deletes those pages and their events. Keep custom components in their own scope. Chapter 12 has the full list of deleted tables.

Older component update sets store the action twice: once as `sys_ux_lib_component_action` and once as `sys_ux_event`. The macroponent links to the `sys_ux_event` row. [SHARE]

An old version of the command line tool removed the event mappings of a component on each new deploy. A repository readme records this for store versions below v1.1.2. [GH]

Chapter 12 covers custom components in full.

## 6.15 Add-on event mappings in brief

A `sys_ux_addon_event_mapping` row connects a declarative action to a handled event of a page or controller. The author does not edit the page. [PDI] Chapter 10 has the full detail.

The instance holds 429 rows in 40 scopes. All 429 fill `source_da`. 356 fill `parent_macroponent`. 93 fill `controller` and `source_component`. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `name` | string(255), mandatory | Name of the mapping |
| `description` | string(4000) | Free text |
| `active` | boolean, default `true` | On or off |
| `source_da` | reference to `sys_declarative_action_assignment` | The declarative action that is the source event |
| `source_component` | reference to `sys_ux_macroponent` | The component that fires the source event |
| `source_element_id` | string(255) | Id of the element on the page that hosts the action, such as `record_list_header_1` |
| `parent_macroponent` | reference to `sys_ux_macroponent` | The page that holds the mapping |
| `controller` | reference to `sys_ux_controller` | The controller that handles the target event |
| `target_event` | reference to `sys_ux_event` | The handled event to fire |
| `target_payload_mapping` | json | A typed value that builds the payload |
| `sys_domain`, `sys_domain_path`, `sys_overrides` | domain fields | The table is domain separated |

[PDI]

```json
{"type":"MAP_CONTAINER","container":{
  "table":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["table"]}},
  "sys_id":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["sysId"]}},
  "url":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["url"]}}}}
```
[PDI] (`target_payload_mapping` of "Announcement EVAM Action", scope `sn_sow_inc`)

Most used target events: `RECORD#OPEN_MODAL` 102, `RECORD#NAV_ITEM_SELECTED` 68, `SIMPLE_LIST#OPEN_MODAL` 19, `RECORD#OPEN_CALL` 18, `LIST#HANDLE_DECLARATIVE_ACTION` 12, `SOW_RECORD#NAV_ITEM_SELECTED` 10. [PDI]

`source_element_id` values in a community demo: `form`, `incident_form`, `data_row`, `catalog_wizard`, `playbook`. [GH] `source_element_id` is the `elementId` of a node in `sys_ux_macroponent.composition`. `parent_macroponent` is the page record. One video calls it "the page variant record". [GH]

The target event must be a handled event of the parent page. In one exported app, all five rows target `LIST#NAV_ITEM_SELECTED` or `LIST#OPEN_MODAL`. Both sys_ids are in `sys_ux_macroponent.handled_events` of the parent. [GH] The video of that app says the same: after the author sets the parent macroponent, the handled events of its Body become selectable. [GH]

A `target_payload_mapping` can mix bound and fixed values. It can also nest one `MAP_CONTAINER` in another: [GH]

```json
{"type":"MAP_CONTAINER","container":{
  "route":{"type":"JSON_LITERAL","value":"interceptor"},
  "size":{"type":"JSON_LITERAL","value":"lg"},
  "params":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["params"]}},
  "fields":{"type":"MAP_CONTAINER","container":{
    "table":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["table"]}},
    "sysId":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["sysId"]}},
    "pageTitle":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["pageTitle"]}},
    "pageSubTitle":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["pageSubTitle"]}},
    "useDomain":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["useDomain"]}}}}}}
```
[GH] ("List New Problem task", target event `LIST#OPEN_MODAL`; key order changed for reading)

A template copy also copies add-on event mappings. The app above copied the List template. It then owned five `sys_ux_addon_event_mapping` rows with `source_element_id=list`. Their `parent_macroponent` is the copied page. Their `source_da` still points at platform declarative actions for Change, Knowledge and Problem task. The fields `controller` and `source_component` are empty. [GH] A writer that copies a template must expect these extra rows.

One GitLab export of an App Engine Studio app holds 40 `sys_ux_addon_event_mapping` rows next to 205 client scripts and 147 events. [GH]

In UI Builder the entry point is **Configure declarative action event mapping**, in the Configure panel of a component that hosts actions. The author picks the action, selects **+ Add event handler**, picks the handled event and adds payload values. [DOC]

## 6.16 How handlers behave

### 6.16.1 Adding handlers

1. Select the component and open the **Events** tab.
2. Select **Add event mapping** (also labelled "Add event handler" or "Add handler", by release).
3. Pick the component event, when the component has more than one.
4. Pick the handler and select **Continue**.
5. Fill the handler fields.
6. Select **Add**, then **Save**.

[VID jPsoEgePh_I 31:48] [VID 5M5nXTmNZS4 0:00]

The builder does not save a handler until the author selects **Add**. [VID Q4BEYCAm_7c 19:17]

In the Tokyo release the Events tab changed. A component with one event shows it. A component with several shows none until the author selects "Add event mapping". [VID 42ZmioVMfzA 22:45]

Value boxes in handler dialogs open an editor with a JSON formatter button. [VID ak2cGXClaJ0 50:46]

### 6.16.2 Order of handlers

One event can have several handlers. The sources disagree on order.

- Several videos say the handlers run in the listed order. [VID Y8gfGxmj-zM 70:36] [VID O4mu-BL92Yo 23:10]
- Other streams say the run is asynchronous and the order is not guaranteed, but in practice it holds. [VID h24e-6Db9Y8 6:09] [VID RcQJLoa5jLA 35:25]
- One speaker says the docs call the order random. [VID ldZicE9rfmg 38:19]

A safe design does not depend on order. Chain through data resource events or use one client script. [VID h24e-6Db9Y8 6:09]

### 6.16.3 Limits

- An author cannot reorder or duplicate event handlers. [VID foQ2zFjDTQI 29:44]
- An author cannot copy handlers between components. [VID ldZicE9rfmg 38:19]
- Duplicating a component copies its handlers. [VID PdfKkQXckoU 43:30]
- An author cannot change or add keys in the payload of a platform event. [VID Pp3uUdTHtQ0 17:16]
- One video could not edit an existing handler script in place. The speaker deleted and added the handler again. [VID Y8gfGxmj-zM 257:26]
- The Events tab can show "no events available" until the page is refreshed. [VID m151BQ7Qdg8 4:06]
- A new component event did not show until the editor was refreshed. [VID FQXrSCSOnLg 10:15]

### 6.16.4 Rule for bindings

Use `@context` for page parameters. Use `@payload` inside an event handler. [VID jPsoEgePh_I 39:10] Inside a repeater, a click event carries the item. `item.value` is not usable outside the repeater. [VID EkVXnbJxhko 24:02]

## 6.17 Component events and payloads seen

This table lists events and payload keys that the sources show. Labels come from videos, so many are approximate. The table gives an API name only where a record source shows it.

| Component | Event (builder label) | API name | Payload keys seen | Evidence |
|---|---|---|---|---|
| Button | Button clicked | `sn_button.NOW_BUTTON#CLICKED` | | [GH] [PDI] |
| Button iconic | clicked | `sn_button.NOW_BUTTON_ICONIC#CLICKED` | none (`props: []`) | [PDI] |
| Button bare | Button bare clicked | `sn_button.NOW_BUTTON_BARE#CLICKED` | | [SHARE] |
| Button stateful | selected set | `sn_button.NOW_BUTTON_STATEFUL#SELECTED_SET` | `value` (boolean) | [PDI] |
| Input | Input value set | `sn_input.NOW_INPUT#VALUE_SET` | `name`, `value`. Fires when the value is committed and valid. A required field that the user empties sends none (test PV110-T4), unless `manageInvalid` is `true` and `invalid` is `false` (test PV110-PROBE; chapter 7, section 7.4.4) | [GH] [VID Pp3uUdTHtQ0 9:48] [TEST] |
| Input | Enter pressed | `sn_input.NOW_INPUT#ENTER_KEYDOWN` | Brings the text itself (see the note below the table) | [PDI] |
| Input | Invalid value set | | `name`, `value` (true when invalid), `fieldValue`. Fires on every blur | [VID Pp3uUdTHtQ0 14:43] |
| Input | input | `sn_input.NOW_INPUT#INPUT` | Comes a moment after the last letter, not for each key (see the note below the table) | [SHARE] [TEST] OPS-1 |
| Textarea | Textarea value set | `sn_textarea.NOW_TEXTAREA#VALUE_SET` | `value`. Fires each time the user leaves the field, also with no change. A required empty field is the exception, as for Input (test PV110-PROBE) | [GH] [VID Y8gfGxmj-zM 208:37] [TEST] |
| Dropdown | Item selected / selected items set | `sn_dropdown.NOW_DROPDOWN#ITEM_CLICKED` (item clicked) | `value` (array of item ids); `item.id` for item clicked | [GH] [VID mEhtN5SslZ8 27:51] [VID OJ2_ee-Tk-w 6:33] |
| Select | Item selected | `sn_select.NOW_SELECT#SELECTED_ITEM_SET` | `item.id`, `item.label`, `value` | [SHARE] [VID q08xLu2z-Qc 3:33] |
| Toggle | checked set | `sn_toggle.NOW_TOGGLE#CHECKED_SET` | | [SHARE] |
| Radio buttons | value set | `sn_radio_buttons.NOW_RADIO_BUTTONS#VALUE_SET` | | [SHARE] |
| Card | Card clicked | `sn_card.NOW_CARD#CLICKED` | | [GH] |
| Tab set | tab selected | `now_uxf_tab_set.UXF_TAB_SET#TAB_SELECTED` | | [GH] [SHARE] |
| Resizable panes | pane sizes changed | `now_resizable_pane.NOW_RESIZABLE_PANES#PANE_SIZES#CHANGED` | | [GH] [SHARE] |
| Breadcrumbs | item clicked | `sn_breadcrumbs.NOW_BREADCRUMBS#ITEM_CLICKED` | | [GH] |
| Content tree | item clicked | `sn_content_tree.NOW_CONTENT_TREE#ITEM_CLICKED` | | [SHARE] |
| Modal | Modal closed | `sn_uxf_page.CANVAS_MODAL#CLOSED` | `modalInstanceId`. On a Custom modal it fires also when a script closed it (test PV110-PROBE) | [PDI] [GH] [TEST] |
| List | Row clicked | `sn_record_list_con.NOW_RECORD_LIST_CONNECTED#ROW_CLICKED` | `table`, `sys_id` | [GH] [VID jPsoEgePh_I 36:43] |
| List | New button clicked | | `table` | [VID 1XjtMwKFx6U 1:52] |
| Simple list | Reference link clicked | | `table`, `sys_id` | [VID eUfMmTq0StU 34:31] |
| Data visualization | Visualization clicked | | `title`, `params.table`, `params.query`, `params.listTitle`, `data.elements` | [VID NjvDtO5U8X0 26:15] |
| Search input | Search executed | | `searchTerm` | [VID RcQJLoa5jLA 42:14] |
| Pagination control | selected page set, selected page size set | `NOW_PAGINATION_CONTROL#SELECTED_PAGE_SET`, `#SELECTED_PAGE_SIZE_SET` | `value` | [DOC] [VID NxDBVxHlNJU 31:08] |
| Kanban board | Card moved | `now-visual-board.NOW_VISUAL_BOARD#CARD_MOVED` | `id`, `toLane`, `fromPosition`, `toPosition` (spelling not confirmed) | [SHARE] [VID klm-HJr7KVE 14:05] |
| Nested comments | Comment submitted | | `content`, `parent` or `parentId` | [VID eUfMmTq0StU 34:31] [VID O4mu-BL92Yo 32:18] |
| Checklist | checklist save clicked | | `data` (array of changed items) | [VID o_B8bIiOTOU 49:31] |
| Record form | form loading state changed | `sn_now_record_form.CTRL_RECORD#FORM_LOADING_STATE_CHANGED` | `isLoading` | [GH] [VID nJF6zyjL0M0 32:20] |
| Record watcher | message received | `sn_record_watcher.RECORD_WATCHER#MESSAGE_RECEIVED` | | [PDI] |
| Catalog item | Request generated | | `number`, `sysId`, `table` | [VID FTy35uCRwkA 3:20] |
| Playbook | Playbook record generated | | `table`, `sysId` | [VID 5QjZ4e9JHDY 8:52] |
| Calendar | Event moved | | new start and end times, and `event` with the record id (key names not confirmed) | [VID p6mWrFEmpC0 46:58] |
| Modal | Primary button clicked | | | [VID Q4BEYCAm_7c 19:59] |
| Filter | Filter applied | | `appliedFilters` | [VID rK7JuNJrLEw 19:49] [VID FQXrSCSOnLg 14:31] |
| Text link | Text link clicked | | | [VID SAydCzulFzk 4:03] |

The docs list many more event names for the standard list page, under the prefixes `NOW_RECORD_LIST_HEADER#`, `NOW_LIST#`, `SN_NOW_LIST_MENU#` and `NOW_PAGINATION_CONTROL#`. Examples are `NOW_LIST#ROW_SELECT_TOGGLED`, `NOW_LIST#CELL_LINK_CLICKED` and `NOW_RECORD_LIST_HEADER#REFRESH_BUTTON_CLICKED`. [DOC] Chapter 9 covers the list page.

A copy of the platform List page gives exact API names for list events. Each one is a `sourceEventApiName` on that page: [GH]

| Element | Source event API name |
|---|---|
| List (`list`) | `sn_record_list_con.NOW_RECORD_LIST_CONNECTED#ROW_CLICKED` |
| List | `sn_record_list_con.NOW_RECORD_LIST_CONNECTED#FORM_EDIT_PREVIEW_RECORD_CLICKED` |
| List | `sn_record_list_con.NOW_RECORD_LIST_CONNECTED#SAVE_REQUESTED`, `#SAVE_AS_REQUESTED`, `#RENAME_REQUESTED`, `#DELETE_REQUESTED`, `#EDIT_COLUMNS_REQUESTED` |
| List | `sn_record_list_con.NOW_RECORD_LIST_CONNECTED#LIST_MENU_BUTTON_TOGGLED` |
| List | `sn_record_list_con.NOW_RECORD_LIST_CONNECTED#CONTENT_ITEMS_SELECTED`, `#DA_ITEM_SELECTED`, `#ADD_NOTIFICATIONS` |
| List menu (`list_nav`) | `sn_rec_list_menu_c.NOW_RECORD_LIST_MENU_CONNECTED#ITEM_CLICKED`, `#CONTENT_ITEMS_SELECTED` |
| List navigation data resource (`list_navigation_information`) | `sn_record_list_con.SN_LIST_NAVIGATION_CLIENT#PROPERTY_CHANGED`, `#PARAMS_UPDATE_REQUESTED` |
| Resizable panes | `now_resizable_pane.NOW_RESIZABLE_PANES#PANE_SIZES#CHANGED` |

The element for each event comes from the notes on that app. The API names come from the page file. [GH]

The Form controller handles four events by itself when "Is mapped to app Shell" is true: `CTRL_RECORD#SCREEN_STATUS_CHANGED`, `CTRL_RECORD#UPDATE_CONFIGURATION_MENU_REQUEST`, `CTRL_RECORD#PHONE_REQUESTED` and `CTRL_RECORD#FORM_LOADING_STATE_CHANGED`. [DOC]

Timing notes: "Input value set" fires when the user leaves the field, not on each key. Blur comes before click. A script that disables a button on blur can block the click that follows. [VID ELScILWb-LA 1:40] [VID Pp3uUdTHtQ0 37:06] Setting state on each key adds load and little value. [VID foQ2zFjDTQI 31:41]

**The Input component tells its text late (test OPS-1).** [TEST] `NOW_INPUT#INPUT` comes a moment after the last letter. The component code waits 250 ms. [PDI] A button that the user presses right after typing reads the old text from the state. [TEST] So `INPUT` alone is not enough for a Save button. `VALUE_SET` is, because the field loses the focus first (test PV110-PROBE; chapter 7, section 7.4.4). [TEST] `NOW_INPUT#ENTER_KEYDOWN` brings the text itself, so Enter is safe. For a button, the game looks at the state again after about 600 ms, inside a callback of `api.setState`. The component Input URL does not wait: `sn_input.NOW_INPUT_URL#INPUT` came 5 to 23 ms after each key press, 15 of 15 times. [TEST] So an Input URL can hear plain letter keys for a game (section 6.19.11).

## 6.18 Debugging scripts and events

Chapter 16 covers debugging tools. These are the habits specific to scripts and events.

**Log the event.** Add a small client script and attach it to the event:

```js
function handler({api, event}) {
  console.log(event.elementId, event.name, event);   // then read event.payload
}
```
[VID nJF6zyjL0M0 29:15] (reconstructed from the video)

The docs name `console.log(event.payload)` for the same purpose. [DOC]

**Print objects as text.** `console.log(JSON.stringify(event.payload, null, 4))` gives indented output. Joining an object to a string prints `[object Object]`. [VID cGrj_NuyAX0 38:32]

**Log the `api` object.** `console.log(api)` in a script shows its shape. [VID q08xLu2z-Qc 17:22]

**Use script mode for a quick log.** Switch a handler to script mode and log inside `evaluateEvent`. The author needs no client script record. [VID 2EV9klT590g 45:55]

**Watch state on the page.** Bind a Stylized text to `@state.<name>`. [VID Y8gfGxmj-zM 72:12]

**Pause the script.** A `debugger;` statement or a breakpoint in the browser tools works in a client script. [VID P_y1r0GncR4 38:37] [VID q08xLu2z-Qc 17:22] The Now Code Editor also has a Script Debugger with breakpoints and logpoints. [DOC]

**Read the console of the preview tab.** Errors name the script and the line. [VID pY4Cbk0N2Yk 4:10] An open console slows the page. [VID p6mWrFEmpC0 44:36]

**Know two messages.** The console error "event mapping target action is undefined" appears when a handler points at nothing. [VID qZfch57NrbY 54:52] A script that reads a missing path can stop with no message. [VID O4mu-BL92Yo 44:38]

**A key that does nothing.** A script that only a page shortcut names is not sent to the browser. The page takes the key, nothing happens, and no error shows (test OPS-1). [TEST] Chapter 11, section 11.16.7, gives the fix.

**A white page with an empty console.** The fault is on the server. Read `syslog` for the minute of the page load (chapter 16, section 16.14.2). [TEST]

**A page that stays at "Loading..." with an empty console.** The fault can be in the browser. The library of the page runtime hides its errors, but you can turn them on (chapter 16, section 16.14.2). [TEST AD2027]

**Test a handled event.** Map a temporary button to it. [VID gIePb4VuGaY 24:05]

A browser extension named Next Experience Developer Tools also shows payloads. [VID lM-swfp8pN8 18:23]

## 6.19 Worked chains

Each chain can become a test case. The record effects follow from sections 6.10 and 6.11.

### 6.19.1 Input to text, no code

1. Client state parameter `title` (String).
2. Input, event "Input value set", handler "Set client state parameter", `propName` `title`, value `@payload.value`.
3. Heading label bound to `@state.title`.

[VID ELScILWb-LA 1:40]

Stored: one `state_properties` entry; one node mapping with source `sn_input.NOW_INPUT#VALUE_SET` and an `EVENT` target on `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED`; one `STATE_BINDING` in the Heading.

### 6.19.2 Row click opens a modal with the record

1. List "Row clicked", handler "Set client state parameter" with `@payload.sys_id`.
2. A "Look up record" data resource reads the sys_id from state and refreshes.
3. A second handler, "Open or close modal dialog", with the open toggle on.

[VID 9cmCOxE2gaY 36:49]

Stored: two targets on one mapping, a `MODAL_SELECTED_RELAY_<page sys_id>` event, and a variant mapping to `sn_canvas_core.MODAL_SELECTED`.

### 6.19.3 Create a record from a script

```js
function handler({api, event, helpers, imports}) {
  const shortDescription = api.state.short_description;
  const userId = api.context.session.user.sys_id;
  const fields = `assigned_to=${userId}^short_description=${shortDescription}`;
  api.data.create_record_2.execute({
    table: '<work task table>',
    templateFields: fields,
    useSetDisplayValue: false
  });
}
```
[VID ELScILWb-LA 4:54] (reconstructed from the video; names not exact)

A Share app uses the same call: `api.data.create_record_1.execute({ table, templateFields: fields, useSetDisplayValue: '' })`. [SHARE]

### 6.19.4 After a create, read the new sys_id and refresh

```js
function handler({api, event, helpers, imports}) {
    //get sysid of created record
    const createPayload = event.payload.data.output.data.GlideRecord_Mutation;
    const table = Object.keys(createPayload)[0];
    const record = createPayload[table].sys_id.value;
    api.setState("emergencyCallSysId", record.toString());
    api.data.look_up_emergency_call.refresh();
}
```
[GH]

The script runs on the data resource's `sn_uxf.DATA_OP_SUCCEEDED` event. Test UIBT-111 confirms the link for a transform. [TEST] `EXECUTE` on a mutating transform fires `DATA_OP_SUCCEEDED`, and the payload has the result at `data.output`.

Test UIBT-208 confirms the path for Create Record. [TEST] After the create, the new sys_id is at `event.payload.data.output.data.GlideRecord_Mutation.insert_<table>.sys_id.value`. Each field is `{value, displayValue}`. For `incident` the key is `insert_incident`:

```js
{dataElemId: "create_record_1", operation: "EXECUTE",
 data: {output: {data: {GlideRecord_Mutation: {insert_incident: {
   sys_id: {value: "…"}, short_description: {value, displayValue}}}}}},
 __uxfCompositionElId: "<screen sys_id>"}
```

Two more facts from the same test: [TEST]

- `EXECUTE` uses only the operation payload. It ignores the `inputValues` stored on the `data[]` entry. With an empty payload `{}` the call returned `GlideRecord_Mutation: {insert_table_not_defined: null}`. `DATA_OP_SUCCEEDED` still fired, not `DATA_OP_FAILED`, and no record was made. So send `table` and `templateFields` in the payload.
- The look-ups on the page were not refreshed after the create. Call `refresh()` yourself, as the script above does.

### 6.19.5 Set state when a fetch succeeds

```js
function handler({api, event, helpers, imports}) {
    api.setState("stagedContentBlocks", api.data.ace_fetch_content_blocks.output);
}
```
[PDI]

The mapping sits on the data entry, with the source `sn_uxf.DATA_FETCH_SUCCEEDED` (section 6.10.9).

### 6.19.6 Keep the URL in step with a tab

```js
if (isInitialPageLoad === false) {
    api.emit('CONTENT_UPDATED', {
        params: {
            selectedTabIndex: selectedTabIndex,
            query: api.context.props.query,
            views: api.context.props.views,
            extraParams: api.context.props.extraParams
        }
    });
}
```
[PDI]

### 6.19.7 Translate, then set the tab title

```js
helpers.translate("New Catalog Item").then(
    (value) => {
        api.emit('SCREEN_STATUS_CHANGED', { "title": value });
    }
);
```
[PDI]

### 6.19.8 Filter, script, then refresh

1. Filter component, event "Filter applied", handler: client script "Apply PAR filters". The script sets the JSON parameter `parFilters`.
2. Second handler: Refresh on a look-up data resource.

[VID rK7JuNJrLEw 19:49]

The script imports the include `global.mergePARFilters`. [PDI] Read-only case UIBT-135 read the body of the include (`sys_ux_client_script_include` `8f0ec3492c5f441781f1f44f36351242`, 13,788 characters). [PDI]

- `mergePARFilters(oldFilters, newFilters)` merges two filter lists.
- `mergePARFilters.v2` returns `{parFilters, encodedQueries}`. `encodedQueries` holds one encoded query for each table.
- It handles the filter `type` values `choice`, `reference`, `boolean`, `date` and `query`.

A page script on the instance (`070f0b34372d42105408edd734924b8f`) uses it like this: [PDI]

```js
const mergePARFiltersV2 = imports["global.mergePARFilters"]().v2;
api.setState("parFilters", ({currentValue}) => mergePARFiltersV2(currentValue, appliedFilters).parFilters);
```

The body of the video's own script "Apply PAR filters" is still not a source. [UNSURE]

### 6.19.9 Declarative action to page

1. A declarative action on a card fires a client action.
2. A `sys_ux_addon_event_mapping` row targets the handled event `MY_TASKS_APPROVE`.
3. `internal_event_mappings` runs a script, sets a field mandatory and opens a modal (section 6.10.8).

[GH] [SHARE]

### 6.19.10 A clock that stops when the user leaves and opens a window at the end

Tests PV110-T13 (scoped Fluent app) and PV110-T14 (update set in Global) both run this chain. [TEST]

1. Start: a client script calls an include and passes `api` and `helpers`. The include writes the end time to one JSON state parameter and starts one timer (section 6.6.5).
2. Each step: the timer callback calls `api.setState` with a function. The function works out the seconds that are left and plans the next timer.
3. Leaving and returning: the page property `screen` and a handler on `MACROPONENT_PROPERTY_CHANGED` (section 6.9.2). On a leave the script saves the milliseconds that are left. On a return it makes a new end time from them.
4. The end: a timer sends the modal relay of the page with `api.emit` (section 6.11.4). PV110-T13 also saves the score with `api.data.<id>.execute()`.

One window opened for each game, and it showed the right points. A second run of PV110-T13 found one case that went wrong. Play again closed the window and set the points to 0 in one run, and a next game with 0 points showed the old number in the window. With `preserveState` `true` in the request that opens the window, the points were right in each game (test PV110-PROBE; chapter 7, section 7.14.5). [TEST]

### 6.19.11 Letter keys for the whole page

A page shortcut needs Alt, Ctrl or Cmd (chapter 11, section 11.16.7). Test PONDLIGHT hears W, A, S, D and the space bar in another way: an Input URL in a hidden Container that has the focus. [TEST PONDLIGHT]

1. The node. The label says which keys work:

```json
{"definition": {"id": "b14f0ac8bb74ad073bee48ebdc206756", "type": "MACROPONENT"},
 "elementId": "key_pad",
 "propertyValues": {
   "label": {"type": "TRANSLATION_LITERAL", "value": {"code": null, "comment": "",
     "message": "Steer with W A S D. The space bar lets go of a light."}},
   "manageInvalid": {"type": "JSON_LITERAL", "value": true}, "invalid": {"type": "JSON_LITERAL", "value": false},
   "manageValue": {"type": "JSON_LITERAL", "value": true}, "value": {"type": "JSON_LITERAL", "value": ""}}}
```

2. The `styles` of the Container around it. Do not use `display: none`:

```json
{"default": {"position": "absolute", "top": "0", "left": "0", "width": "1px", "height": "1px",
  "overflow": "hidden", "pointer-events": "none", "opacity": "0"}}
```

3. The node maps `sn_input.NOW_INPUT_URL#INPUT` to a client script. The letter is in `event.payload.data`. The space bar gives one space. A delete gives no letter:

```js
const key = String(event.payload?.data ?? '').toLowerCase();
```

4. The page asks for the focus after "Page ready". The game does it 300 ms after the event, and the keys then work with no click first.
5. **Each press on another component takes the focus away.** The space bar then presses that button. So every script that serves a button gives the focus back:

```js
helpers.timing.setTimeout(() => helpers.focus('key_pad'), 100);
```

**Do not empty the field from outside.** [TEST AD2027] When `value` changes from outside, the field shows the new value and loses the focus. The same happens when `value` is set to the text that was typed. Setting `''` does nothing when `value` was `''` already, so the typed text stays. For a field that stays in view, leave the letters in it and give them the colour of the ground. Focus and `INPUT` events then go on:

```json
{"default": {"--now-input--color": "17, 17, 17"}}
```

Leave step 5 out after a tap with a finger, because the keyboard of a phone may open. No phone was tried. [UNSURE] Enter and Escape make the field lose the focus, and arrow keys send no letter. A Grouped button hears arrow keys while it has the focus. [PDI] A held key most likely sends its letter again and again. If you store the presses, drop those that change nothing. [UNSURE]

## 6.20 Points a transpiler must get right

- A `CLIENT_SCRIPT` target needs a `sys_ux_client_script` row whose `macroponent` is the page. [PDI]
- A scripted property needs either a `transform` row and a `scriptSysId`, or an `inlineScript`. [GH] [SHARE]
- A client script that imports an include must list it in `sys_ux_client_script.includes`. [GH] [SHARE]
- Each translated message in a script belongs in `required_translations`. [GH]
- A target that copies the builder has the 10 keys of section 6.11.13. An older 8-key target also works (tests UIBT-24 and UIBT-34). [TEST]
- A shell handler needs the four parts of section 6.12.2. Platform pages also use a direct target in `internal_event_mappings` (section 6.12.6). [GH] [PDI]
- A handled event needs a `sys_ux_event` row, an entry in `handled_events` and a key in `internal_event_mappings`. [GH]
- A generated client script must set a new object or array in `api.setState`, never the old one changed in place. The same object gives no new render (test UIBW-19, section 6.2). [TEST]
- A generated timer callback must use the function form of `api.setState`, and that function has no side effects (tests OPS-1 and PV110-T13, section 6.5.2). [TEST]
- A page that must know when the user leaves needs the property `screen` and a state that keeps the last `isActive` (test OPS-1, section 6.9.2). [TEST]
- Set and clear the unsaved mark from the same event of the page (test OPS-1, section 6.11.9). [TEST]
- Write one macroponent, one screen and one route for each parent of a sub-page (test OPS-1, section 6.11.7). [TEST]
- Write no `'use strict'` in an include that takes `{ imports }`, and name every include of a chain in the client script (sections 6.7.3 and 6.7.4). [TEST PONDLIGHT]
- A page that hears letter keys gives the focus back after each press on another component (section 6.19.11). [TEST PONDLIGHT]
- Emoji are safe in script text and in state values. A 4-byte emoji, one with a variation selector and a joined family emoji survived the Table API write, the editor stage, the runtime and `api.setState` (test UIBW-09). [TEST] A Save in UI Builder with an emoji was not run.
- The target event of a `sys_ux_addon_event_mapping` row must be in `handled_events` of the parent page. [GH]
- `api.emit` needs the event in `dispatched_events`. [DOC] One platform script does not fit this rule (section 6.12.6). [UNSURE]
- A copy of a page template needs new sys_ids for its client scripts, and the page JSON must point at the new ids (section 6.3.11). [GH]
- A custom component event in `now-ui.json` uses the key `name`, not `action` (section 6.14). [NPM]
- Do not deploy a custom component with `--force` into a scope that holds pages (section 6.14). [NPM]
- Platform event sys_ids are stable across the sources: the same ids appear on the instance, in the GitHub apps and in the Share files. [PDI] [GH] [SHARE]

Open points, all [UNSURE]:

- Whether `event.sysId` can be `null` for every platform event. It works at runtime for two events, and UI Builder shows one error issue for each such target (test UIBT-101). [TEST]
- Whether an empty `sys_ux_client_script.type` always behaves like `default`.
- Closed: `eventMappingId` and `targetId` have no required format (test UIBT-101). [TEST]
- Which form of a translatable alert `content` in a stored payload survives a UI Builder Save.
- Closed for UI Builder 30.1.12 [TEST]: the handler accepts both alert item shapes, `status`/`content` and `type`/`message` (test UIBT-144, section 6.11.5). Other releases are not tested.
- Closed [PDI]: `TransformApiHelpers` has one member, `translateSync` (read-only case UIBT-145, section 6.5.8).
- Closed by a code read [PDI]: the contracts of `helpers.writeText`, `helpers.copyUrlToClipboard`, `helpers.getCurrentExperienceUrl`, `helpers.hasRole` and `helpers.focus` (section 6.6.7). `helpers.focus` was run in tests OPS-1 and PONDLIGHT and works (section 6.11.8). [TEST] The other calls were not run.
- Whether `helpers.translateSync` really fails in a client script, as the code says (section 6.5.8).
- Whether `passiveNavigation` inside the third argument of `helpers.navigate.to` has an effect. The code says no (section 6.6.1).
- The use of `target=preset` and `target=controller_preset` on client scripts beyond the 10 `preset` rows seen.
- The content of `sys_ux_macroponent.interactions` and `state_persistence_config` when filled.
- How a relay event reaches the shell when the variant has an empty `event_mappings` field (section 6.12.6). Test UIBT-34 answered a part: a direct target to the shell event works with an empty field. [TEST]
- Closed [TEST]: `api.emit` cannot fire a handled event of the page by its short name. It needs the full `event_name` (test UIBT-110, section 6.12.6).
- The transform script name `<elementId>/<queryId>/<property>` at a custom breakpoint. Test B1-13 answered the default case: the builder writes `<elementId>/now_default/<property>`. [TEST]
- Where the builder stores "Open in new tab" of "Open page or URL" (section 6.11.13).
- Closed [TEST]: the "Screen is dirty" check box writes `"isDirty": true` (test UIBS-41, section 6.11.9).
- Whether a sub-page loads in a modal through the relay with the four viewport keys, or through a load request before the open event (section 6.11.4).
- Closed for `admin` [TEST]: a scoped app can import a platform include that is `package_private` (test UIBT-120, section 6.3.11). For a user without the admin role the cross-scope pages open (test UIBT-200). The include buttons were not clicked. [UNSURE]
- Where the platform stores a tracked event. `sys_uxa_event` stayed at 0 rows after test UIBT-144.

Planned tests on dev435256 that close some of these points:

| Test | What it reads | Closes |
|---|---|---|
| Handler sweep: add each standard handler once on one Button. DONE: test B1-07, 2026-11-28 | The `eventMappings` target JSON for each handler of section 6.11 | The "Stored as" column for the handlers that no export shows. Result: section 6.11.13 |
| Scripted values: add a scripted property, a formula and a script handler payload, then delete the component | When the builder writes `inlineScript` and when `scriptSysId`; the orphan question. DONE: test B1-13, 2026-11-28. The builder deletes the row with the component | Sections 6.3.6 and 6.3.7. Result: section 6.11.13 |
| Responsive page: set a scripted property for one breakpoint | The script name `<elementId>/<queryId>/<property>` | Section 6.3.4 |
| Custom component deploy, then a second deploy | The `sys_ux_event` rows and their sys_ids | Section 6.14 |

The first two tests ran on 2026-11-28 as tests B1-07 and B1-13. [TEST] The responsive test with a scripted property has not run.

Other write tests ran on dev435256 on 2026-11-27 (UI Builder 30.1.12, rows from the Table API). [TEST] They confirm these sections: 6.7.2 and 6.7.3 (UIBT-39), 6.10.7 (UIBT-43), 6.10.8 (UIBT-37), 6.10.9 (UIBT-28), 6.11.1 (UIBT-24), 6.11.4 (UIBT-35), 6.11.7 (UIBT-12), 6.12.1 to 6.12.3 and 6.12.6 (UIBT-34) and 6.13.1 (UIBT-38). No test ran an update set import of these pages. Only the user `admin` opened them.
