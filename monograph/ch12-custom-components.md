# Chapter 12. Custom components

## 12.1 What a custom component is

A custom component is a user interface element that a developer writes in code. [VID V-wu7gaAzuc 24:38]
The developer writes it on a local computer, not in the instance. [VID 3okLSoPIqho 0:00]
A command-line tool then builds the code and sends the result to the instance. [VID V-wu7gaAzuc 24:38]
After that, the component shows in UI Builder next to the components from ServiceNow. [VID QjHOqdHRybk 17:41]
UI Builder is the ServiceNow editor for pages.

The code uses the Now Experience UI Framework. [VID 6MbgVMrB8vo 60:10]
The Now Experience UI Framework is a ServiceNow JavaScript library for building web components.
A web component is a custom HTML element with its own tag name, such as `x-85636-props-demo`. [GH]
This chapter calls the library "the framework".

A plain web component needs no framework. [VID rcddZre8sjE 2:28]
The developer writes a class that extends `HTMLElement`.
The class calls `this.attachShadow({mode: 'open'})`.
The call `customElements.define('popup-info', PopUpInfo)` registers the tag.
The framework does this work inside `createCustomElement` (section 12.4).

Some speakers call the code "React code". That is not correct. [VID LJRnEvM7JFM 0:00]
The framework uses JSX with the snabbdom renderer, not React. [GH]
JSX is a syntax that lets a developer write HTML-like tags inside JavaScript.
snabbdom is a small library that turns the tags into page elements.

A component holds client code only. It has no server script. [VID dPYGhL41I7s 2:04]
Server work happens in UI Builder data resources or in REST endpoints that the component calls. [VID dPYGhL41I7s 2:04]

### 12.1.1 Two ways to make a component

There are two different things with the name "component" in this book.

| Kind | Who makes it | Where the code lives | Chapter |
|---|---|---|---|
| Component made in UI Builder | A page author, in the instance | JSON in `sys_ux_macroponent.composition` | Chapter 8 |
| Custom component (this chapter) | A developer, with the CLI | Compiled JavaScript in `sys_ux_lib_source_script.script` or `sys_ux_lib_asset.content` | Chapter 12 |

CLI means command-line interface. It is a program that a developer runs by typing commands.

Both kinds end as a `sys_ux_macroponent` record and a `sys_uib_toolbox_component` record. [SHARE] [GH]
The difference is the field `sys_ux_macroponent.root_component`.
A custom component sets `root_component` and leaves `composition` as an empty list. [SHARE]

### 12.1.2 When to build one

ServiceNow staff say that most customers never need a custom component. [VID svsT5rco43Q 7:19]
One speaker says: "try to find every way to not need to create a custom component". [VID m8g-rq7ycQs 2:25]
Staff do not recommend custom components "more often than not" unless there is a specific need. [VID eOVuWMJaDrQ 20:53]

Speakers name these good reasons:

- The shipped components cannot show what the page needs. [VID m8g-rq7ycQs 2:25]
- The page needs an event that shipped components lack, such as a hover event. [VID tIzhbxppOFU 39:44]
- The page needs an external JavaScript library. [VID jFENqplU9bE 26:49]

Speakers also set a quality bar for a component. The bar has four parts. [VID QjHOqdHRybk 17:41]

- The component keeps its API stable between versions. API means application programming interface: the properties and events that others use.
- The component follows the Web Content Accessibility Guidelines (WCAG).
- The component supports translation.
- The component supports theming.

A change to a component flows to every page that uses it. [VID QjHOqdHRybk 56:18]

One speaker gives two more pieces of advice. [VID LJRnEvM7JFM 17:20]

- Check for a shipped component first.
- Keep a custom component simple, with few properties.

Demo components in the videos did these jobs. [VID 3okLSoPIqho 0:48] [VID LJRnEvM7JFM 11:39]

- A state filter with a search box.
- A list with pages and a Resolve action on each row.
- A card that calls an external API over HTTP.
- A modal with mandatory fields.

One speaker says that a custom component could always watch records for changes. [VID XnWAgdbmD6U 33:43]
Another speaker said that custom components would be able to define keyboard shortcuts. That was a plan for the Washington release. [VID ZH2_iP08dk0 8:30]

### 12.1.3 Main limits

These limits come up in many sources. Section 12.13 lists all of them.

- Nobody can edit the component in the instance. Only the compiled code is there. [VID V-wu7gaAzuc 28:36]
- Nobody can get the source back out of the instance. Keep the source in Git. [VID 6MbgVMrB8vo 8:00]
- The application scope must start with the vendor prefix of the target instance. [VID aq5Ww9NPXEc 22:11]
- The scope name has a limit of 18 characters. [VID 6MbgVMrB8vo 23:28]
- One project deploys as one scoped application. [VID CdFnaYehZPQ 47:35]

## 12.2 The framework model

The framework follows one loop. [VID CdFnaYehZPQ 11:00]

1. The component has state. State is the data that the component holds at one moment.
2. The view reads the state and returns the tags to show.
3. The user or the code sends an action. An action is a message with a type and a payload.
4. An action handler receives the action. The handler changes the state or starts an effect.
5. The view runs again with the new state.

![The framework loop: properties and state feed the view; actions go to handlers; handlers change state.](../diagrams/ch12-framework-loop.svg)

One speaker gives the rule as "properties in, actions up/out". [VID 6MbgVMrB8vo 50:13]
A parent passes data down through properties. A child sends actions up to its parent.

The building blocks have these names. [VID Kc225pt1eD4 5:52]

| Block | What it is | Main API |
|---|---|---|
| View | A function that returns JSX | `view(state, helpers)` |
| State | Private data of the component | `initialState`, `updateState` |
| Properties | Public inputs of the component | `properties`, `updateProperties` |
| Actions | Messages inside and between components | `dispatch`, `actionHandlers` |
| Effects | Side work such as an HTTP request | `createHttpEffect` |
| Behaviors | Reusable sets of properties and handlers | `behaviors` |
| Styles | SCSS for the shadow DOM of the element | `styles` |

SCSS is a CSS dialect with variables and nesting.
The shadow DOM is a private part of the page tree that belongs to one element. Outside styles do not reach into it.

## 12.3 Project layout

### 12.3.1 Files

The three ServiceNow Developer Program sample projects share one layout. [GH]

```
.builderrc            # YAML: list of archetypes
now-cli.json          # dev server, proxy and theme build settings
now-ui.json           # component manifest: what the deploy writes for UI Builder
package.json          # "module": "src/index.js"
index.js              # module.exports = {};
src/index.js          # imports every component folder
src/<tag-name>/index.js
src/<tag-name>/styles.scss
src/<tag-name>/__tests__/test.<tag-name>.js
example/element.js    # local test page: makes a DIV and puts the custom tag in it
```

| File | What it holds | Evidence |
|---|---|---|
| `.builderrc` | A YAML list with two archetypes (see below) | [GH] |
| `now-cli.json` | Settings for the local development server (section 12.6) | [GH] |
| `now-ui.json` | The component manifest (section 12.5) | [GH] |
| `package.json` | npm name, dependencies, `"module": "src/index.js"` | [GH] |
| `src/index.js` | One import line for each component folder | [GH] |
| `src/<tag-name>/index.js` | The `createCustomElement` call | [GH] |
| `src/<tag-name>/styles.scss` | Styles of the element | [GH] |
| `example/element.js` | A test instance of the component for local runs | [GH] [VID CdFnaYehZPQ 14:40] |
| `tile-icon/generic-tile-icon.svg` | The toolbox tile icon in newer projects | [GH] |

The `.builderrc` file is the same in all three sample projects. [GH]

```yaml
---
archetypes:
  - "@servicenow/cli-archetype"
  - "@servicenow/cli-component-archetype"
```

This layout is the classic layout. [NPM]
The npm package `@servicenow/generator-ui` 24.0.1 holds its templates. [NPM]
`now-cli project` used these templates up to version 24. [NPM]
The classic scaffold also writes `.editorconfig`, `.eslintignore`, `.gitignore`, `.npmignore` and `README.md`. [NPM]

The current CLI, `@servicenow/cli` 30.2.0, has a different template. [NPM]
Section 12.7 explains the versions. The current template differs in these points. [NPM]

| Point | Classic template (24.0.1) | Current template (30.2.0) |
|---|---|---|
| `.builderrc` | Present | Absent |
| Archetype packages in `package.json` | Present | Absent |
| Toolbox icon in `now-ui.json` | `uiBuilder.icon` | `uiBuilder.tileIcon`, with an SVG file in `tile-icon/` |
| `engines` in `package.json` | `node >=8.6.0`, `npm >=5.3.0` | `node >=22` |
| `.nvmrc` | Absent | `v22.5.1` |
| `@servicenow/ui-core` version | The text `quebec` | The newest npm version at scaffold time |
| Test stub title | `<tag> Test` | `Test stub` |

`example/element.js` is the same file in both templates. [NPM]
This project did not trace the full file list of a 30.2.0 `project` run. [UNSURE]

The `project` command has rules for its inputs. [NPM]

- The command runs only in a folder with no files. The error is "Cannot scaffold a project in a non-empty folder!". Sub-folders are allowed.
- The project name must be a valid npm package name.
- The name must contain at least one `-`. It starts with a letter and ends with a letter or a digit.
- The name holds only the characters `a-z`, `0-9` and `-`. It cannot hold `--`.

These name rules apply to the part after an npm scope such as `@myorg/`. [NPM]

The scaffold makes one test stub for each component. [GH]

```js
describe('x-85636-props-demo Test', () => {
	it('should be true', () => {
		expect(true).toBe(true);
	});
});
```

A project can split a component over more files. [VID qVzkxmm22x0 23:28]
The counter sample has `counter.js` for the definition and `view.js` for the view. [GH]
One speaker advises to keep `index.js` as the import and export entry only. [VID 6MbgVMrB8vo 10:30]
A second component is a new folder under `src/` with its own `index.js` and `styles.scss`. [VID hQB6HalLx0M 22:18]
The parent imports it with a line such as `import '../meetup-group';`. [VID hQB6HalLx0M 22:18]

### 12.3.2 npm packages

| Package | What it gives | Evidence |
|---|---|---|
| `@servicenow/ui-core` | `createCustomElement`, `actionTypes` | [GH] |
| `@servicenow/ui-renderer-snabbdom` | Default export: the renderer. Named export: `Fragment` | [GH] |
| `@servicenow/ui-effect-http` | `createHttpEffect` | [GH] |
| `@servicenow/cli-archetype`, `@servicenow/cli-component-archetype` | Build rules | [GH] |
| `@servicenow/cli-archetype-dev`, `@servicenow/cli-component-archetype-dev` | Development build rules | [GH] |
| `@servicenow/sass-kit` | SCSS variables, functions and mixins (`@import '@servicenow/sass-kit/host';`) | [GH] |
| `@servicenow/sass-theme` | Theme SCSS for local runs | [GH] |
| `@servicenow/behavior-rtl` | Right-to-left text support | [GH] |
| `@servicenow/library-translate` | Translation helper | [GH] |
| `@servicenow/now-button`, `now-icon`, `now-loader`, `now-heading`, `now-avatar`, `now-label-value`, `now-toggle`, `now-collapse`, `now-dropdown`, `now-input`, `now-split-button` | Shipped components to use inside a custom component | [GH] |

The sample projects pin versions in different ways. [GH]

| Project | Core packages | `now-*` components | Archetype |
|---|---|---|---|
| now-experience-component-examples | dist-tag `orlando` | dist-tag `orlando` | not noted |
| uib-component-events-blog | dist-tag `quebec` | `^19.8.2-ecd` | `19.0.0` |
| Menu Builder | dist-tag `quebec` | `^19.8.2-ecd` | `22.0.0` |
| ui-framework-react-wrapper | `24.1.1` | none | not noted |
| servicenow-test-task (GitLab) | dist-tag `orlando` | not noted | `17.0.3` |

The last row is a GitLab repository from 2020 with five components in the scope `x_527524_test_in_1`. [GH]
It holds source only and no deployed records. [GH]
Its manifest lists `innerComponents` with the npm scope, such as `"@servicenow/now-modal"`. [GH]
The other samples write the bare tag, such as `"now-button"`. [GH]

A dist-tag is a name on npm that points at one version of a package.
The newest version of `@servicenow/ui-core` on npm is 24.1.1. [NPM]
The classic template writes the text `quebec` for the framework packages, also in CLI version 24.0.1. [NPM]

The `engines` entry in the samples asks for node `>=8.6.0` and npm `>=5.3.0`. [GH]
The classic template has the same entry. The current template asks for node `>=22`. [NPM]
Section 12.7.12 lists the Node.js versions for each CLI version.

The current CLI needs three more development packages in the project. [NPM]
They are `sass`, `@babel/runtime` and `ajv`.
When one is missing, the CLI runs `npm install <name>@<version> --exact --save-dev` by itself. [NPM]

### 12.3.3 Tag names and scope names

A scoped component tag has the form `x-<vendor prefix>-<name>`. [GH]
Real tags are `x-85636-props-demo`, `x-759224-menu-builder-uic`, `x-827743-clickable-wrapper` and `x-363288-uib-drawer`. [GH] [SHARE]
The vendor prefix is the company code of the instance.
The system property `glide.appcreator.company.code` holds the company code. [GH] [VID 4DcI7rAA3ls 0:58]
A personal developer instance has a numeric code. ServiceNow internal instances use `snc`. [VID aq5Ww9NPXEc 22:11]
On the instance dev435256, the value of the property is `906694`. [PDI]

The CLI code builds the tag from the project name. [NPM]

| Vendor prefix | Tag that the CLI builds | Example |
|---|---|---|
| Starts with a letter | `<prefix>-<name>` | `snc-quiznow-game` |
| Starts with a digit | `x-<prefix>-<name>` | `x-906694-uibm-hello` |

The CLI writes the name in lowercase with hyphens. [NPM]
The CLI then checks the tag with the npm package `validate-element-name`. [NPM]
With `project --offline`, the CLI reads no prefix from the instance. [NPM]
The tag then has no prefix, and a later deploy rejects it. [NPM]

The deploy checks every tag again. [NPM]
A tag must start with `<prefix>-` or `x-<prefix>-`.
The error text is `Component tag name "…" must start with the vendor prefix`. [NPM]

The CLI code also has rules for the scope name. [NPM]

| Rule | Detail |
|---|---|
| Length | At most 18 characters (`MAX_SCOPE_LENGTH = 18`) |
| Characters | Only `a-z`, `0-9` and `_`, with no double underscore |
| Start | `x_` and then a letter or a digit |
| End | A letter or a digit |
| Too long | The CLI cuts the name to 18 characters and prints a warning |

The official documents give the format `x_customerprefix_componentname` and "Maximum: 18 characters". [DOC]
On dev435256, the fixed part `x_906694_` uses 9 characters. So 9 characters are left for the name. [PDI] [NPM]

Tag names follow the web component rules.

- The name must contain a hyphen. [VID LJRnEvM7JFM 5:56] [PDI]
- The name is lowercase and alphabetic. [VID 57kbG-dRxJ4 4:52]
- The name cannot start with a digit. [VID 57kbG-dRxJ4 4:52]

The hint text of the field `sys_ux_lib_component.tag` says the same: "Custom element tag name, following Web Components naming convention (must include hyphen)". [PDI]

The tag and the scope share the vendor prefix but have different shapes. [SHARE]

| Tag (`sys_ux_lib_component.tag`) | Scope (`sys_app.scope`) | Source |
|---|---|---|
| `x-827743-clickable-wrapper` | `x_827743_clickab_0` | [SHARE] |
| `x-758728-tui` | `x_758728_tui` | [SHARE] |
| `x-363288-uib-drawer` | `x_363288_uib_drawr` | [SHARE] |
| `x-85636-props-demo` | `x_85636_btt_prop_1` | [GH] |
| `x-759224-menu-builder-uic` | `x_759224_menu_bu_1` | [GH] |
| `snc-quiznow-game` | `x_snc_quiznow_game` | [GH] |
| `example-counter` and others | `x_now_components` | [GH] |

The tag uses hyphens. The scope uses underscores. The name parts can differ. [SHARE]
The component name and the scope name need not match. [VID aq5Ww9NPXEc 22:11]
One speaker advises not to repeat the scope in the component name. [VID 57kbG-dRxJ4 16:12]

Helper elements inside a project may have tags with no prefix. [GH]
Examples are `menu-ui`, `menu-tree`, `menu-item`, `menu-editor` and `agent-assist-item`. [GH]

**A vendor prefix of digits only.** One Stack Overflow question shows a trap with the tag name. [COMM] ([Stack Overflow question 60667115](https://stackoverflow.com/questions/60667115), 2020)

- The tool put the vendor code in front of the project name. The code was a number, `299742`. The tag became `299742-nowjedi-hello`.
- The browser refused the tag. A custom element name must start with a letter. This is a rule of the HTML standard, not of ServiceNow.
- The scoped form `x-<vendor prefix>-<name>` starts with a letter, so it does not have this fault.
- The report is from 2020 and the old CLI. We have not tested a numeric company code. The company code of dev435256 is `906694`, also a number, and our deploy tests used tags of the scoped form (section 12.7.14). [TEST for the scoped form only]

## 12.4 createCustomElement

`createCustomElement(tagName, config)` registers one custom element. [GH]
The first argument is the tag name. The second argument is a config object.

```js
import {createCustomElement, actionTypes} from '@servicenow/ui-core';
import snabbdom, {Fragment} from '@servicenow/ui-renderer-snabbdom';
import styles from './styles.scss';
```

### 12.4.1 Config keys

| Key | Type | What it holds | Example | Evidence |
|---|---|---|---|---|
| `renderer` | object | The render engine. Every sample has it. | `{type: snabbdom}` | [GH] |
| `view` | function | Returns the JSX to show | `(state, helpers) => <div/>` | [GH] |
| `initialState` | object | First values of the private state | `{tally: 0}` | [GH] |
| `properties` | object | Public inputs, one key for each property | `{table: {default: ''}}` | [GH] |
| `actionHandlers` | object | One handler for each action type | `{'NOW_BUTTON#CLICKED': fn}` | [GH] |
| `styles` | string | Compiled CSS for the shadow DOM | imported SCSS | [GH] |
| `behaviors` | array | Reusable behavior objects | `[rtlBehavior]` | [GH] |
| `events` | object | Seen once as `events: {}`. Its meaning is not known. | `{}` | [GH] [UNSURE] |

A video also names a `transformState` key. The line as typed in that video is not sure. [VID kr-9imEmOpo 18:04] [UNSURE]

A project can keep handlers in another module and spread them into the config. [GH]
The checklist sample writes `...checklistActions`, where the module exports `{actionHandlers: {...}}`. [GH]

### 12.4.2 The view

The view is a function with two arguments. [GH]

```js
const view = (state, {updateState, dispatch, updateProperties}) => {
	return (<div>...</div>);
};
```

| Argument | What it holds | Evidence |
|---|---|---|
| `state` | The private state. `state.properties` holds the properties. | [GH] |
| `updateState` | Function that changes the private state | [GH] |
| `dispatch` | Function that sends an action | [GH] |
| `updateProperties` | Function that changes the component's own properties | [GH] |

The view returns one top-level element. [VID dPYGhL41I7s 5:24]
A developer wraps JSX that spans many lines in parentheses. [VID dPYGhL41I7s 5:24]
`Fragment` from `@servicenow/ui-renderer-snabbdom` groups sibling elements with no wrapper tag. [GH]

The JSX is snabbdom JSX. It has its own attribute rules. [GH]

| Need | Syntax | Example | Evidence |
|---|---|---|---|
| Show a value | braces, no quotes | `<div>Value: {tally}</div>` | [GH] |
| DOM event | `on-<event name>` | `on-click={fn}`, `on-keypress`, `on-keydown`, `on-blur`, `on-dblclick`, `on-input` | [GH] [VID CdFnaYehZPQ 19:20] |
| CSS class | `className` | `className="card"` | [GH] |
| List item identity | `key` | `key={id}` | [GH] |
| Element reference | `ref` | `ref={item.sys_id}` | [GH] |
| snabbdom hook | `hook-<hook name>` | `hook-insert={vnode => vnode.elm.focus()}` | [GH] |
| Property of a child element | camelCase or kebab-case | `itemId={...}`, `card-id={card.cardId}`, `tooltip-content="Undo"` | [GH] |
| Object, array or function as a property | braces | `items={dataFormat.itemOne}`, `configAria={{"button":{"aria-label":""}}}` | [GH] |
| Boolean property | bare name | `<now-toggle checked={active} manageChecked />` | [GH] |

The renderer calls `element.addEventListener(eventName)` for each `on-` attribute. [VID dPYGhL41I7s 10:21]
The same syntax works for custom events. [VID dPYGhL41I7s 10:21]
A DOM click handler is not an action. [VID Kc225pt1eD4 5:52]

Conditions and lists use plain JavaScript. [VID dPYGhL41I7s 13:48]
A developer uses `if`, `switch` or a ternary for conditions and `Array.prototype.map` for lists.

```js
<ul>{state.properties.items.map(item => <li>{item}</li>)}</ul>
```

One sample project calls `dispatch` and `updateState` directly inside the view. [GH]
That code runs on every render. It works, but it is a bad pattern. [GH]

### 12.4.3 State

`initialState` sets the first values. [GH]

```js
initialState: {isLoading: true, userResult: {}}
```

`updateState` has two forms. [GH]

| Form | Example | What it does | Evidence |
|---|---|---|---|
| Object | `updateState({tally: tally + 1})` | Shallow merge into the state | [GH] |
| Operation | `updateState({path: 'items', operation: 'concat', value: [...]})` | The checklist sample uses it with a list of items | [GH] |
| Operation | `updateState({path: 'items', operation: 'unshift', value: {...}})` | The checklist sample uses it with one new item | [GH] |

The sources show only the operations `concat` and `unshift`. [GH]
State is private to the element and the framework treats it as immutable. [VID CdFnaYehZPQ 11:00]

### 12.4.4 Properties

Properties are the public inputs. The view reads them as `state.properties.<name>`. [GH]

```js
properties: {
	table:  {default: ''},
	sysid:  {default: ''},
	fields: {default: {short_description: {displayValue: 'email', value: 'email', visible: true}}},
	cardId: {default: 0, reflect: false},
	draggable: {default: 'true', reflect: true},
	itemsLeft: {computed({items = []}) { return items.filter(item => !item.active).length; }},
	title: {},
	lane: {}
}
```

| Option | Type | What it does | Evidence |
|---|---|---|---|
| `default` | any JSON value | The value when the parent sets nothing | [GH] |
| `reflect` | boolean | `true` copies the property to the HTML attribute. The default value is not stated. | [GH] [UNSURE] |
| `computed` | function | Derives the value from other properties. Code reads it like any property. | [GH] |
| (no option) | `{}` | Declares a property with no default | [GH] |

Ways to set a property:

- An HTML attribute in the test page: `<example-customer-360 table="incident" sysid="85071a...">`. [GH]
- A JSX attribute from a parent element: `<child group={group}>`. [VID kr-9imEmOpo 18:04]
- A binding in UI Builder, once the property is in `now-ui.json` (section 12.9). [GH]
- The component itself: `updateProperties({filter: FILTER.ALL})`. [GH]

A call to `updateProperties` changes the property and renders the view again. [VID dPYGhL41I7s 12:12]

Each change of a property sends the action `actionTypes.COMPONENT_PROPERTY_CHANGED`. [GH]
The payload has the key `value`. The agent assist sample reads `action.payload.value`. [GH]
The sources do not show other payload keys.

One sample has a name mismatch. [GH]
Its `now-ui.json` declares `sysId`, the element declares `sysid`, and the test page sets `sysid`.
The property name in `now-ui.json` must match the key in `createCustomElement`. [GH]

### 12.4.5 Actions, dispatch and action handlers

`dispatch(type, payload)` sends an action. [GH]
The view can call it. A handler can call it.

An action object has these parts. [GH]

| Part | What it holds |
|---|---|
| `action.type` | The action name, a string |
| `action.payload` | The data sent with the action |
| `action.meta` | Extra data. `action.meta.appended` holds what a child got through `append-to-meta`. |
| `action.preventDefault()` | A function. The checklist sample calls it on a toggle action. |

A handler receives one object. The sample code names it `coeffects`. [GH]

| Key | What it holds | Evidence |
|---|---|---|
| `action` | The action object | [GH] |
| `state` | The current state, with `state.properties` | [GH] |
| `properties` | The current properties | [GH] |
| `dispatch` | Sends another action | [GH] |
| `updateState` | Changes the state | [GH] |
| `updateProperties` | Changes the properties | [GH] |
| `host` | The element itself. One project reads `host.shadowRoot`. | [GH] |

A handler has three forms. [GH]

```js
actionHandlers: {
	// 1. A function
	[SEARCH_REQUESTED]: ({dispatch, updateState, action}) => { /* ... */ },

	// 2. An effect object from a factory
	[FETCH]: createHttpEffect('/api/now/table/:table', {pathParams: ['table']}),

	// 3. A config object
	'NOW_TOGGLE#CHECKED_SET': {
		stopPropagation: true,
		effect: ({action, dispatch}) => { /* ... */ }
	}
}
```

**Bubbling.** An action moves up through the parent custom elements. [GH]
A parent handles the action of a child when it has a handler with the same type. [GH]
`stopPropagation: true` stops the action at that handler. [GH]

The samples show three cases. [GH]

- `example-checklist-item` handles `'NOW_TOGGLE#CHECKED_SET'` with `stopPropagation: true`. It calls `action.preventDefault()`. Then it sends `CHECKLIST_ITEM_UPDATED`, and the parent `example-checklist` handles that.
- `example-lane` handles `DROPPED` and sends `CARD_DROPPED`. `example-task-board` handles it with `stopPropagation: true`.
- In the Menu Builder, nested copies of one element all receive the action. The handler must check the id: `if (id === tree.id && action === "collapse")`.

**Actions of shipped components.** The names have the form `COMPONENT_NAME#EVENT`. [GH]

| Action name | Payload fact | Evidence |
|---|---|---|
| `NOW_BUTTON#CLICKED` | none used | [GH] |
| `NOW_BUTTON_ICONIC#CLICKED` | none used | [GH] |
| `NOW_TOGGLE#CHECKED_SET` | none shown | [GH] |
| `NOW_INPUT#VALUE_SET` | `action.payload.value`; fires on blur | [VID ydtlrsFjwBA 33:11] [VID qVzkxmm22x0 41:13] |
| `NOW_INPUT#INPUT` | not shown | [VID ydtlrsFjwBA 33:11] |
| `NOW_INPUT#INVALID_SET` | `value` (`true` when the field is not valid) and `fieldValue`, seen on a UI Builder page (test PV110-T4) | [VID ydtlrsFjwBA 33:11] [TEST] |
| `NOW_DROPDOWN#SELECTED_ITEMS_SET` | `action.payload.value` is an array | [VID qVzkxmm22x0 41:13] [UNSURE] |

One speaker warns not to handle actions of shipped components that the documents do not list. [VID 6MbgVMrB8vo 50:13]

**Telling children apart.** Two attributes add data to the action of a child. [GH]

| Attribute | Where the data arrives | Example |
|---|---|---|
| `append-to-meta={{elementId: "undo"}}` | `action.meta.appended.elementId` | undo button |
| `appendToPayload={{itemId}}` | `action.payload.itemId` | delete button of a checklist item |

The video on `now-dropdown` names three events: item clicked, opened set and selected items set. [VID qVzkxmm22x0 28:17]
The video does not show the exact action names for the first two.

**Actions that leave the component.** An action that no handler stops goes out of the component. [GH]
The hosting page can then handle it. Section 12.9.3 shows the full path to UI Builder.
The customer 360 sample sends `PREVIEW_RECORD` with the payload `{table: 'sys_user', sys_id}`. [GH]
No handler for it is in the repository. What handles it is not sure. [UNSURE]

### 12.4.6 Lifecycle actions

The framework sends lifecycle actions by itself. Their names are in `actionTypes` from `@servicenow/ui-core`. [GH]

| Action | When | Evidence |
|---|---|---|
| `COMPONENT_BOOTSTRAPPED` | "dispatched once after element is initially connected" | [GH] [VID 6MbgVMrB8vo 13:55] |
| `COMPONENT_PROPERTY_CHANGED` | After a property changes. Payload has `value`. | [GH] |
| `COMPONENT_CONNECTED` | Used in one video to start the first fetch. A digest writer rebuilt the code. | [VID CdFnaYehZPQ 35:55] [UNSURE] |

The repositories use only the first two. [GH]
No source in this project shows `COMPONENT_RENDERED`, `COMPONENT_DISCONNECTED`, `COMPONENT_DOM_READY` or `COMPONENT_ERROR_THROWN`. [UNSURE]

In a behavior, the `COMPONENT_BOOTSTRAPPED` payload carries the options of the behavior at `action.payload.options`. [GH]

A fetch on the connect action alone runs once. [VID CdFnaYehZPQ 35:55]
A component that must fetch again on new input also handles `COMPONENT_PROPERTY_CHANGED`. [VID CdFnaYehZPQ 35:55]
The speaker wraps that handler in a lodash `debounce` of 250 ms. [VID CdFnaYehZPQ 35:55]

### 12.4.7 Effects: HTTP

An effect is side work that a handler starts, such as a network request.
`createHttpEffect(url, options)` comes from `@servicenow/ui-effect-http`. [GH]
The handler key is the action that starts the request. [GH]
The payload of that action supplies the values that the options name. [GH]

| Option | Example | What it does | Evidence |
|---|---|---|---|
| `method` | `'POST'`, `'PUT'`, `'DELETE'` | HTTP method. Reads give no method, so GET is the default. | [GH] |
| `pathParams` | `['table', 'sysId']` | Payload keys that replace `:name` tokens in the URL | [GH] |
| `queryParams` | `['sysparm_query', 'sysparm_limit']` | Payload keys sent in the query string | [GH] |
| `dataParam` | `'data'` | Payload key sent as the request body | [GH] |
| `startActionType` | `CHECKLIST_LOAD_STARTED` | Action sent when the request starts | [GH] |
| `successActionType` | `INCIDENT_FETCH_SUCCEEDED` | Action sent with the response body as payload | [GH] |
| `errorActionType` | `KB_KNOWLEDGE_FETCH_FAILED` | Action sent on failure | [GH] |

The success payload is the response body. A Table API read gives `action.payload.result`. [GH]
The error payload has `statusText` and `data.error.message`. [GH]

URLs in the samples: [GH]

- `/api/now/table/:table/:sysId`
- `/api/now/table/:table`
- `/api/now/table/vtb_task` and `/api/now/table/vtb_task/:id`
- `api/now/ui/user/current_user`, which returns `result.user_sys_id`

A component can call a Scripted REST API on the instance in place of an external API. [VID 6MbgVMrB8vo 34:57]
Then the data source can change with no new deploy. [VID 6MbgVMrB8vo 34:57]
A relative URL fails on an instance that does not have that Scripted REST API. [VID 6MbgVMrB8vo 59:21]

### 12.4.8 Effects: GraphQL

No repository in this project imports `createGraphQLEffect` or `@servicenow/ui-effect-graphql`. [GH]
One speaker said in 2020 that `createGraphQLEffect` was for internal use only. [VID 6MbgVMrB8vo 30:31]
This book has no evidence for its options. [UNSURE]

The platform has one related table. `sys_ux_lib_presource` holds GraphQL queries that a component wants loaded early. [PDI]
The instance dev435256 has 33 rows, all in ServiceNow scopes. [PDI]
No custom component in the sources ships such a row. [SHARE] [GH]

### 12.4.9 Behaviors

A behavior is a reusable object with `name`, `properties`, `actionHandlers` and `eventHandlers`. [GH]
A component lists behaviors in two ways. [GH]

```js
behaviors: [rtlBehavior]
behaviors: [{behavior: dragBehavior, options: {getData(coeffects) { /* ... */ }}}]
```

| Behavior key | What it holds | Evidence |
|---|---|---|
| `name` | Name of the behavior | [GH] |
| `properties` | Properties that the behavior adds to the element | [GH] |
| `actionHandlers` | Handlers that the behavior adds | [GH] |
| `eventHandlers` | List of `{events: [...], effect(coeffects)}` for DOM events on the host element | [GH] |

In an `eventHandlers` effect, the native event is at `action.payload.event`. [GH]

The task board sample has a drag behavior and a drop behavior. [GH]

```js
export const dragBehavior = {
	name: 'dragBehavior',
	properties: {draggable: {default: 'true', reflect: true}},
	actionHandlers: {
		[COMPONENT_BOOTSTRAPPED]({updateState, action: {payload: {options}}}) {
			updateState({getData: options.getData})
		}
	},
	eventHandlers: [{
		events: ['dragstart'],
		effect(coeffects) {
			const {state: {getData}, action: {payload: {event}}} = coeffects;
			event.dataTransfer.setData('application/json', JSON.stringify(getData(coeffects)));
		}
	}]
};
export const dropBehavior = {
	name: 'dropBehavior',
	eventHandlers: [
		{events: ['dragover'], effect({action: {payload: {event}}}) { event.preventDefault(); }},
		{events: ['drop'], effect({dispatch, action: {payload: {event}}}) {
			dispatch(DROPPED, {data: JSON.parse(event.dataTransfer.getData('application/json'))});
		}}
	]
};
```

`@servicenow/behavior-rtl` adds right-to-left support. [GH]
The SCSS side uses the mixin `@include now-mx-rtl-property(margin-left, auto);`. [GH]

### 12.4.10 Slots

A slot is a named place in a component where a parent puts its own content.
The framework uses standard web component slots. [GH]

```js
// child: declares slots; the second one has fallback content
<slot name="title" />
<slot name="attr"><p>None</p></slot>

// parent: fills the slots
<span slot="title">...</span>
<dl slot="attr">...</dl>
```

A custom component can open slots to UI Builder. The author chooses which slots to open. [VID ak2cGXClaJ0 19:41]
The deploy records the slots in `sys_ux_macroponent.root_component_definition` (section 12.8.9). [SHARE]
Slotted content lives outside the shadow tree of the component. [VID 6MbgVMrB8vo 57:42]
Whether a slotted component can send an action to the component that holds the slot is not sure. [VID 6MbgVMrB8vo 57:42] [UNSURE]
The manifest schema in the CLI package has the key `slots` for a component. It is a list of strings. [NPM]
No manifest in the sources uses the key. [GH] Test UIBT-155 used `"slots": ["header", "footer"]`. [TEST] The deploy wrote `{"availableSlots":["header","footer"]}` and no slot row. UI Builder showed the slot `header` under the component in the content tree. A slot that the code has but the manifest does not list was not shown. Section 12.5.7 lists the schema, and section 12.5.8 the result.

### 12.4.11 Full examples

**Counter.** This is the smallest full example. It uses state only. [GH]

```js
// counter.js
createCustomElement('example-counter', {
	renderer: {type: snabbdom},
	view,
	initialState: {tally: 0},
	styles: style
});

// view.js
export default (state, {updateState}) => {
	const {tally} = state;
	return (
		<div>
			<h2>Click Counter</h2>
			<span><button type="button" on-click={() => updateState({tally: tally + 1})}>Increment</button></span>
			<span><button type="button" on-click={() => updateState({tally: 0})}>Clear</button></span>
			<div>Value: {tally}</div>
		</div>
	);
};
```

**Properties.** This example reads two properties and changes one. A digest writer rebuilt it from a video. [VID dPYGhL41I7s 5:24] [UNSURE]

```js
import { createCustomElement } from '@servicenow/ui-core';
import snabbdom from '@servicenow/ui-renderer-snabbdom';
import styles from './styles.scss';

const view = (state, { updateProperties }) => {
	const updateName = () => updateProperties({ name: 'World' });
	return (
		<div>
			<h1>Hello {state.properties.name}</h1>
			<ul>{state.properties.items.map(item => <li>{item}</li>)}</ul>
		</div>
	);
};

createCustomElement('x-my-component', {
	renderer: { type: snabbdom },
	view,
	properties: { name: { default: 'Travis' }, items: { default: [] } },
	styles
});
```

**Event to UI Builder.** This is the complete file of the events demo. [GH]

```js
import {createCustomElement} from '@servicenow/ui-core';
import snabbdom from '@servicenow/ui-renderer-snabbdom';
import styles from './styles.scss';
import '@servicenow/now-button';

const view = (state, {updateState}) => {
	return (
		<div><now-button label="Fire Event" variant="secondary" size="md" icon="fire-fill" configAria={{"button":{"aria-label":""}}} tooltipContent="Fire an event"></now-button></div>
	);
};

createCustomElement('x-85636-props-demo', {
	actionHandlers: {
		'NOW_BUTTON#CLICKED': ({ dispatch }) => {
			dispatch('EVENT_FIRED', {
				'event-payload': 'I cannot believe this worked'
			});
			console.log('I been clicked');
		}
	},
	renderer: {type: snabbdom},
	view,
	styles
});
```

**Fetch chain.** The customer 360 sample loads an incident, then its caller. [GH]

```js
// getHttpEffect.js
export const getHttpEffect = ({successActionType, errorActionType}) =>
	createHttpEffect('/api/now/table/:table/:sysId', {
		pathParams: ['sysId', 'table'], successActionType, errorActionType
	});

// actionHandlers.js
[actionTypes.COMPONENT_BOOTSTRAPPED]: ({dispatch, updateState, properties}) => {
	const {table, sysid} = properties;
	if (table === INCIDENT_TABLE && sysid) {
		updateState({isLoading: true});
		dispatch(INCIDENT_FETCH_REQUESTED, {sysId: sysid, table});
	}
},
[INCIDENT_FETCH_REQUESTED]: getHttpEffect({successActionType: INCIDENT_FETCH_SUCCEEDED, errorActionType: INCIDENT_FETCH_FAILED}),
[INCIDENT_FETCH_SUCCEEDED]: ({dispatch, action, updateState}) => {
	const {payload: {result}} = action;
	if (result && result.caller_id && result.caller_id.value)
		dispatch(USER_FETCH_REQUESTED, {sysId: result.caller_id.value, table: USER_TABLE});
	else updateState({isLoading: false});
},
```

**Create, update and delete.** The checklist sample writes to the table `vtb_task`. [GH]

```js
[CREATE_ITEM_REQUESTED]: createHttpEffect(URL_TASK_TABLE, {method: 'POST', dataParam: 'data', successActionType: CREATE_ITEM_SUCCEEDED}),
[UPDATE_ITEM_REQUESTED]: createHttpEffect(URL_UPDATE_TASK, {method: 'PUT', dataParam: 'data', pathParams: ['id']}),
[DELETE_ITEM_REQUESTED]: createHttpEffect(URL_UPDATE_TASK, {method: 'DELETE', pathParams: ['id']}),
// start one: dispatch(UPDATE_ITEM_REQUESTED, {data: {...payload}, id: payload.itemId});
```

**Search with debounce.** A digest writer rebuilt this from a video. The action names are examples. [VID CdFnaYehZPQ 35:55] [UNSURE]

```js
const {COMPONENT_CONNECTED, COMPONENT_PROPERTY_CHANGED} = actionTypes;

const requestSearchResults = ({properties, dispatch}) => {
	if (properties.searchText) {
		dispatch('SEARCH_RESULTS_REQUESTED', {
			table: 'kb_knowledge',
			sysparm_query: `short_descriptionLIKE${properties.searchText}`
		});
	}
};

actionHandlers: {
	[COMPONENT_CONNECTED]: requestSearchResults,
	[COMPONENT_PROPERTY_CHANGED]: debounce(requestSearchResults, 250),
	SEARCH_RESULTS_REQUESTED: createHttpEffect('/api/now/table/:table', {
		pathParams: ['table'],
		queryParams: ['sysparm_query'],
		startActionType: 'SEARCH_RESULTS_STARTED',
		successActionType: 'SEARCH_RESULTS_FETCHED'
	}),
	SEARCH_RESULTS_STARTED: ({updateState}) => updateState({showLoading: true}),
	SEARCH_RESULTS_FETCHED: ({action, updateState}) =>
		updateState({searchResults: action.payload.result, showLoading: false})
}
```

**Private actions to public events.** The Menu Builder root element turns helper actions into three public events. [GH]

```js
actionHandlers: {
	INPUT_UPDATED:    ({action: {payload}, dispatch}) => { dispatch("MENU_UPDATED", {menu: payload}); },
	MENU_ITEM_EDITED: ({action: {payload}, dispatch}) => { dispatch("TREE_UPDATED", {tree: payload}); },
	IMPORTED_JSON:    ({action: {payload}, dispatch}) => { dispatch("JSON_IMPORTED", {json: payload}); },
},
```

### 12.4.12 Presentational and connected components

A presentational component holds no data. It gets data through properties and sends events. [GH]
A connected component fetches its own data from the server. [VID aq5Ww9NPXEc 24:16]

The Menu Builder is presentational. [GH]
The UI Builder page owns the state. The page handles `TREE_UPDATED`, `MENU_UPDATED` and `JSON_IMPORTED`. [GH]
The page sends results back through the properties `menuTree` and `importJSON`. [GH]
The README of that project says: "Components should be presentational if possible". [GH]
It adds that a connected component is better when the server exchange is complex and reused. [GH]

One speaker describes a mixed pattern. [VID 6MbgVMrB8vo 50:13]
A top "data" component fetches the data. It passes the data as properties into presentational components.

### 12.4.13 From a Service Portal widget to a component

A Service Portal widget is the page building block of the older Service Portal. Its record is in the table `sp_widget`.
One video maps the parts of a widget to the parts of a component. [VID dPYGhL41I7s 0:32]

| Service Portal widget | Custom component |
|---|---|
| `sp_widget` record, edited in the instance | Local files, deployed with the CLI |
| HTML template | JSX in the view |
| `{{value}}` | `{value}` |
| Instance options | `properties` |
| `ng-click` | `on-click` |
| `ng-if` | plain `if` |
| `ng-repeat` | `array.map()` |
| Server script | none |
| CSS field | `styles.scss` |

The video does not cover actions, lifecycle actions, behaviors or the CLI. [VID dPYGhL41I7s 0:32]

## 12.5 now-ui.json key by key

`now-ui.json` is the manifest of the project. [GH]
A manifest is a file that describes what a package holds.
The deploy reads it to make the UI Builder records. [GH]
Nothing fills it from `index.js`. The developer keeps the two files in step by hand. [GH]

The top level has two keys in every sample. [GH]
The schema in the CLI package allows more keys. Section 12.5.7 lists them. [NPM]

```json
{
  "components": { "<tag-name>": { } },
  "scopeName": "x_759224_menu_bu_1"
}
```

Sections 12.5.1 to 12.5.6 show what real manifests hold. Section 12.5.7 shows what the CLI accepts. Section 12.5.8 shows what each key becomes on the instance (test UIBT-155).

### 12.5.1 Top level

| Key | Type | What it holds | Example | Evidence |
|---|---|---|---|---|
| `scopeName` | string | The application scope that the deploy writes into | `x_85636_btt_prop_1` | [GH] |
| `components` | object | One key for each top-level tag to register | `{"x-85636-props-demo": {...}}` | [GH] |

`scopeName` must use the vendor prefix of the target instance. [GH] [VID aq5Ww9NPXEc 22:11]
The Menu Builder README tells contributors to change it to `x_[your vendor prefix]_menu_bu_1`. [GH]
Helper elements that only live inside another component are not keys of `components`. [GH]

### 12.5.2 components.&lt;tag&gt;

| Key | Type | What it holds | Evidence |
|---|---|---|---|
| `innerComponents` | string[] | Tags that the component renders inside itself | [GH] |
| `uiBuilder` | object | Makes the component available in UI Builder | [GH] |
| `properties` | object[] | Properties that show in the UI Builder configuration panel | [GH] |
| `actions` | object[] | Events that UI Builder can bind handlers to | [GH] |

**innerComponents.** The list holds shipped components and the project's own helper elements. [GH]
Real values: `"now-icon"`, `"now-loader"`, `"now-heading"`, `"now-button"`, `"now-toggle"`, `"now-avatar"`, `"now-label-value-stacked"`, `"now-label-value-inline"`, `"now-button-iconic"`, `"example-checklist-item"`, `"menu-editor"`, `"snc-timer"`. [GH]
The manifest accepts an empty list `[]`. [GH]
The events demo has `[]` although it renders `now-button`. So the build does not enforce the list. [GH]
Test UIBT-155 found where the list goes in CLI 30.2.0. [TEST] It becomes `sys_ux_lib_component.inner_components`, a comma list of sys_ids, one md5 for each tag. The tool also writes ids for tags that the code does not import and that do not exist. It checks nothing. A list with a missing package did not stop the render. What the list does at run time beyond that is not sure. [UNSURE]

**Never use the component key `id`.** [TEST] Test UIBT-155 set `"id": "uibm-t155-ka-id"`. The deploy made a `sys_ux_lib_component` row whose `sys_id` is that text, not 32 hex characters. The attribute rows, `sys_ux_macroponent.root_component` and the asset link row all used the text. Without the key, the sys_id is the md5 of the tag (section 12.8.13). Section 12.5.8 lists every key.

The recipe to use a shipped component has three steps. [VID hQB6HalLx0M 13:47]

1. Run `npm install @servicenow/now-button`.
2. Add `"now-button"` to `innerComponents`.
3. Add `import '@servicenow/now-button';` to the component file.

One speaker copies the markup of a shipped component from the component playground on the developer site. [VID fyBVjuAY1wo 0:03]
Another speaker says the playground code is mostly for people who build custom components. [VID gm77cGN2qHQ 37:35]
The documents can be wrong. One sample used the attribute `has-icon`, but the real attribute was `show-icon`. [VID kr-9imEmOpo 45:45]

### 12.5.3 The uiBuilder block

A component shows in UI Builder only when its entry has a `uiBuilder` block. [VID YO-mKqtfmQA 7:24]
In the samples, `example-agent-assist` and `example-customer-360` have no `uiBuilder` block. [GH]
The Orlando CLI needed the block added by hand. The Paris CLI added it with the label "My Component". [VID 4DcI7rAA3ls 5:25]
The CLI still deploys a component that has no `uiBuilder` block. [NPM]
It then prints: "The component is available in the instance but cannot be accessed in UI Builder because the configuration in now-ui.json is not defined." [NPM]

The templates in the CLI package give the default block. [NPM]

```json
"uiBuilder": {
	"associatedTypes": ["global.core", "global.landing-page"],
	"label": "My Component",
	"icon": "document-outline",
	"description": "A description of my component",
	"category": "primitives"
}
```

This block is from the classic template (24.0.1). [NPM]
The current template (30.2.0) has `"tileIcon": "./tile-icon/generic-tile-icon.svg"` in place of the `icon` line. [NPM]

| Key | Type | What it holds | Real values | Evidence |
|---|---|---|---|---|
| `label` | string | Name in the UI Builder component picker | `"Checklist"`, `"Events Demo"`, `"Menu Builder"`, `"QuizNow Component"` | [GH] |
| `icon` | string | Name of a Now icon | `"list-fill"`, `"document-outline"`, `"add-item-below-fill"`, `"camera-outline"` | [GH] |
| `tileIcon` | string | Path of an SVG file in the project. Seen in a manifest that has no `icon` key. | `"./tile-icon/generic-tile-icon.svg"` | [GH] |
| `description` | string | Description in the picker | `"Photobooth component to take snapshots from a connected camera"` | [GH] |
| `category` | string | Category of the component | `"primitives"` in every file | [GH] |
| `associatedTypes` | string[] | The kinds of page that may use the component | `["global.core"]`, `["global.core", "global.landing-page"]` | [GH] |

`label` becomes `sys_ux_macroponent.name` and `sys_uib_toolbox_component.label`. [GH]
The default label is "My Component". Speakers tell developers to change it. [VID qVzkxmm22x0 24:50]
`icon` becomes `sys_uib_toolbox_component.icon`. [GH]
`category` becomes `sys_ux_macroponent.category`. [GH]

The sources show no `category` value other than `"primitives"` in a manifest. [GH]
One Share component has `sys_ux_macroponent.category = component`. Its manifest is not in the sources. [SHARE]

`associatedTypes` becomes `sys_ux_macroponent.associated_types`. [GH] [PDI]
The value `global.landing-page` "is what allows it to be added to a landing page". [VID qVzkxmm22x0 24:50]
The QuizNow project proves the mapping. Its manifest has both values, and its record has both `sys_id` values. [GH]

| `associatedTypes` value | `sys_ux_macroponent_type.sys_id` | `name` | `label` | Evidence |
|---|---|---|---|---|
| `global.core` | `d8899a0473000010f7353c78caf6a750` | `core` | Core | [GH] [PDI] |
| `global.landing-page` | `c1251a89db4c1010793ddf6b5e96199c` | `landing-page` | Landing Page | [GH] [PDI] |

Both rows are in the Global scope on the instance dev435256. [PDI]
The manifest value equals the field `sys_ux_macroponent_type.api_name` of the row. [PDI]
So `global.core` is the scope `global` plus the name `core`.

The table `sys_ux_macroponent_type` has 23 rows on that instance. [PDI]
Their `api_name` values are these. [PDI]

| Scope part | `api_name` values |
|---|---|
| `global` | `global.core`, `global.landing-page`, `global.layout`, `global.record-aware`, `global.root`, `global.shared-page`, `global.visualization` |
| `sn_ui_builder` | `sn_ui_builder.containers`, `sn_ui_builder.content`, `sn_ui_builder.controls`, `sn_ui_builder.data-visualization`, `sn_ui_builder.inputs`, `sn_ui_builder.messaging`, `sn_ui_builder.navigation`, `sn_ui_builder.utilities` |
| `sn_cmpnt_builder` | `sn_cmpnt_builder.embeddable`, `sn_cmpnt_builder.modal`, `sn_cmpnt_builder.modeless`, `sn_cmpnt_builder.ui_interaction`, `sn_cmpnt_builder.variant` |
| other | `sn_chart_renderer.custom-chart-renderer`, `sn_ne_menu_editor.simpleLayout`, `sn_uxf_dashboard.dashboard` |

The manifests in the sources use only `global.core` and `global.landing-page`. [GH]
One video says there are three type values for a manifest. The sources name only two. [VID YO-mKqtfmQA 7:24] [UNSURE]

The CLI code of version 24.0.1 knows seven names. It maps each name to a fixed `sys_id`. [NPM]
The names are `global.layout`, `global.root`, `global.record-aware`, `global.visualization`, `global.core`, `global.landing-page` and `global.dashboard`. [NPM]
The CLI drops any other name and prints no message. [NPM]
So the `sn_ui_builder.*` and `sn_cmpnt_builder.*` values do not work in a manifest for that version.
The name `global.dashboard` is not among the 23 `api_name` values on dev435256. [PDI]
The name `global.shared-page` is on dev435256 but not in the CLI list. [PDI] [NPM]
Test UIBT-155 checked version 30.2.0. [TEST] It knows the same seven names. It dropped `global.shared-page` and `sn_ui_builder.content` with no message. `global.dashboard` maps to `dc230e47532510102b54ddeeff7b12db`. On dev435256 that is the row `sn_uxf_dashboard.dashboard`. A string in place of a list breaks the build.

The deploy turns `tileIcon` into a `db_image` row. [NPM]
The field `sys_uib_toolbox_component.image_icon` then points at that row (section 12.8.10). [NPM] [SHARE]
A community guide says that every component needs a `tileIcon`. That guide is not from ServiceNow. [GH]
The schema of version 30.2.0 still allows `icon` as a string. [NPM]

Version 24.0.1 has a stricter rule for the toolbox row. [NPM]
It writes the `sys_uib_toolbox_component` row only when `label` is set and `icon` is a string.
So with that version, a manifest with no `icon` gives no toolbox row. [NPM]
Version 30.2.0 does not have this rule. [TEST] In test UIBT-155 a manifest with `tileIcon` and no `icon` got a toolbox row. `sys_uib_toolbox_component.icon` stayed empty. With both keys, both fields are filled.

Test UIBT-155 found three more facts about this block. [TEST]

- `uiBuilder.description` fills `sys_uib_toolbox_component.description` only. `sys_ux_macroponent.description` stays empty.
- The tool sends `uiBuilder.category` as it is. The instance keeps only a known choice value. `uibm_custom_category` was stored as `component`. `primitives` stayed `primitives`. Without the key the value is `component`.
- With no `uiBuilder` block the tool still writes `sys_ux_macroponent`, with `name` = the tag and `category` = `component`. It writes no `sys_uib_toolbox_component` row.

### 12.5.4 The properties list

Each object in `properties` describes one property for the configuration panel. [GH]

| Key | Type | What it holds | Real values | Evidence |
|---|---|---|---|---|
| `name` | string | Property name. Must match the key in `createCustomElement`. | `menuTree`, `importJSON`, `table`, `mode` | [GH] |
| `label` | string | Label in the configuration panel | `"Mode"` | [GH] |
| `description` | string | Help text | `"Your name"` | [GH] |
| `fieldType` | string | Kind of editor in the panel | see the next table | [GH] |
| `defaultValue` | any | Default value in UI Builder | `"incident"`, `false`, `0`, `null`, a JSON string | [GH] |
| `readOnly` | boolean | Read-only flag | `false` | [GH] |
| `required` | boolean | Mandatory flag | `false`, `true` | [GH] |
| `selectable` | boolean | Seen as `false`. Its meaning is not stated. | `false` | [GH] [UNSURE] |
| `typeMetadata` | object | Extra data for the type | `{}`, `{"schema": {...}}`, `{"choices": [...]}` | [GH] |

The smallest valid property has only `name` and `label`. [GH]

`fieldType` values in the sources: [GH] [SHARE]

| `fieldType` | Use | Source |
|---|---|---|
| `string` | Text | [GH] [SHARE] |
| `boolean` | True or false | [GH] [SHARE] |
| `number` | Number | [GH] |
| `integer` | Whole number | [GH] |
| `choice` | One value from a list | [GH] [SHARE] |
| `json` | Object or array | [GH] |
| `table_name` | Name of a table | [GH] |

No source gives a complete list of `fieldType` values. [UNSURE]
The schema in the CLI package accepts any string for `fieldType`. So the CLI does not limit the list. [NPM]
Test UIBT-155 confirmed it on the instance. [TEST] The values `uibm_bogus_type`, `reference`, `condition_string`, `icon` and `array` all passed. The tool copies the text into `sys_ux_macroponent.props`. So a full list cannot come from the CLI. The page still rendered with the odd values.

Test UIBT-155 found two traps in this list. [TEST]

- A `defaultValue` that is an array breaks the build: `ERROR in Invalid character in name: 0`. Write an array default as a JSON string. An object default that holds an array is fine.
- An object `defaultValue` goes into `sys_ux_lib_component_attr.default_value` as Java map text, for example `{width=640, list=[1, 2]}`. `sys_ux_macroponent.props` keeps the JSON type.

Some keys reach `sys_ux_macroponent.props` only: `description`, `selectable`, `typeMetadata`, `interfaceApiName` and `interfacePropName`. The tool drops `disabled` and unknown keys. Section 12.5.8 has the full table.

`typeMetadata` has these keys in the sources. [GH] [SHARE]

| Key | Type | What it holds | Example |
|---|---|---|---|
| `choices` | object[] | The choice list: `label` and `value` for each choice | `[{"label": "Presenter", "value": "presenter"}]` |
| `schema` | object | A JSON schema of the value | `{"type": "string", "enum": ["presenter", "player"]}` |
| `variant` | string | Editor variant. Seen only in a deployed record. | `"dropdown"` |

A choice property from the QuizNow manifest: [GH]

```json
{
  "name": "mode",
  "label": "Mode",
  "fieldType": "choice",
  "typeMetadata": {
    "choices": [
      { "label": "Presenter", "value": "presenter" },
      { "label": "Player", "value": "player" }
    ],
    "schema": { "type": "string", "enum": ["presenter", "player"] }
  }
}
```

A JSON property from the photobooth camera manifest: [GH]

```json
{
  "name": "imageSize",
  "label": "Output image size",
  "defaultValue": "{\"width\":640,\"height\":480}",
  "description": "Width and Height of the result (not the video panel) in pixels",
  "fieldType": "json",
  "readOnly": false,
  "required": true,
  "selectable": false,
  "typeMetadata": {
    "schema": {
      "type": "object",
      "properties": { "width": { "type": "number" }, "height": { "type": "number" } }
    }
  }
}
```

The manifest also declares whether a property is translatable. [VID ak2cGXClaJ0 23:44]
The speaker says to turn that on for every label and help text that users see. [VID ak2cGXClaJ0 23:44]
The sources do not show the key name. [UNSURE]
The property schema of version 24.0.1 has no key for translation (section 12.5.7). [NPM]
The component level has the key `requiredTranslationKeys`. Whether the speaker means that key is not sure. [NPM] [UNSURE]

### 12.5.5 The actions list

Each object in `actions` declares one event that leaves the component. [GH]

| Key | Type | What it holds | Real values | Evidence |
|---|---|---|---|---|
| `name` | string | The dispatched action type | `"TREE_UPDATED"`, `"CHOICE_SELECTED"`, `"PHOTOBOOTH_CAMERA#SNAPPED"` | [GH] |
| `action` | string | Older key for the same thing | `"EVENT_FIRED"` | [GH] |
| `label` | string | Event label in UI Builder | `"Button click event"`, `"Choice Selected"` | [GH] |
| `description` | string | Event description | `"Fired from button"` | [GH] |
| `payload` | object[] | List of payload fields | `[]`, `[{"name": "tree"}]` | [GH] |

The events demo (Quebec time) uses the key `action`. Four later projects use `name`. [GH]
The CLI package settles which key to use. [NPM]

- In version 24.0.1, the schema requires `name` and allows no unknown key in an action.
- So the form `"action": "EVENT_FIRED"` fails the strict check of that version.
- The code that builds the records still reads `action || name`. So the old key works when the strict check is off.
- In version 30.2.0, the schema allows an action as a plain string, and it allows unknown keys.

A new manifest uses `name`. [NPM]

Test UIBT-155 ran these forms with CLI 30.2.0. [TEST]

- **A plain string writes nothing.** `"UIBM_KA#STRING_ACTION"` passed the schema. The tool wrote no `sys_ux_event` row and printed no message. Do not use the form.
- **`action` in place of `name` fails the strict check in 30.2.0 too.** The deploy stopped with `actions[4].name is required`. With `--strict-validate-now-ui-json=false` the same manifest deployed, and the event row was written.
- **One event name in two components of one project gives one row.** The last definition wins. Both macroponents point at that row. The tool prints three [WARNING] lines.
- `label` is optional. Without it `sys_ux_event.sys_name` is empty.
- No variant wrote a `sys_ux_lib_component_action` row.

A payload field has these keys. [GH]

| Key | Type | What it holds | Example |
|---|---|---|---|
| `name` | string | Key of the payload object | `"choiceId"` |
| `label` | string | Label of the field | `"Id"` |
| `description` | string | Help text | `"sys_id of the Quiz Question Choice record"` |
| `fieldType` | string | Type of the field | `"string"`, `"array"`, `"boolean"`, `"json"` |
| `typeMetadata` | object | Schema of the field | `{"schema": {"type": "array", ...}}` |

The payload field names match the keys of the dispatched object. [GH]
For example, `dispatch("TREE_UPDATED", {tree: payload})` goes with `"payload": [{"name": "tree"}]`. [GH]

An action from the QuizNow manifest: [GH]

```json
{
  "name": "CHOICE_SELECTED",
  "description": "Will send the choice the player selected for the question",
  "label": "Choice Selected",
  "payload": [
    {
      "name": "choiceId",
      "label": "Id",
      "description": "sys_id of the Quiz Question Choice record"
    }
  ]
}
```

### 12.5.6 A complete manifest

This is the full manifest of the React wrapper project. This book shortens one description text to `"..."`. [GH]

```json
{
	"components": {
		"x-513106-ui-framework-react-wrapper": {
			"innerComponents": [],
			"uiBuilder": {
				"associatedTypes": ["global.core", "global.landing-page"],
				"label": "UI Framework React Wrapper",
				"tileIcon": "./tile-icon/generic-tile-icon.svg",
				"description": "Example of how to wrap a React component(s) inside UI Framework component.",
				"category": "primitives"
			},
			"actions": [
				{
					"name": "MY_REACT_CLICKED",
					"label": "On React Click",
					"description": "...",
					"payload": [
						{ "name": "message", "label": "Message String" },
						{ "name": "timestamp", "label": "Time of Click" }
					]
				}
			],
			"properties": [
				{
					"name": "name",
					"label": "Name",
					"description": "Your name",
					"readOnly": false,
					"fieldType": "string",
					"required": false
				}
			]
		}
	},
	"scopeName": "x_513106_ufrw"
}
```

### 12.5.7 The manifest schema in the CLI package

The CLI checks `now-ui.json` against a schema before a deploy. [NPM]
A schema is a set of rules for the keys and value types of a file.
In version 24.0.1, the schema is in the npm package `@servicenow/cli-metadata-transform`. [NPM]
Version 30.2.0 has the same shapes with slightly looser rules. [NPM]
A second rule set is in `@servicenow/component-schema-validation`. This project did not read it. [UNSURE]

A failed check stops the deploy. [NPM] [TEST]
The option `--strict-validate-now-ui-json=false` turns the stop off. [NPM] The errors then print as "now-ui schema validation warnings". [TEST]
`generate-update-set` has no strict option. [TEST] In test UIBT-155 it printed the schema errors and still wrote the file. Of 12 manifests with a schema error, 10 gave a file. Two broke the build with a JavaScript error.

**Top level.** [NPM]

| Key | Type | Rule or note |
|---|---|---|
| `components` | object | Required. At least one component. |
| `scopeName` | string | At most 18 characters |
| `scopeSysId` | not noted | In the schema; no sample uses it |
| `pluginRequires` | list | In the schema; no sample uses it |
| `options` | not noted | In the schema; no sample uses it |
| `pluginAttributes` | not noted | In the schema; no sample uses it |
| `sysAppProperties` | not noted | In the schema; no sample uses it |
| `exclude`, `include` | lists | In the schema; no sample uses them |

**One component.** [NPM]

| Key | Type | Seen in a sample manifest |
|---|---|---|
| `uiBuilder` | object | Yes |
| `properties` | object[] | Yes |
| `actions` | object[] | Yes |
| `innerComponents` | string[] | Yes |
| `slots` | string[] | No |
| `attributes` | string[] | No |
| `glideUserPreferences` | list | No |
| `requiredSysProps` | list | No |
| `requiredTranslationKeys` | list | No |
| `description` | string | No |
| `id` | not noted | No |
| `entryPoint` | not noted | No. Added by version 30.2.0. |
| `suspendOnViewChange` | not noted | No. Added by version 30.2.0. |

The current template also has a `shortcuts` part. [NPM]
The generator leaves out `shortcuts` and `suspendOnViewChange` when it runs for the public CLI. [NPM]

Four of these keys match fields of the table `sys_ux_lib_component` (section 12.8.3). Test UIBT-155 proved all four. [TEST]

| Manifest key | Field | Stored form | Evidence |
|---|---|---|---|
| `requiredSysProps` | `sys_ux_lib_component.required_sys_props` | One name on each line. `[]` gives an empty field. | [TEST] UIBT-155 |
| `glideUserPreferences` | `sys_ux_lib_component.required_user_prefs` | One name on each line | [TEST] UIBT-155 |
| `requiredTranslationKeys` | `sys_ux_lib_component.required_translation_keys` | `[{"message":"..."}]`. Strings only; an object is a schema error. | [TEST] UIBT-155 |
| `suspendOnViewChange` | `sys_ux_lib_component.suspend_on_view_change` | `true` stays `true` | [TEST] UIBT-155 |

The component keys `description` and `attributes` write nothing. The component object allows unknown keys, and the tool drops them with no message. An unknown key at the top level is a schema error. [TEST]

**One property.** The schema of version 24.0.1 allows only these keys. [NPM]

| Key | Rule or note |
|---|---|
| `name` | Required |
| `label`, `description` | Strings |
| `fieldType` | Any string |
| `defaultValue` | Any value |
| `readOnly`, `required`, `selectable` | Booleans |
| `typeMetadata` | Object |
| `interfaceApiName` | In the schema; no sample uses it |

**One action.** [NPM]

| Key | Rule or note |
|---|---|
| `name` | Required in 24.0.1 |
| `label`, `description` | Strings |
| `payload` | List of objects |

**The `uiBuilder` block.** The schema allows unknown keys here. [NPM]

| Key | Rule or note |
|---|---|
| `label` | Required |
| `icon` | String |
| `description`, `category` | Strings |
| `associatedTypes` | List of names (section 12.5.3) |
| `internalComponent` | In the schema; no sample uses it |
| `configLayout` | In the schema; no sample uses it |
| `externalConfigSources` | In the schema; no sample uses it |
| `scriptedConfigPolicy` | In the schema; no sample uses it |

The last four keys have the same names as fields of `sys_uib_toolbox_component` (section 12.8.10). [NPM] [PDI]
The fields are `internal_component`, `config_layout`, `external_configuration_sources` and `scripted_config_policy`.
Test UIBT-155 proved three of the four. [TEST] **`externalConfigSources` does nothing.** The schema has that name, but the record code reads `externalConfigurationSources`. Write `externalConfigurationSources`. Section 12.8.10 gives the detail.

The reference on the developer site lists the same block for the release Brazil. [DOC] ([Configuring your component for UI Builder](https://developer.servicenow.com/dev.do#!/reference/next-experience/brazil/cli/ui-builder), read on 2026-11-28)

- It names eight fields: `associatedTypes`, `label`, `icon`, `description`, `internalComponent`, `category`, `searchFacets` and `externalConfigSources`. [DOC]
- `internalComponent` = `true` means that only maint users use the component. [DOC]
- The page lists these `category` values: Component, Page, Data Broker Proxy, App Shell UI, Controller, Modal, Viewport, UI Controller, Primitive and Sub Page. We saw four of them on the page again; the full list is reported by a search summary. [DOC] [UNSURE] Its own sample uses a free value, "Stocks".
- The page lists these `associatedTypes` values: `global.core`, `global.layout`, `global.visualization` and `global.landing-page`. We saw the last one on the page again. [DOC]
- The page still tells the reader to click "Add Component" on a workspace landing page. That is text from the Quebec time. Do not read it as a description of UI Builder 30. [DOC]
- The reference has no page on UI Builder pages, variants, upgrades or Store updates. This one page is its UI Builder content. This is reported by a search summary. [UNSURE]

### 12.5.8 Every manifest key and the field it becomes (test UIBT-155)

Test UIBT-155 ran on 2026-11-28 on dev435256 with `snc` and the extension `ui-component` 30.2.0. [TEST] It ran 11 deploy variants and 20 bad manifests. It read the rows after each deploy. The project is `tests/custom-component/uibm-ka`. The manifests, logs and rows are in `tests/uibt/UIBT-155/variants/`. Every row of these tables is [TEST], unless it says [NPM].

**Top level.**

| Key | Becomes | Notes |
|---|---|---|
| `scopeName` | `sys_app.scope`; `sys_scope` and `sys_package` of every row | More than 18 characters is a schema error. `generate-update-set` then cuts the name to 18 characters, with a warning. With no key, the update set file uses `sn_<package name with underscores>`. |
| `components.<tag>` (the key) | `sys_ux_lib_component.tag` and `.sys_name`; the hash input of most sys_ids | A tag that does not start with the vendor prefix stops the deploy. `generate-update-set` writes the file with no message. A key with no code behind it still gets all its rows. |
| an unknown key | nothing | Schema error, for example `"uibmTop" is not allowed`. |
| `name` in `package.json` | `sys_app.name`, `sys_ux_lib_component.source_script_name`; `sys_ux_lib_asset.name` = `<package>/index` and `<package>/index.min.js.map` | |

**`components.<tag>`.**

| Key | Becomes | Notes |
|---|---|---|
| `id` | `sys_ux_lib_component.sys_id`, as written | Danger. A text such as `uibm-t155-ka-id` becomes the sys_id, and every link row uses it. Never use the key. |
| `description` | nothing | Not in the update set file and not in any row. |
| `attributes` | nothing | Not in the file and not in any row. |
| `innerComponents` | `sys_ux_lib_component.inner_components`: a comma list of sys_ids, one md5 for each tag | Written also for tags that the code does not import and that do not exist. Nothing is checked. |
| `slots` (list of strings) | `sys_ux_macroponent.root_component_definition` = `{"availableSlots":["header","footer"]}` | The deploy writes no `sys_ux_lib_component_slot` row. `generate-update-set` puts the slot rows in the file. Objects in the list are a schema error. |
| `requiredSysProps` | `sys_ux_lib_component.required_sys_props`, one name on each line | `[]` gives an empty field. |
| `glideUserPreferences` | `sys_ux_lib_component.required_user_prefs`, one name on each line | |
| `requiredTranslationKeys` | `sys_ux_lib_component.required_translation_keys` = `[{"message":"..."}]` | Strings only. |
| `suspendOnViewChange` | `sys_ux_lib_component.suspend_on_view_change` | |
| an unknown key | nothing, with no message | |
| (no `uiBuilder` block) | `sys_ux_macroponent` with `name` = the tag and `category` = `component`; no `sys_uib_toolbox_component` row | The tool prints that UI Builder cannot use the component. |

**`uiBuilder`.**

| Key | Becomes | Notes |
|---|---|---|
| `label` | `sys_ux_macroponent.name` and `.sys_name`; `sys_uib_toolbox_component.label` and `.sys_name` | Required. A new label updates the same rows. |
| `icon` | `sys_uib_toolbox_component.icon` | Must be a string. |
| `tileIcon` | one `db_image` row (`name` = `sn_tile_icon/<tag>.svg`) with one `sys_attachment` (`table_name` = `ZZ_YYdb_image`); `sys_uib_toolbox_component.image_icon` = the `db_image` sys_id | A missing file stops the build: "Tile Icon Validation Error". |
| `description` | `sys_uib_toolbox_component.description` only | |
| `category` | `sys_ux_macroponent.category` | The instance keeps only a known choice value. Default: `component`. |
| `associatedTypes` | `sys_ux_macroponent.associated_types` (a sys_id list) | Seven known names (section 12.5.3). Other names are dropped with no message. |
| `internalComponent` | `sys_uib_toolbox_component.internal_component` | |
| `searchFacets` (list of strings) | one `sys_uib_search_facet_item_m2m_element` row for each name | The computed `search_facet_item` ids match no row of `sys_uib_search_facet_item` on dev435256. `--force` does not delete a removed facet row. |
| `externalConfigSources` | nothing | The name in the schema. The record code does not read it. |
| `externalConfigurationSources` | `sys_uib_toolbox_component.external_configuration_sources` (JSON text) | UI Builder shows each entry as a link under the Configure tab. |
| `configLayout.layout` | `sys_uib_toolbox_component.config_layout` (JSON text of the list) | UI Builder then shows ONLY the listed properties. A section `title` needs 3 to 18 characters. |
| `scriptedConfigPolicy` (path of a `.js` file) | `sys_uib_toolbox_component.scripted_config_policy` = the file text | Another file ending stops the build. |
| `component_config` | `sys_uib_toolbox_component.component_config` (JSON text) | Default `{}`. |

**`properties[]`.** Each property becomes one object in `sys_ux_macroponent.props`, one entry `"<name>":"@context/<name>"` in `sys_ux_macroponent.root_component_config`, and one `sys_ux_lib_component_attr` row.

| Key | In `sys_ux_macroponent.props` | In `sys_ux_lib_component_attr` |
|---|---|---|
| `name` | `name` | `element`. Required. A name with hyphens is accepted. The same name twice gives no message. |
| `label` | `label` | `label` and `column_label` |
| `description` | `description` | not stored |
| `fieldType` | `fieldType`, any string | `internal_type` = `boolean` for `boolean`, else `string` |
| `defaultValue` | `defaultValue`, with its JSON type | `default_value` as text. An array breaks the build. |
| `required` | `mandatory` | `mandatory` |
| `readOnly` | `readOnly` | `read_only` |
| `selectable` | `selectable` | not stored |
| `typeMetadata` | `typeMetadata`, copied whole | not stored |
| `interfaceApiName`, `interfacePropName` | copied | not stored |
| `disabled`, unknown keys | dropped | not stored |
| (always) | `valueType: "string"` | `max_length` 255, `order` 100, `active` true |

**`actions[]`.**

| Form | Becomes |
|---|---|
| an object with `name` | one `sys_ux_event` row: `event_name`, `label`, `description`, `props` (the payload fields), `schema_version` 1.0.0. Its sys_id goes into `sys_ux_macroponent.dispatched_events`. |
| a `payload[]` field | `name`, `label`, `description`, `fieldType`, `typeMetadata`, `disabled`, plus `valueType: "string"` |
| a plain string | no row and no message |
| an object with `action` in place of `name` | schema error; the deploy stops |
| one event name in two components | one row; the last definition wins |

**Tables that the 30.2.0 deploy never wrote in this test:** `sys_ux_lib_component_slot`, `sys_ux_lib_component_action`, `sys_ux_lib_component_prop`, `sys_ux_lib_component_endpoint`, `sys_ux_lib_source_script`, `sys_ux_component_preset`, `sys_ux_client_script` and `sys_ux_atf_action`. The table `sys_ux_lib_component_slot` is in the `FILTER_RECORDS` list of the bundle. [NPM] The name `sys_ux_lib_component_prop` is not in the bundle at all (test UIBW-12). [TEST]

**Deploy cases of test UIBT-155.** [TEST]

- A redeploy without `--force`, after a property, an action, a slot and a facet were removed or renamed: `sys_ux_macroponent.props`, `root_component_config`, `dispatched_events` and `availableSlots` are clean. The old `sys_ux_lib_component_attr` rows, the old `sys_ux_event` rows and the old facet row stay as orphans. A renamed property gives a new attribute row next to the old one.
- The same redeploy with `--force` deletes and makes again all attribute, event, macroponent, toolbox and link rows, with the same sys_ids. The orphans are gone. The orphan facet row stays.
- Two components in one project work: two `sys_ux_lib_component` rows, two macroponents, two toolbox rows and two link rows that share one bundle asset.
- The same tag from a second scope takes over the code of the first component (section 12.7.19).
- Both components rendered on the page `/now/uibm-t155/home`, with no console error. UI Builder opened the page with no repair prompt.
- The update set rows are in the `Default` set of each application. The DELETE rows of a forced deploy are in the Global `Default` set.

**Not run:** `develop`, `now-cli` without `snc`, a move with the `Default` update set, the `shortcuts` key, lifecycle actions and slot children on a page. [UNSURE]

## 12.6 now-cli.json

`now-cli.json` holds settings for the local development server. [GH]
A developer changes it only to point the proxy at another instance. [VID CdFnaYehZPQ 14:40]
That advice fits the oldest CLI only. Later versions take the instance from the login. [NPM]

The file changed over time. This book has three forms.

| Form | Where | `proxy.origin` | `styles.themes` | Evidence |
|---|---|---|---|---|
| Oldest | Sample projects | Present | Present in two of three | [GH] |
| Classic template (24.0.1) | `@servicenow/generator-ui` | Absent | Present | [NPM] |
| Current template (30.2.0) | `@servicenow/cli` | Absent | Absent | [NPM] |

The first block below is the oldest form.

```json
{
  "development": {
    "proxy": { "origin": "https://<your-instance>.com", "port": 3000, "proxies": ["/api"] }
  },
  "styles": {
    "themes": [{ "module": "@servicenow/sass-theme", "main": ["theme.scss"], "copyFiles": ["type/*", "*.scss"] }]
  }
}
```

| Key | Type | What it holds | Evidence |
|---|---|---|---|
| `development.proxy.origin` | string | The instance that the local server forwards requests to | [GH] |
| `development.proxy.port` | number | Local port, `3000` in the samples | [GH] |
| `development.proxy.proxies` | string[] | Path prefixes that go to the instance, such as `/api` | [GH] |
| `development.proxy.timeout` | number | `5000` in one newer project | [GH] |
| `development.devServer.client.overlay` | boolean | `false` in one newer project | [GH] |
| `styles.themes[].module` | string | Theme package for local runs | [GH] |
| `styles.themes[].main` | string[] | Main SCSS files of the theme | [GH] |
| `styles.themes[].copyFiles` | string[] | Files to copy from the theme package | [GH] |
| `version` | string | `"2"` in one newer project | [GH] |

The `/api` proxy is why `createHttpEffect('/api/now/table/...')` works on the local server. [GH]
The older projects keep `origin` in this file. The instance login is no longer in this file. [VID qVzkxmm22x0 24:16]
The README of CLI version 17.0.3 says the same. [NPM]
It says that the proxy uses the login from `now-cli login`, and that `now-cli.json` no longer holds the login. [NPM]
One newer project has no `origin` key. [GH]
Extension 26.4.0 uses `snc` profiles for the connection. [VID m0IgJA-F8ew 5:18]
The `styles.themes` block is in two sample projects and absent in the oldest one. [GH]

The current template (30.2.0) is this complete file. [NPM]

```json
{
  "development": {
    "proxy": { "proxies": ["/api"], "timeout": 5000 },
    "devServer": { "client": { "overlay": false } }
  },
  "version": "2"
}
```

The current CLI rejects an old `now-cli.json`. The package holds three error texts for it. [NPM]

| Old content | Error text in version 30.2.0 |
|---|---|
| `development.proxy.origin` or `development.proxy.port` | `"development.proxy.origin" and "development.proxy.port" configurations are no longer supported, please remove them from the now-cli.json config file and try again.` |
| `copyFiles` in a theme | `'copyFiles' is not a supported configuration, remove it from now-cli.json` |
| A user name or password | `Authorization credentials found in now-cli config! Remove any credentials from config files!` |

So a project from a sample repository needs a new `now-cli.json` before it runs with the current CLI. [NPM]

## 12.7 The CLI

This section rests mostly on the npm packages themselves. [NPM]
A researcher of this project downloaded the packages, unpacked them and read the files.
For that reading, nobody ran the code and nobody touched an instance.
A later test ran version 30.2.0 against the instance dev435256. [TEST]
Section 12.7.14 gives the results of that test.
The versions read are `@servicenow/cli` 23.0.0, 24.0.1 and 30.2.0, plus the helper packages of 24.0.1. [NPM]

### 12.7.1 One tool with two ways to start it

A developer meets two commands. [GH] [NPM]

| Command | Install | Evidence |
|---|---|---|
| `now-cli` | `npm install --global @servicenow/cli` | [NPM] [VID Kc225pt1eD4 11:50] |
| `snc ui-component` | Install `snc`, then run `snc extension add --name ui-component` | [DOC] [VID 4DcI7rAA3ls 0:58] |

The two commands are not two tools. [NPM]
`snc ui-component` is the npm package `@servicenow/cli`. The program `snc` installs it and starts it as an extension. [NPM]
`snc` is the ServiceNow CLI, a separate program. An extension is an add-on that gives `snc` more commands.
`snc` adds connection profiles. A profile is a saved connection to one instance.
`snc` passes the host and the login of the profile to the npm package. [NPM]
The build, the local server, the scaffold and the deploy are all inside `@servicenow/cli`. [NPM]

![The two programs and the calls of a deploy.](../diagrams/ch12-cli-deploy.svg)

The evidence has six parts.

1. The README of `@servicenow/cli` 24.0.1 calls the package the "UI-component CLI extension". [NPM]
2. Version 30.2.0 holds the message "SNC is not found, please install SNC from store." [NPM]
3. Version 30.2.0 runs `snc version --output json` and reads the answer. [NPM]
4. Version 30.2.0 builds the text `"snc ui-component"` as its own command name for usage metrics. [NPM]
5. A ServiceNow Community thread reports "ui-component v27.4.1" and "ui-component v26.5.0". Both are published versions of `@servicenow/cli`. [NPM]
6. A user on a company network saw `snc extension add --name ui-component` fail with "request to https://registry.npmjs.org/@servicenow%2fcli failed." So the command downloads `@servicenow/cli` from npm.

Points 5 and 6 come from ServiceNow Community pages. Those pages are not official documents.
So the version number of the extension is the version number of the npm package. [NPM]

The direction of the link changed over time. [NPM]
First, `snc` wrapped a package that also worked alone as `now-cli`.
From about version 26 or 27, the npm package expects `snc`. [NPM]
In version 30.2.0, the commands `login` and `logout` only print a deprecation message (section 12.7.4). [NPM]

Two points stay open. [UNSURE]

- This project did not open the `snc` program. So the exact hand-off of the login is not proven.
- A search result shows the install path `~/.snc/.extensions/ui-component/`. This project did not open that page.

The test closed two other points. [TEST]

- The folder `~/.snc/.extensions/` holds the extension packages. [TEST]
- On 2026-11-27, `snc extension add --name ui-component` installed version 30.2.0. [TEST]

**Internal names.** The internal name of the tool is Tectonic. [NPM]
The internal name of the framework is Seismic. [NPM]
The names show in several places.

| Place | Name seen | Evidence |
|---|---|---|
| `package.json` of `@servicenow/cli` 30.2.0 | Author "Tectonic Team" | [NPM] |
| Command names of versions 23.0.0 and 24.0.1 | `t`, `tectonic`, `now-cli` | [NPM] |
| Environment variables of the CLI | `TECTONIC_*` | [NPM] |
| Record ids | The text `tectonic-mvp:` in the md5 rule (section 12.8.13) | [NPM] |
| Deploy payload | `sys_created_by` and `sys_updated_by` = `tectonic` | [NPM] |
| Stock component rows on dev435256 | `sys_ux_lib_component.sys_created_by` = `tectonic` on the `now-button` row | [PDI] |
| Compiled code | The global `__TECTONIC__<name>` and the key `tectonicVersion` (sections 12.8.4, 12.8.5) | [SHARE] |
| Toolbox icon image | `db_image.category` = `tectonic` (section 12.8.10) | [SHARE] |
| Generator folder in version 30.2.0 | `dist/generator-seismic-component/` | [NPM] |
| Keyword in the internal package template | "Seismic Component". The public CLI renames it to "Next Experience UI Component". | [NPM] |

Chapter 1 covers the name Seismic.

### 12.7.2 Versions and release tags

The package `@servicenow/cli` has one version line for each release family. [NPM]
npm has a dist-tag for each family up to Vancouver. [NPM]

| Version | Published | Dist-tag | Evidence |
|---|---|---|---|
| 17.0.3 | 2020 | `orlando` | [NPM] |
| 18.0.0 | not noted | `paris` | [NPM] |
| 19.0.0 | 2021-01 | `quebec` | [NPM] |
| 20.0.0 | not noted | `rome` | [NPM] |
| 21.0.7 | not noted | `sandiego` | [NPM] |
| 22.0.0 | 2022-09 | `tokyo` | [NPM] |
| 23.0.0 | 2023-05-04 | `utah` | [NPM] |
| 24.0.0, 24.0.1 | 2023-08, 2023-11-22 | `vancouver` (24.0.1) | [NPM] |
| 26.4.0 | 2024-05 | none | [NPM] |
| 26.5.0 | 2024-06-06 | none | [NPM] |
| 27.4.1 | 2024-11-07 | none | [NPM] |
| 27.4.5 | 2025-03 | none | [NPM] |
| 29.0.2 | 2025-09 | none | [NPM] |
| 30.2.0 | 2026-10-07 | `latest` | [NPM] |

The family tags stop at `vancouver`. From version 26, the only tag is `latest`. [NPM]
A developer installs a tagged version with `npm install -g @servicenow/cli@<tag>`. [NPM]
The package still gets updates. npm changed version 30.2.0 last on 2026-10-08. [NPM]

The shape of the package also changed. [NPM]

| Point | Up to 24.0.1 | 30.2.0 |
|---|---|---|
| Files | Many source files under `src/` | One bundle, `dist/servicenow-cli.min.js` (6.5 MB) |
| Command names | `t`, `tectonic`, `now-cli` | `now-cli` |
| Helper packages | `@servicenow/cli-glide`, `@servicenow/generator-ui`, `@servicenow/generator-ui-component`, `builder`, `yo` | Inside the bundle |
| Archetype packages in a project | Needed | Not used |

The archetype packages stay at version 24.0.1 from 2023-11-22. [NPM]
They hold only build script tables and no templates. [NPM]
Which version made the change to one bundle is not known. [UNSURE]

The helper packages of version 24.0.1 have these jobs. [NPM]

| Package | Job |
|---|---|
| `@servicenow/cli-glide` | REST client: Table API, attachment API, app creator, basic login, credential store |
| `@servicenow/generator-ui`, `@servicenow/generator-ui-component` | Project templates (Yeoman generators) |
| `@servicenow/cli-component-archetype-dev` | webpack settings; adds the deploy step |
| `@servicenow/webpack-glide-deploy-plugin` | The deploy step |
| `@servicenow/cli-metadata-transform` | Turns `now-ui.json` and the build output into records; holds the manifest schema |

`@servicenow/sdk` is a different tool. It is the Fluent SDK with the command `now-sdk`. [NPM] [SDK]
Chapter 13 covers it. It does not build custom components of this kind.

The Now CLI came out in the Orlando release. It changed little until the Vancouver time. [VID PdfKkQXckoU 22:30]

### 12.7.3 Installing snc and the extension

`snc` comes from two places. [GH]

- The ServiceNow Store application "ServiceNow CLI".
- The GitHub repository `ServiceNow/servicenow-cli`, under Releases.

The repository holds only a README. It has no source code. [GH]
Its description is "Alternative download for ServiceNow CLI clients." [GH]
The README says why: the Store needs credentials that mostly only administrators have. [GH]
The README also links a second Store application, "CLI Metadata app". [GH]
Whether the `ui-component` extension needs that application on the instance is not sure. [UNSURE]

| Release | Date | File | Release note | Evidence |
|---|---|---|---|---|
| v1.1.0 | 2022-01-19 | `ServiceNow.CLI.zip` (33.5 MB) | Aliases and global arguments | [GH] |
| v1.1.2 | 2024-02-06 | `ServiceNow.CLI.zip` (34.6 MB) | "Bug fixes for Profile functionality" | [GH] |
| v1.1.3 | 2025-11-20 | `snc-1.1.3.zip` (34.4 MB) | "Critical Bug Fixes" | [GH] |

The test installed `snc` 1.1.3 with the macOS installer from the official GitHub release. [TEST]
This project did not list what the download holds. [UNSURE]
The UI Component extension needs Windows 10, or macOS Yosemite or later. [DOC]

The extension commands are these. [DOC]

```
snc extension list-available -o table
snc extension add --name ui-component
snc extension update --name ui-component
snc extension remove --name ui-component
```

The sample output in the official page shows version `19.0.0-alpha.15`. That sample is old. [DOC]

### 12.7.4 Login and where the password goes

The login changed more than any other part. [NPM]

| Tool | Login methods | Where the login is kept | Evidence |
|---|---|---|---|
| `now-cli` up to 24.0.1 | Basic only | The keychain of the operating system | [NPM] |
| `snc` profiles | Basic, OAuth, OAuth + MFA | The file `~/.snc/config.json` holds the profile, with no password. The operating system keychain holds the password, under the service name `snc`. | [DOC] [TEST] |
| `@servicenow/cli` 30.2.0 | Basic, or a bearer token | Not kept. Each command gets the login as options. | [NPM] |

MFA means multi-factor authentication. Basic means a user name and a password in each request.

**Classic login (up to 24.0.1).** The command is `now-cli login`. Its other names are `connect` and `conn`. [NPM]

| Option | Default | Note |
|---|---|---|
| `--host` | `https://localhost:8443` | Instance URL |
| `--method` | `basic` | The only allowed value is `basic` |
| `--username` | `admin` | |
| `--password` | `admin` | |

The command tests the login with `GET api/now/table/sys_ux_lib_component?sysparm_limit=1`. [NPM]
It then saves the login through the library `keytar`. [NPM]
`keytar` writes to the keychain of the operating system. The service name is "Now CLI". [NPM]
The keychain holds one entry for each instance URL. [NPM]
`now-cli logout` deletes the entry. It has the options `--host` and `--all`. [NPM]

**Profiles.** `snc configure profile set` asks for these values. [DOC]

1. Host.
2. Login method: Basic, OAuth, or OAuth + MFA.
3. Username.
4. Password.
5. Client ID and Client secret, for OAuth.
6. Authentication code, for OAuth + MFA.
7. Default output format.

The other profile commands are `list`, `remove` and `refresh`. Each takes `--profile <name>`. [DOC]
The global options of `snc` are `--help`, `--debug`, `--profile`, `--output json|yaml|text|table|none`, `--no-interactive` and `--no-verbose`. [DOC]

**Version 30.2.0.** `now-cli login` and `now-cli logout` have no options. They only print a message. [NPM]
`now-cli login` is deprecated from this version, as read in the package. The exact first version is not known. [NPM] [UNSURE]
The message is: 'The login command is deprecated. Use profiles (recommended) or alternatively, provide "--loginHost", "--username", and "--password" options with each command.' [NPM]
The handler first asks `snc` for its version. [NPM]

| `snc` state | What `login` prints |
|---|---|
| `snc` does not start | "SNC is not found, please install SNC from store." |
| `snc` version 1.1.0 or lower | A text that this `snc` does not support profiles with the extension |
| `snc` version above 1.1.0 | The deprecation message |

Every command of version 30.2.0 has seven hidden options. [NPM]
They are `--loginHost`, `--username`, `--password`, `--oAuthToken`, `--http-proxy`, `--https-proxy` and `--no-proxy`.
The help output does not show them. [NPM]
The `develop` command builds its request header from them: `Bearer <oAuthToken>` or `Basic` with the user and password. [NPM]
Whether `now-cli` 30.2.0 works with these options and without `snc` is not tested. [UNSURE]

**Where `snc` keeps a profile.** The test made the profile `uibm` with the login method Basic. [TEST]
The file `~/.snc/config.json` holds each profile under `profiles.<name>`. [TEST]
The keys are `host`, `loginmethod`, `username`, `output`, `hostversion` and `appversion`. [TEST]
The file has no password key. [TEST]
The macOS keychain has one item with the service name `snc`. [TEST]
So `snc` keeps the password in the operating system keychain. The test did not read the values. [TEST]
The test covered the Basic method only. It did not cover OAuth.

**The role for a deploy.** No source states the role that a deploy needs.
The calls write to `sys_ux_*` tables and use the app creator.
The test deploy worked with the user `admin`. [TEST]
Two more tests looked for the smallest role (sections 12.7.15 and 12.7.16). [TEST]
The role `ui_builder_admin` is enough for the record writes only. [TEST]
It is not enough for a full deploy. [TEST]
A user with only this role cannot make a scope through `/api/now/appcreator`. The call returns 403. [TEST]
That user cannot filter `sys_app` by `sys_app.scope`. The Table API returns 403 for that query. [TEST]
The cause is a query Access Control List (ACL) rule, not a plain read failure (section 12.7.16). [PDI] [DOC]
That user also cannot read the company code property. [TEST]
The CLI does all three before it writes. [NPM]
A real deploy as that user fails, also into a scope that exists (section 12.7.18). [TEST]
These tests used impersonation and Table API calls. They did not use a real `snc` login. [TEST]
The role `admin` works. [TEST]
Round 4 tested the app creator call with one added role at a time (section 12.7.17). [TEST]
The call returned 201 with `sn_g_app_creator.app_creator`, `sn_app_eng_studio.user` or `app_engine_admin`. [TEST]
It returned 403 with `delegated_developer`. [TEST]
The user still got 403 on the `sys_app` query by scope. [TEST]
The user still could not read the company code property. [TEST]
So it is not known if a full deploy works for such a user. [UNSURE] Rounds 6 and 7 answered this in part: with two read rules on `sys_app`, a non-admin user can deploy into an existing scope. The tool cannot create a new scope for that user. The cause is the session type: the app creator refuses a non-admin user in a REST session (section 12.7.19, round 9). [TEST]
Round 4 also used impersonation, not a real `snc` login. [TEST]

An instance can restrict Basic login to REST. Then the login user needs one more role. [TEST]
The role is `snc_basic_auth_api_access`. Section 12.7.14 gives the detail.

### 12.7.5 Classic now-cli commands

These commands are from videos of the time and from the package source up to 24.0.1.

| Command | What it does | Evidence |
|---|---|---|
| `now-cli login --host <url> --method basic --username <u> --password <p>` | Stores the login for the instance | [VID 57kbG-dRxJ4 15:20] |
| `now-cli project --name @<org>/<name> --description "..."` | Makes the project files and reserves a scope on the instance | [VID 57kbG-dRxJ4 15:20] |
| `now-cli develop` | Starts the local server with hot reload | [VID 57kbG-dRxJ4 15:20] |
| `now-cli deploy` | Builds and sends the component to the instance | [VID 6MbgVMrB8vo 21:43] |
| `now-cli --version` | Prints the version | [VID 57kbG-dRxJ4 15:20] |

Flags:

| Flag | Command | What it does | Evidence |
|---|---|---|---|
| `--host`, `--method`, `--username`, `--password` | `login` | Instance URL, login method (`basic`), user, password | [VID 57kbG-dRxJ4 15:20] |
| `--name` | `project` | npm name of the project, such as `@<org>/<name>` | [VID 57kbG-dRxJ4 15:20] |
| `--description` | `project` | Description text | [VID 57kbG-dRxJ4 15:20] |
| `--scope` | `project` | Sets the scope name. Without it, the CLI builds one from the company code and the name. | [VID 57kbG-dRxJ4 10:15] |
| `--offline` | `project` | Makes the project with no call to the instance | [VID 57kbG-dRxJ4 15:20] [NPM] |
| `--open` | `develop`, `deploy` | Opens the browser | [GH] [VID YO-mKqtfmQA 3:30] |
| `--entry=./counter.js` | `develop` | Picks a file from `example/` as the entry | [GH] |
| `--force`, `-f` | `deploy` | Overwrites the component records. It also deletes other rows in the scope (section 12.7.9). | [VID YO-mKqtfmQA 3:30] [NPM] |
| `--strict-validate-now-ui-json`, `-s` | `deploy` | From 24.0.0. Default `true`. Stops the deploy when `now-ui.json` has errors. | [NPM] |

The package source adds these facts. [NPM]

- `project` has the second name `create`. `deploy` has the second name `gd`.
- `--offline` makes the project with no call to the instance. The scope name is then required.
- Version 24.0.0 added the command `generate-update-set` (section 12.7.10).

The sample project wraps the develop command in npm scripts such as `start:counterExample`. [GH]
The script runs `now-cli develop --open --entry=./counter.js`. [GH]
One video says the local server uses port 8081. The sample `now-cli.json` files say 3000. [VID 57kbG-dRxJ4 15:20] [GH]
The code of version 30.2.0 falls back to port 8081 when no port is given. [NPM]

`now-cli project` reserves the scope on the instance at once. [VID 57kbG-dRxJ4 10:15]
One speaker logs out of all instances before a new `now-cli login`. [VID 6MbgVMrB8vo 31:21]

### 12.7.6 snc ui-component commands

The official page gives three `ui-component` commands. [DOC]

```
snc ui-component project [--name name --description description --scope scope --offline]
snc ui-component develop [--entry entry --open --port port --host host]
snc ui-component deploy  [--open --force]
```

The page does not list `generate-update-set`, `login`, `logout` or `capture-metrics`. [DOC]
Those commands are in the package (section 12.7.7). [NPM]
The page has no `snc ui-component login`. A profile makes it needless. [DOC]

The videos show these commands in use.

| Command | What it does | Evidence |
|---|---|---|
| `snc` | Prints the CLI description | [GH] |
| `snc --help` | Prints help; a check that the install works | [VID LJRnEvM7JFM 2:08] |
| `snc extension list-available` | Lists extensions | [VID 4DcI7rAA3ls 0:58] |
| `snc extension add --name ui-component` | Adds the extension | [VID LJRnEvM7JFM 5:56] |
| `snc extension update --name ui-component` | Updates the extension | [GH] |
| `snc configure profile set` | Makes a connection profile | [VID LJRnEvM7JFM 5:56] |
| `snc ui-component project --name @<company-code>/<name> --description '...'` | Makes the project files | [VID 4DcI7rAA3ls 0:58] |
| `snc ui-component develop` | Starts the local server | [VID LJRnEvM7JFM 5:56] |
| `snc ui-component deploy` | Builds and sends the component to the instance | [GH] |
| `snc ui-component --version` | Prints the extension version | [VID m0IgJA-F8ew 5:18] |

In one video, `snc configure profile set` asks for five values. [VID LJRnEvM7JFM 5:56]
Section 12.7.4 gives the full list from the official page.

1. The instance host.
2. The login method: `basic`.
3. The user name.
4. The password.
5. The output format: `JSON`.

A named profile lets one CLI work with several instances. [VID LJRnEvM7JFM 5:56]
One video uses `snc configure profile set --profile <name>` because the default profile failed. [VID QjUk1HnZwp4 0:58] [UNSURE]
The test used the named profile `uibm`. Each `snc ui-component` command then needed `--profile uibm` (section 12.7.14). [TEST]

Flags:

| Flag | Command | What it does | Evidence |
|---|---|---|---|
| `--name`, `--description` | `project` | Name and description | [VID LJRnEvM7JFM 5:56] |
| `--profile <name>` | `project`, `develop`, `deploy` | Picks the profile | [VID m0IgJA-F8ew 5:18] |
| `--open` | `deploy` | Opens the browser. Version 30.2.0 ignores it. | [VID 4DcI7rAA3ls 0:58] [NPM] |
| `--force` | `deploy` | Overwrites the component records. It also deletes other rows in the scope (section 12.7.9). | [VID 4DcI7rAA3ls 0:58] [NPM] |
| `--fa` | `develop`, `deploy`, `generate-update-set` | Short form of `--fetch-assets-from-instance` (section 12.7.10) | [NPM] [TEST] |

One video has a deploy flag heard as "FA". That fits `--fa`. [VID ih39JwwYzdM 2:27]
A community guide writes the flag as `--fa`. The package source reads like `-fa`. [GH] [NPM] Test UIBT-155 settled it: the help of `snc ui-component` shows `--fa`, with two hyphens. [TEST] The same holds for `--tc`, `--cb` and `--cc`.

Test UIBT-155 read `snc ui-component --help`. [TEST] It lists five commands: `deploy` (second name `gd`), `develop` (`dev`), `generate-update-set` (`gus`, `generateUpdateSet`), `project` (`create`) and `capture-metrics` (`metrics`, `captureMetrics`). `login` answers with an empty help. `sync` is not a command here: the tool prints the main help.
The developer stops the local server before a deploy. [VID 4DcI7rAA3ls 0:58]

A full command list from one video description: [VID LJRnEvM7JFM 5:56]

```
snc configure profile set
snc extension add --name ui-component
snc ui-component project --name @myorg/movie-quotes --description 'A web component that prints movie quotes.'
npm install @servicenow/ui-effect-http -E
snc ui-component develop
snc ui-component deploy
```

### 12.7.7 The command set of version 30.2.0

A new install gets this command set today. [NPM]
The commands are the same under `now-cli` and under `snc ui-component`.

| Command (second name) | Options | Evidence |
|---|---|---|
| `project` (`create`) | `--name` (required), `--description`, `--scope`, `--offline` | [NPM] |
| `develop` (`dev`) | `--entry` or `-e`, `--open`, `--port`, `--host` or `-h`, `--fetch-assets-from-instance` or `-fa`, `--cache-build-output` or `-cb`, `--clear-cache` or `-cc`, `--type-check` or `-tc` | [NPM] |
| `deploy` | `--force` or `-f`, `--strict-validate-now-ui-json` or `-s`, `--open`, `--fetch-assets-from-instance` or `-fa`, `--type-check` or `-tc` | [NPM] |
| `generate-update-set` (`generateUpdateSet`) | `--fetch-assets-from-instance` or `-fa`, `--offline`, `--type-check` or `-tc` | [NPM] |
| `login`, `logout` | None. They print the deprecation message. | [NPM] |
| `capture-metrics` | `--enable`, `--disable` | [NPM] |
| `sync` | Internal. It syncs npm dependency versions from the instance. | [NPM] [UNSURE] |

`sync` does not work through `snc ui-component`. Test UIBT-155 called it, and the tool printed the main help. [TEST]
The help of `snc ui-component` writes the short options with two hyphens: `--fa`, `--tc`, `--cb` and `--cc`. The table above follows the package source. [TEST]
`deploy` has the second name `gd`, and `generate-update-set` has the second name `gus`. [TEST]
`--fa` and `--offline` together give "The options --fetch-assets-from-instance and --offline cannot be used together." [TEST]

Defaults and help texts: [NPM]

| Option | Default | Help text or note |
|---|---|---|
| `project --name` | none | "a valid and unique npm package name" |
| `project --scope` | none | "limited to 18 characters. If not set, a unique scope name will be generated. Scope name is required in offline mode." |
| `project --offline` | `false` | |
| `develop --entry` | `example/element.js` | The official page says `example/index.js`. [DOC] |
| `develop --host` | `127.0.0.1` | |
| `develop --port` | none | The code falls back to 8081 |
| `--fetch-assets-from-instance` | `false` | |
| `--type-check` | `true` | |
| `deploy --force` | `false` | "Deploy component changes and overwrite existing component records" |
| `deploy --strict-validate-now-ui-json` | `true` | "Stop deployment when now-ui.json has errors" |
| `deploy --open` | deprecated | '"--open" option is no longer supported and will be ignored' |

The CLI collects usage metrics. [NPM]
`capture-metrics --disable` turns the collection off. [NPM]
Its help text is "Allows users to disable or enable the collection of usage metrics from the CLI." [NPM]

`deploy` needs `package.json` and `now-ui.json` in the current folder. [NPM]
It refuses to run at the root of a repository that holds many packages. [NPM]

### 12.7.8 The local server

`develop` starts a local web server with hot reload. [VID Kc225pt1eD4 11:50]
Hot reload means that the page updates when the developer saves a file.
The server shows the page from `example/element.js`. [GH]

Sources disagree about instance data on the local server.

- One speaker says the server proxies to the instance, so the component can fetch data. [VID LJRnEvM7JFM 10:00]
- Another speaker says the server has no instance theme and no instance data. She deploys every time. [VID kiT_9OGvX5A 26:20]
- A third speaker says UI Builder data resources do not show on the local server. [VID aq5Ww9NPXEc 24:16]
- A fourth speaker says the local server calls the instance through the CLI login. [VID ydtlrsFjwBA 45:27]

The `proxies` key in `now-cli.json` forwards `/api` calls. [GH]
So REST calls can work on the local server. UI Builder data resources are not part of the component and cannot. [VID aq5Ww9NPXEc 24:16]

The package source agrees with the proxy reading. [NPM]
Up to version 24.0.1, the proxy uses the login that `now-cli login` saved. [NPM]
In version 30.2.0, `develop` builds the proxy header from the login options. [NPM]

### 12.7.9 What deploy does

This section follows the readable source of version 24.0.1. [NPM]
This project later ran a deploy with version 30.2.0. Section 12.7.14 gives the results. [TEST]
The 30.2.0 deploy differs from 24.0.1 in one main point. It wrote the code to `sys_ux_lib_asset`. [TEST]

**The steps.** `now-cli deploy` runs the build and then sends records. [NPM]
The chain is: `now-cli deploy`, then `builder run build:deploy`, then webpack with the plugin `GlideDeployPlugin`. [NPM]
The package `@servicenow/cli-metadata-transform` builds the records from `now-ui.json` and the build output. [NPM]
A part with the name `orchestration-layer` sends them. [NPM]

Every call is a plain REST call with basic login. [NPM]
The tool makes no update set call. It imports nothing. It installs no plugin. [NPM]
An update set is a ServiceNow package of record changes that an administrator moves between instances.
The instance still records each write of the deploy in an update set. [TEST]
It uses a `Default` update set of the new application (section 12.7.14). [TEST]

The calls come in this order. [NPM]

| # | Call | Purpose |
|---|---|---|
| 1 | `GET api/now/table/sys_properties?name=glide.appcreator.company.code` | Reads the vendor prefix. The CLI checks every tag against it. |
| 2 | `GET api/now/table/sys_app?scope=<scopeName>` | Looks for the scope. Prints "Found existing scope" on a hit. |
| 2b | `POST /api/now/appcreator` with `{name, short_description, scope}` | Makes the scoped application when step 2 finds none. Prints "Creating scope". In the 30.2.0 bundle the body is `{name, short_description, scope, logo}`. |
| 3 | `GET api/now/table/sys_metadata?sys_scope=<scope sys_id>` | Reads every application file that is already in the scope |
| 3b | `GET api/now/table/sys_attachment?table_sys_id=…&table_name=sys_ux_lib_source_script` | Reads the old attachments of the code row |
| 4 | `POST api/now/table/<table>` or `PUT api/now/table/<table>/<sys_id>` | Writes each record. Each call has `sysparm_transaction_scope=<scope sys_id>`. |
| 4b | `api/now/attachment/file` | Sends large source as an attachment |
| 4c | `DELETE api/now/table/<table>/<sys_id>` | Removes old records (see the rules below) |

The Table API is the standard REST interface for records, under `/api/now/table`.
The attachment API is the standard REST interface for files, under `/api/now/attachment`.
`/api/now/appcreator` is the endpoint that makes a scoped application.
The call in step 2b has the query `sysparm_make_scope`. It is `true` when the manifest gives no scope. [NPM]
The 30.2.0 bundle also puts `sysparm_transaction_scope=<scope sys_id>` on every record write. [NPM]
That fits the Table API scope fact of the test (section 12.7.15). [TEST]

The transform of version 24.0.1 builds records for these tables. [NPM]

| Table | `sys_update_xml.type` label | What the transform sets |
|---|---|---|
| `sys_ux_lib_source_script` | UX Source Code | The bundle |
| `sys_ux_lib_component` | UX Component Definition | `tag`, `source_script_name` |
| `sys_ux_lib_component_attr` | Component Attribute | One row for each property |
| `sys_ux_lib_component_action` | Component Action | One row for each action |
| `sys_ux_lib_component_slot` | Component Slot | One row for each slot |
| `sys_ux_macroponent` | UX Macroponent Definition | `name`, `props`, `root_component`, `associated_types`, `category`, `dispatched_events`, `handled_events` |
| `sys_ux_event` | UX Event | `event_name`, `label`, `description`, `props` |
| `sys_uib_toolbox_component` | Builder Component | `label`, `icon`, `description`, `macroponent` |
| `sys_ux_lib_asset`, `sys_ux_lib_component_m2m_asset` | UX Asset, UX Component Assets | The code as assets |
| `sys_attachment`, `sys_attachment_doc` | | Attached files |

This table is the older behaviour, as read in the source of 24.0.1. [NPM]
The test deploy with version 30.2.0 wrote a different set. [TEST]

- It wrote the bundle and the source map to `sys_ux_lib_asset.content`. [TEST]
- It wrote no `sys_ux_lib_source_script` row. [TEST]
- It wrote no `sys_attachment` row. The bundle was small. [TEST]
- Its console output lists no `sys_ux_lib_component_action` row, although the component has one action. [TEST]

The transform also builds a `sys_app` record and plugin records. The CLI filters them out before it sends. [NPM]
The app creator call makes the `sys_app` row. [NPM]
In the test, `sys_app.name` got the npm package name, `uibm-hello`. [TEST]
The `sys_id` of that row is a normal instance value, not an md5 value. [TEST]

**Record ids.** The CLI computes each `sys_id`. The instance does not assign it. [NPM]
The value is the md5 hash of a fixed text. Section 12.8.13 gives the rule and a check against real files.
So a second deploy addresses the same rows. That makes the deploy an upsert. [NPM]
An upsert updates a record that exists or inserts a new one.
The test proved the upsert for version 30.2.0. [TEST]

**Rules for old and new records.** [NPM]

| Case | Without `--force` | With `--force` |
|---|---|---|
| The record is on the instance and in the new build | The CLI updates it. | The CLI updates `sys_ux_lib_component` and `sys_ux_lib_source_script` rows in place. It deletes the rows of the other component tables and creates them again with the same `sys_id`. |
| The record is in the scope but not in the new build | The CLI deletes it only when it is a `sys_attachment` row. | The CLI deletes it when its table is in the delete list. |
| The record is only in the new build | The CLI creates it. | The CLI creates it. |

The test proved the first cell of this table for version 30.2.0. [TEST]
A second deploy without `--force` updated all nine records in place. [TEST]
Each record kept its `sys_id`. No table got a duplicate row. [TEST]
So a redeploy does not need `--force`. [TEST]
Round 2 of the test ran `--force` with version 30.2.0 (section 12.7.15). [TEST]
The forced deploy updated the `sys_ux_lib_asset` and `sys_ux_lib_component` rows in place. [TEST]
It deleted the attribute, event, macroponent, toolbox and join rows. [TEST]
Then it created them again with the same `sys_id` values. [TEST]
It also deleted two rows of the scope that were not part of the build. [TEST]
So the right column holds for 30.2.0, with `sys_ux_lib_asset` in place of `sys_ux_lib_source_script`. [TEST]

The delete list of version 24.0.1 has nine tables. [NPM]
They are `sys_ux_lib_component_slot`, `sys_ux_lib_component_action`, `sys_ux_lib_component_attr`, `sys_ux_macroponent`, `sys_uib_toolbox_component`, `sys_ux_lib_component`, `sys_ux_lib_source_script`, `sys_attachment` and `sys_ux_event`.

**Warning: `--force` can delete UI Builder pages.** [NPM] [TEST]
With `--force`, the CLI deletes every `sys_ux_macroponent` row in the target scope that is not part of the build.
A UI Builder page is a `sys_ux_macroponent` row (chapter 4).
So a forced deploy into a scope that holds pages deletes those pages.
The same is true for `sys_ux_event` rows of the scope.
Keep each component project in a scope of its own. Never use `--force` in a scope that holds pages.
The test proved this delete on dev435256 with version 30.2.0. [TEST]
A forced deploy deleted one decoy `sys_ux_macroponent` row with the category `page`. [TEST]
It also deleted one decoy `sys_ux_event` row. Neither row came back. [TEST]
Round 3 repeated the test with a real, live page variant in the scope (section 12.7.16). [TEST]
The forced deploy deleted the page with no warning. [TEST]
The `sys_ux_screen` row of the variant stayed, with an empty `macroponent` field. [TEST]

A forced deploy also leaves delete records in an unexpected place. [TEST]
Each delete wrote one `sys_update_xml` row with `action` = `DELETE`. [TEST]
These rows went to the Global `Default` update set, not to the `Default` set of the application. [TEST]
Section 12.7.15 gives the detail.

**Version differences.** [NPM]

| Version | Deploy without `--force` when the scope already has component records |
|---|---|
| 23.0.0 | Stops with "Failed to deploy! Scope, X already contains N component records." |
| 24.0.1 | Prints a warning, goes on and updates the records |
| 30.2.0 | Prints "Found existing scope" and then one "Updating" line for each record [TEST] |

Version 23.0.0 also checks the release family of the instance. [NPM]
The error is `Instance version "…" unsupported!`. The fix at the time was `snc extension update --name ui-component`.
Version 24.0.0 removed the check. Its README says: "Works with current and previous two releases". [NPM]

Version 30.2.0 has the same design. [NPM]
Its bundle names the Table API, the attachment API and `/api/now/appcreator`. [NPM]
It holds two table lists. [NPM]

| Constant | Tables |
|---|---|
| `FORCE_UPDATE_TABLES` | `sys_ux_lib_component`, `sys_ux_lib_asset` |
| `DELETE_TABLES` | The nine tables of 24.0.1, plus `sys_ux_lib_asset`, `sys_ux_lib_component_m2m_asset`, `db_image`, `sys_ux_keyboard_shortcut` and `sys_ux_keyboard_shortcut_definition` |

The bundle also names `sys_ux_component_preset`, `sys_ux_client_script` and `sys_ux_atf_action`. [NPM]
The test deploy of a small component wrote no row in these three tables. [TEST]
Which component features make the CLI write them is not sure. [UNSURE]
This project did not trace the `--force` steps in the bundle of 30.2.0.
Round 2 of the test showed their effect on the instance (section 12.7.15). [TEST]

The bundle holds a second endpoint: `POST <instance>/api/now/v1/ux-auto-deploy`. [NPM]
Its error text names the "Ux Development plugin". It looks like an internal path, not the public deploy. [UNSURE]

**Errors and the end message.** The CLI logs an error for one record as "Table Operation Failure: …". [NPM]
The run then goes on. There is no rollback. [NPM]
The run ends with "Finished deploying!". [NPM]
So the end message does not prove that the CLI wrote every row.
Test UIBT-155 and test UIBT-156 saw this three times. [TEST] Six inserts failed in one run, and empty attribute rows came from two others. All three runs ended with "Finished deploying!" (section 12.7.19).
Version 30.2.0 adds a hint to open the "Node Log File Browser" on the instance. [NPM]

**What the tool does not do.** [NPM]

- The tool does not create an update set and does not pick one.
- The tool does not publish the application to a store or as a plugin.

The official documents say that the tool "deploys into a scoped application on the instance". [DOC]
The package cannot show what the instance does with these writes. The test closed that point. [TEST]
`sys_update_xml` is the table that holds one recorded change of an update set.
The instance recorded every write of the deploy as a customer update. [TEST]
The app creator made a new update set with the name `Default` for the new application. [TEST]
The `sys_update_xml` rows of the deploy are in that set. Section 12.7.14 lists them. [TEST]

### 12.7.10 generate-update-set and the -fa option

Version 24.0.0 added the command `generate-update-set`. [NPM]
It builds the component and writes an update set file. It does not deploy. [NPM]

| Point | Detail | Evidence |
|---|---|---|
| Command | `now-cli generate-update-set` or `snc ui-component generate-update-set` | [NPM] |
| Second name | `generateUpdateSet` | [NPM] |
| Output folder | `.now-cli` in the project | [NPM] |
| Output file | `sys_remote_update_set_<32 hex characters>.xml` | [NPM] |
| File content | One `sys_remote_update_set` element with `sys_update_xml` children; action `INSERT_OR_UPDATE` | [NPM] |
| Use | Import as a retrieved update set on the target instance | [NPM] |

Options in version 30.2.0: [NPM]

| Option | Short form | What it does |
|---|---|---|
| `--fetch-assets-from-instance` | `--fa` | Takes assets from the instance during the build |
| `--offline` | none | "will not connect to the current host during the update set process, skipping validation" |
| `--type-check` | `-tc` | Type check; default `true` |

The first two options cannot go together. [NPM]
The official command page does not list this command. [DOC]

The DRAWER file from ServiceNow Share has this file name pattern. [SHARE]
Its file name is `sys_remote_update_set_e43ea3a086fe4062b3b72101ed6d2589.xml`. [SHARE]
Its description is `Automatically created by the CLI`. Section 12.8.12 describes the file. [SHARE]

**The `--fa` option.** `--fa` is the short form of `--fetch-assets-from-instance`. [NPM] [TEST]
Three commands of version 30.2.0 have it: `develop`, `deploy` and `generate-update-set`. [NPM]
Its default is `false`. [NPM]
The help text says: "Fetch the assets of optional dependency packages from the configured instance." [TEST] What it fetches in detail was not seen. [UNSURE] For a project with no `@servicenow/now-*` dependency, `--fa` gave the same file as the plain run (test UIBT-155). [TEST]

**What test UIBT-155 saw of `generate-update-set`.** [TEST]

- It writes `.now-cli/sys_remote_update_set_<id>.xml` and removes the older file.
- Offline it invents the `sys_app` sys_id. Online it uses the real one.
- It does not stop on a schema error. It prints the errors and still writes the file.
- It puts `sys_ux_lib_component_slot` rows in the file. The deploy does not write them (section 12.5.8).
- `deploy` does not write `.now-cli`.
A community guide uses it so that the build takes `@servicenow/now-*` components from the instance (section 12.11.3). [GH]
One speaker named "Fetch from instance" as a plan at an earlier time (section 12.13). [VID 06CGO3sGKBI 21:54]

### 12.7.11 CLI history

| Change | Evidence |
|---|---|
| The Now CLI came out in Orlando. | [VID PdfKkQXckoU 22:30] |
| A CLI was tied to one release. The Orlando CLI and the Paris CLI were "not cross compatible at this time". | [VID ydtlrsFjwBA 6:06] |
| One speaker names "now-cli 18" for the Paris release. | [VID ydtlrsFjwBA 6:06] [UNSURE] |
| In Quebec, the CLI did not make the event records from `now-ui.json`. | [VID fyBVjuAY1wo 2:28] |
| At the time of the Utah release, speakers wanted a new CLI. ServiceNow had not promised one. | [VID jK1PO0mlar4 39:00] |
| Before the Vancouver CLI, a redeploy needed `--force`. That deleted and recreated the component. | [VID aq5Ww9NPXEc 32:03] |
| The Vancouver CLI deploys as an upsert. An upsert updates a record that exists or inserts a new one. | [VID PdfKkQXckoU 22:30] |
| The Vancouver CLI deploys events correctly. | [VID PdfKkQXckoU 22:30] |
| The Vancouver CLI can make an update set in place of a deploy. | [VID PdfKkQXckoU 22:30] |
| The Vancouver CLI removed the release check. One speaker adds "I believe". | [VID PdfKkQXckoU 22:30] [VID tIzhbxppOFU 49:37] |
| The CLI for the Washington release had an engine update only. | [VID 06CGO3sGKBI 21:54] |
| ServiceNow updated the CLI and the Next Experience Developer Tools for Washington. | [VID A1Cun1VSUAY 8:23] |
| The UI Component extension 26.4.0 (May 2024) merged the internal CLI and the public CLI. | [VID m0IgJA-F8ew 5:18] |
| Extension 26.4.0 uses `snc` profiles in place of its own `login`. It needs `snc` CLI 1.1.2. | [VID m0IgJA-F8ew 5:18] |
| With store versions below v1.1.2 (`@servicenow/cli` below v26), a redeploy removed the event mappings of the component. | [GH] |

The package source confirms or corrects several rows. [NPM]

| Row above | What the package shows |
|---|---|
| "now-cli 18" for Paris | Version 18.0.0 has the dist-tag `paris`. |
| A redeploy needed `--force` before Vancouver | Version 23.0.0 stops without `--force`. Version 24.0.1 warns and updates. |
| `--force` "deleted and recreated the component" | With `--force`, the CLI deletes and recreates the rows of most component tables (section 12.7.9). |
| The Vancouver CLI deploys events correctly | The 24.0.0 README says that the actions of `now-ui.json` "will automatically appear in the component events panel of UI Builder". |
| The Vancouver CLI can make an update set | Version 24.0.0 added `generate-update-set`. |
| The Vancouver CLI removed the release check | The 24.0.0 README says so. The speaker's "I believe" is right. |
| Extension 26.4.0 uses `snc` profiles | `@servicenow/cli` 26.4.0 is on npm from 2024-05. |

The 24.0.0 README lists these changes in full. [NPM]

- The new command `generate-update-set`, with output in the `.now-cli` folder.
- A better `deploy` that "supports updating of existing component entries".
- No release family check.
- Actions from `now-ui.json` show in the events panel after a deploy.
- A schema check of `now-ui.json`.
- Support for Node.js 14.
- Better error messages for failed table operations and for scope name problems.

The release notes for the UI Component extension say "No updates for this release" for Washington DC and for Yokohama. [DOC]

### 12.7.12 Node.js versions

The package and its templates give these facts. [NPM]

| `@servicenow/cli` version | Node.js fact | Evidence |
|---|---|---|
| 23 and lower | The template says `node >=8.6.0`. People used Node 12. | [NPM] |
| 24.0.x | The README says "updated to support Node version 14". The package needs `keytar` and old Sass tooling, which build native code. | [NPM] |
| 27.4.1 | A ServiceNow employee gave a fix in a Community thread in 2025-02: Node 22 and npm 8.5.5. | Community thread |
| 2025 | A Community article says: "as of May 2025 it now supports Node 20." | Community article |
| 30.2.0 | The template says `node >=22`. The `.nvmrc` file says `v22.5.1`. The package itself declares no `engines`. | [NPM] |
| 30.2.0 | The build and the deploy worked with Node v26.10.0 and npm 11.19.1. | [TEST] |

The official documents say only "The most recent version of Node.js installed on your local machine". [DOC]
The test ran version 30.2.0 with Node v26.10.0 and npm 11.19.1. [TEST]
The build and the deploy worked. The run printed only webpack deprecation warnings. [TEST]
So version 30.2.0 does not need Node 22 exactly. It also does not need npm 8.5.5. [TEST]
The lowest Node.js version that works with 30.2.0 is not known. [UNSURE]

Speakers report different Node.js versions over time.

| Version | Context | Evidence |
|---|---|---|
| Node 12.16.1, npm 6.13.4 | A 2022 `snc` setup | [VID 4DcI7rAA3ls 0:58] |
| Node 12 | Before the Vancouver CLI | [VID PdfKkQXckoU 22:30] |
| Node 14 | "The CLI now supports Node v14 as of Vancouver" | [GH] |
| Node 14 required | A 2023 macOS setup | [VID QjUk1HnZwp4 0:58] |
| Up to Node 16 | The Vancouver CLI and extension 26.4.0 | [VID PdfKkQXckoU 22:30] [VID m0IgJA-F8ew 5:18] |
| npm pinned to 8.5.5 | A 2025 setup with installer 1.1.2 | [VID LJRnEvM7JFM 2:08] |

The sources disagree on the highest Node.js version for the Vancouver CLI: 14 or 16.
The README of 24.0.0 names only version 14. [NPM]
One speaker says that most install problems come from the Node.js version. [VID aq5Ww9NPXEc 32:03]

### 12.7.13 Known problems

**Scope and name errors**

| Problem | Cause and fix | Evidence |
|---|---|---|
| `400 Bad Request ... scope name is invalid, please try a different scope name` | The scope does not start with the instance prefix, or it is too long. Change `scopeName`. | [VID 6MbgVMrB8vo 23:28] |
| Scope name too long | The limit is 18 characters with the prefix. The CLI shortens names and adds "1". | [VID aq5Ww9NPXEc 22:11] [NPM] |
| `Component tag name "…" must start with the vendor prefix` | The tag does not start with `<prefix>-` or `x-<prefix>-`. | [NPM] |
| The browser rejects the tag of a new component. The tag starts with a digit, for example `299742-nowjedi-hello`. | The vendor code is a number, and the tag has no `x-` in front. A custom element name cannot start with a digit. Use the form `x-<prefix>-<name>` (section 12.3.3). One report from 2020. | [COMM] ([Stack Overflow question 60667115](https://stackoverflow.com/questions/60667115)) |
| "Cannot scaffold a project in a non-empty folder!" | `project` ran in a folder that has files. | [NPM] |
| `Instance version "…" unsupported!` | CLI 23 or lower against a newer instance. Update the extension. | [NPM] |
| The CLI checks the scope name only at deploy time. | A wrong name passes `develop` and fails later. | [VID 6MbgVMrB8vo 23:28] |
| Deploy rejects the component name. | The tag needs the prefix of the target instance, in `now-ui.json` and in `createCustomElement`. | [VID 6MbgVMrB8vo 23:28] |
| "scope already taken" | Another application has the scope. | [VID aq5Ww9NPXEc 32:03] |
| Tag starts with a digit (Orlando, personal developer instance) | The scaffold dropped "x_". Add "x-" in `src/<name>/index.js` and `example/element.js`. | [VID 57kbG-dRxJ4 5:25] |
| Blank local page with no error after a tag rename | `example/element.js` still has the old tag. | [VID 6MbgVMrB8vo 43:37] |
| `index.js` and `now-ui.json` have different tags. | Rename in all places: `now-ui.json`, `package.json` (two places), `index.js`. | [VID aq5Ww9NPXEc 29:15] |

Every scope name in the sources has 18 characters or fewer. [GH] [SHARE]
Examples with exactly 18 are `x_759224_menu_bu_1`, `x_85636_btt_prop_1` and `x_363288_uib_drawr`. [GH] [SHARE]

**Deploy behaviour**

| Problem | Cause and fix | Evidence |
|---|---|---|
| A redeploy stops with an overwrite warning. | CLI 23 or lower. The run needs `--force`. Read the warning in section 12.7.9 first. | [VID YO-mKqtfmQA 3:30] [NPM] |
| A forced redeploy breaks pages that use the component. | The old CLI deleted and recreated the records. The page reference pointed at a deleted record. | [VID LJRnEvM7JFM 14:10] |
| A forced deploy deletes pages of the same scope. | `--force` deletes every `sys_ux_macroponent` row of the scope that is not in the build. Use a scope with no pages. | [NPM] [TEST] |
| A redeploy removes event mappings. | Old CLI versions (see 12.7.11). | [GH] |
| Events do not show in UI Builder after the deploy. | CLI below 24: add the events to **Dispatched events** on the `sys_ux_macroponent` record (section 12.9.3). | [GH] [VID fyBVjuAY1wo 2:28] [NPM] |
| The run ends with "Finished deploying!" but rows are missing. | Look for "Table Operation Failure" lines in the output. The CLI skips failed records. | [NPM] |
| The deploy reports success and the component renders, but the properties of `now-ui.json` are missing in UI Builder. | A forum post of 2026 reports this ([thread](https://www.servicenow.com/community/developer-forum/custom-component-cli-deployment-failing-to-create-properties-in/m-p/3535103)). The system log of that instance showed a refused create on `sys_ux_lib_component_prop` from the scope of the component. The deploy wrote no property rows. The poster's fix was to insert the rows with a Global background script, to clear the IndexedDB of the browser, and to place the component again. The post says that UI Builder keeps component definitions in the IndexedDB of the browser. Test UIBW-22 confirmed that the cache is real: the database `UIB` has 35 stores, and its store `COMPONENT_LIST_ALL_CACHED` holds the component list of the toolbox, 486 entries on dev435256 (chapter 16, section 16.11.5). [TEST] The step "clear it after a new deploy" was not run. Our deploy tests wrote no `sys_ux_lib_component_prop` row and did not need one (section 12.8.14). So the two do not agree, and the CLI version of the post is not known. [UNSURE] Test UIBW-12 is planned. | [COMM] |
| Two projects with the same tag overwrite each other. | The `sys_id` comes from the tag (section 12.8.13). | [NPM] |
| The deploy stops on a `now-ui.json` error. | The strict schema check. Fix the manifest (section 12.5.7). | [NPM] |
| The component does not show after the deploy. | Refresh UI Builder fully. Clear the UI Builder cache and the browser cache. | [VID 6MbgVMrB8vo 34:03] [VID kiT_9OGvX5A 12:26] |
| The deploy seems to fail and then works later. | The deploy can lag. One case was a bad scope name plus caching. | [GH] [VID kiT_9OGvX5A 11:37] |
| UI Builder shows "There was a problem loading this component" but the live page renders it. | Not explained. | [VID 6MbgVMrB8vo 47:47] |
| The record is in `sys_ux_macroponent` but the component never shows in the toolbox. | Not solved in the source. | [VID aq5Ww9NPXEc 40:46] |
| A redeploy under a new name leaves the old code row. | One Share file ships an orphan `sys_ux_lib_source_script` row. | [SHARE] |

**Update set**

Speakers describe the update set in three ways.

- One speaker says the deploy goes directly to the instance and creates no update set. [VID aq5Ww9NPXEc 32:03]
- One speaker says the instance shows the new records "in an update set". [VID LJRnEvM7JFM 14:10]
- One speaker says the Vancouver CLI can generate an update set in place of a deploy. [VID PdfKkQXckoU 22:30]

The package source settles the tool side. [NPM]
The deploy code makes no update set call and picks no set (section 12.7.9). So the first speaker is right about the tool.
The third speaker describes the command `generate-update-set` (section 12.7.10). [NPM]
The test settles the instance side. The second speaker is right too. [TEST]
The instance recorded the Table API writes in `sys_update_xml`. [TEST]
The rows are in a `Default` update set of the new application (section 12.7.14). [TEST]
Chapter 16 states the same result.

One Share file is such a generated update set. [SHARE]
Its `sys_remote_update_set.description` is `Automatically created by the CLI`. [SHARE]
Section 12.8.12 lists what is different in that file.

**Login and install**

| Problem | Cause and fix | Evidence |
|---|---|---|
| "Response code 401 (Unauthorized)" | Reset the instance password and make a new profile. | [GH] |
| `snc configure profile set` fails with "invalid username or password", but the password is right. | The instance restricts Basic login to REST. Give the user the role `snc_basic_auth_api_access` (section 12.7.14). | [TEST] |
| "Profile default does not exist" | The command has no `--profile`. Add `--profile <name>` to each `snc ui-component` command. | [TEST] |
| "This instance does not support dynamic commands. Functionality will be limited." | `snc` prints it when it saves a profile. It did no harm to `ui-component`. An answer on Stack Overflow says that the warning goes away after the plugin "CLI Metadata" (`sn_cli_metadata`) is installed on the instance ([question](https://stackoverflow.com/questions/71658191)). We did not install that plugin. | [TEST] [COMM] |
| Password with special characters fails. | Escape the characters when typing them into the CLI. | [GH] |
| Warning that the instance version could not be validated | Harmless. One speaker blames `stats.do` not being public. A Community article says the same and adds "You can safely ignore it". | [VID aq5Ww9NPXEc 32:03] [VID QjUk1HnZwp4 12:20] |
| "SNC is not found, please install SNC from store." | A newer `@servicenow/cli` cannot start `snc`. Install or update `snc`. Community users saw it with extension v27.4.1. | [NPM] |
| A text that the installed ServiceNow CLI does not support profiles with the extension | `snc` is version 1.1.0 or lower. Update `snc`. | [NPM] |
| `snc extension add` fails with "request to https://registry.npmjs.org/@servicenow%2fcli failed." | The network blocks the npm registry. | Community article |
| An old project fails on `now-cli.json` | The current CLI rejects `proxy.origin`, `proxy.port`, `copyFiles` and saved credentials (section 12.6). | [NPM] |
| `npm install` fails with node-gyp (Python) errors. | Reinstall Python and fix the PATH. | [VID QjUk1HnZwp4 12:20] |
| `develop` fails with "Callback was already called". | Delete `node_modules` and install again. | [VID QjUk1HnZwp4 12:20] |
| macOS `EACCES` on a global npm install | Use a per-user npm prefix. | [VID 57kbG-dRxJ4 8:39] |
| Project in a cloud-synced folder | Do not use one. | [VID 57kbG-dRxJ4 14:27] |
| `npm install @servicenow/ui-effect-http -E` fails in PowerShell. | Execution policy. It worked in Git Bash. | [VID LJRnEvM7JFM 9:09] |
| `snc extension add` prints deprecation warnings. | Harmless with the old npm. | [VID LJRnEvM7JFM 5:56] |
| Apple silicon | Needs a Rosetta prefix for the Node 14 install. The exact command is not sure. | [VID QjUk1HnZwp4 0:58] [UNSURE] |

One 2023 setup also installs `yo` (`npm i -g yo`) and the "CLI Metadata" store application on the instance. [VID QjUk1HnZwp4 0:58]

### 12.7.14 Deploy test on dev435256: what is now proven

This project ran the deploy on 2026-11-27. [TEST]
The target was the instance dev435256. The project was `uibm-hello` (section 12.17).
The first round ran the same deploy command two times, without `--force`.
Section 12.7.15 gives round 2, which used `--force`.
The file `notes/instance/component-deploy-test.md` holds the test notes.

**Tools.** [TEST]

| Item | Value |
|---|---|
| `snc` | Version 1.1.3, from the macOS installer of the official GitHub release |
| Extension | `snc extension add --name ui-component` installed version 30.2.0 of `@servicenow/cli` |
| Node.js and npm | Node v26.10.0 and npm 11.19.1 |
| Profile | The name `uibm`, the login method Basic, the user `admin` |

The build and the deploy worked on Node 26. [TEST]
The run printed only webpack deprecation warnings. [TEST]
So version 30.2.0 does not need Node 22 exactly. [TEST]
The command `snc ui-component capture-metrics --disable --profile uibm` worked. [TEST]
Each `snc ui-component` command needed the option `--profile uibm`. [TEST]
Without `--profile`, each command printed "Profile default does not exist" and did nothing. [TEST]

**Login facts.** [TEST]

The first try to make the profile failed. The message was "invalid username or password". [TEST]
The password was right. The cause was a Basic Auth restriction on the instance. [TEST]
The instance has the system property `glide.authenticate.basic_auth.restriction.active` set to `true`. [TEST]
The matching `enforce` property is also `true`. [TEST]
With these values, a user needs the role `snc_basic_auth_api_access` for any Basic login to a REST API. [TEST]
A person added the role to the user `admin`. The `sys_user_has_role` row has the state active. [TEST]
After that, the same command worked. [TEST]

On success, `snc` printed three lines. [TEST]

```
Connection ... successful.
This instance does not support dynamic commands. Functionality will be limited.
Profile uibm has been saved
```

The second line did no harm to the `ui-component` commands. [TEST]

`snc` keeps its data in these places. [TEST]

| Place | What it holds |
|---|---|
| `~/.snc/config.json` | `profiles.<name>.host`, `loginmethod`, `username`, `output`, `hostversion` and `appversion`. It has no password key. |
| The operating system keychain | One macOS keychain item with the service name `snc` |
| `~/.snc/.extensions/` | The extension packages |
| `~/.snc/.logs/` | Logs |

So `snc` keeps the password in the operating system keychain. [TEST]
The test did not read the stored values.
The user `admin` with the role `snc_basic_auth_api_access` can deploy. [TEST]
Section 12.7.15 gives a test of the smallest role.

**First deploy.** The command was `snc ui-component deploy --profile uibm`. [TEST]
The block below is the output of the first deploy. [TEST]
It comes from the file `tests/custom-component/deploy1.log`. [TEST]
The log has 288 lines. [TEST]
Of these, 266 are webpack progress lines that start with `<s> [webpack.Progress]`. [TEST]
Each progress line names one build step. The block keeps four of them and leaves out 262. [TEST]
The block also leaves out three empty lines. [TEST]
It keeps every other line, in the same order. [TEST]
The build lines come first. The 12 deploy lines start at "Deploying component". [TEST]

```
<s> [webpack.Progress] 0%
<s> [webpack.Progress] 10% building
(node:74064) [DEP_WEBPACK_COMPILATION_NORMAL_MODULE_LOADER_HOOK] DeprecationWarning: Compilation.hooks.normalModuleLoader was moved to NormalModule.getCompilationHooks(compilation).loader
(Use `node --trace-deprecation ...` to show where the warning was created)
<s> [webpack.Progress] 92% sealing asset processing SourceMapDevToolPlugin externals/uibm-hello/index.min.js generated SourceMap
There are no TOML files to parse.
(node:74064) [DEP_WEBPACK_COMPILATION_ASSETS] DeprecationWarning: Compilation.assets will be frozen in future, all modifications are deprecated.
BREAKING CHANGE: No more changes should happen to Compilation.assets after sealing the Compilation.
	Do changes to assets earlier, e. g. in Compilation.hooks.processAssets.
	Make sure to select an appropriate stage from Compilation.PROCESS_ASSETS_STAGE_*.
<s> [webpack.Progress] 100%
Deploying component to https://dev435256.service-now.com...
Creating scope, x_906694_uibm_cc
Creating e7ef1c6749c29a654431c70f68f96d60 in sys_ux_lib_asset
Creating 0f6f3fcee7e510bd189e45054e534f51 in sys_ux_lib_asset
Creating x-906694-uibm-hello (8a486688f122e87b30db1924b58c1596) in sys_ux_lib_component
Creating label (1674461b7f98ac98de0d884dcb6fb19e) in sys_ux_lib_component_attr
Creating emphasized (741fdde2f73a275c7e39f6dc04f79404) in sys_ux_lib_component_attr
Creating 15d6841dcce2ae3d595053aa46589b35 in sys_ux_event
Creating UIBM Hello (68616fc77a72f6a2b45748cefb5e3d3c) in sys_ux_macroponent
Creating UIBM Hello (4c52a2084dad121715cfa00c816f5b52) in sys_uib_toolbox_component
Creating 8d032fa90566fb847bfdbe1212b5cec2 in sys_ux_lib_component_m2m_asset
Finished deploying!
```

So the CLI wrote nine records, after it made the scope. [TEST]
The record writes took about 3 seconds. [TEST]

**Records after the first deploy.** Read-only queries found these rows. [TEST]
Each row has `sys_scope` and `sys_package` set to the new application. [TEST]
Each row has `sys_created_by` = `admin`. [TEST]

| Table | Rows | What the rows hold |
|---|---|---|
| `sys_app` | 1 | `sys_id` = `95db17b983f45310d6401665eeaad32c`. `name` = `uibm-hello`, the npm package name. `scope` = `x_906694_uibm_cc`. `version` = 1.0.0. `vendor_prefix` is empty. `active` is true. The `sys_id` is a normal instance value, not an md5 value. |
| `sys_ux_lib_asset` | 2 | `name` = `uibm-hello/index` holds the JavaScript bundle in `content`. `name` = `uibm-hello/index.min.js.map` holds the source map in `content`. Both have `sys_policy` = `read`. |
| `sys_ux_lib_component` | 1 | `tag` = `x-906694-uibm-hello`. `source_script_name` = `uibm-hello`. `source_script` is empty. `required_translation_keys` = `[]`. |
| `sys_ux_lib_component_attr` | 2 | `element` = `label` with `internal_type` = `string` and `default_value` = "Hello from UIBM". `element` = `emphasized` with `internal_type` = `boolean` and `default_value` = "false". `model` = the component `sys_id`. `name` = `var__m_sys_ux_lib_component_attr_<component sys_id>`. `order` = 100. |
| `sys_ux_event` | 1 | `event_name` = `UIBM_HELLO#CLICKED`. It has `label` and `description`. `props` is JSON with 3 payload fields. Each field has `fieldType` and `valueType` "string". `schema_version` = 1.0.0. `interfaces` = `[]`. |
| `sys_ux_macroponent` | 1 | `root_component` = the component. `category` = `primitives`. `composition` = `[]`. `props` is JSON with 2 props. `dispatched_events` = the event `sys_id`. `schema_version` = 1.0.0. `data` and `layout` are empty. |
| `sys_uib_toolbox_component` | 1 | It has `label` and `description`. `icon` = `document-outline`. `macroponent` = the macroponent. `component_config` = `{}`. `order` = 0. |
| `sys_ux_lib_component_m2m_asset` | 1 | `component` = the component. `asset` = the bundle asset only, not the source map. `sys_policy` = `read`. |
| `sys_ux_lib_source_script` | 0 | The 30.2.0 deploy does not use this table. The code is in `sys_ux_lib_asset.content`. |
| `sys_attachment` | 0 | The deploy wrote no attachment. The bundle was small. |
| `sys_documentation` | 2 | The field labels of the two attributes. The instance makes them, not the CLI. |
| `sys_metadata`, all classes in the scope | 11 | |

Each prop in `sys_ux_macroponent.props` has six keys. [TEST]
They are `defaultValue`, `fieldType`, `mandatory`, `readOnly`, `typeMetadata` and `valueType`. `typeMetadata` is `{}`. [TEST]
`sys_ux_macroponent.associated_types` holds two `sys_id` values. [TEST]
They are `d8899a0473000010f7353c78caf6a750` and `c1251a89db4c1010793ddf6b5e96199c`. [TEST]
The `sys_update_xml` name of a field label has this form. [TEST]

```
sys_documentation_var__m_sys_ux_lib_component_attr_<component sys_id>_<element>_en
```

**Update set finding.** This finding corrects an earlier statement of this book. [TEST]
The CLI makes no update set call. [NPM]
But the instance records every write of the deploy as a customer update. [TEST]

- The app creator made a new update set with the name `Default` for the application `uibm-hello`. [TEST]
- Its `sys_update_set.sys_id` is `99db17b983f45310d6401665eeaad331`. Its state is `in progress`. `is_default` is true. [TEST]
- `sys_update_xml` has 12 rows in that set. Each row has `action` = `INSERT_OR_UPDATE`. [TEST]
- `sys_update_version` has 16 rows for the same names. [TEST]

The 12 `sys_update_xml` rows have these types. [TEST]

| Type | Rows |
|---|---|
| Custom Application (`sys_app_<id>`) | 1 |
| UX Asset | 2 |
| UX Component Definition | 1 |
| Component Attribute | 2 |
| Field Label | 2 |
| UX Event | 1 |
| UX Macroponent Definition | 1 |
| Builder Component | 1 |
| UX Component Assets | 1 |

So a component deploy is a normal customer update on the instance. [TEST]
This differs from `now-sdk install`. That command wrote no `sys_update_xml` rows in our test. [TEST]
An administrator could move the component with that `Default` update set. The test did not try this. [UNSURE]

**Second deploy.** The test ran the same command again. Nothing in the project had changed. [TEST]
The command had no `--force`. [TEST]
The console printed "Found existing scope, x_906694_uibm_cc". [TEST]
Then it printed one line "Updating <same sys_id> in <table>" for each of the nine records. [TEST]
Then it printed "Finished deploying!". [TEST]

- Every `sys_id` is the same as in the first deploy. [TEST]
- So the record ids are stable, as the md5 rule in the source says (section 12.8.13). [TEST]
- A redeploy is an upsert. It does not need `--force`. [TEST]
- `sys_mod_count` is 1 on the asset, component, event, macroponent, toolbox and join rows. [TEST]
- `sys_mod_count` is 2 on the two attribute rows. [TEST]
- `sys_update_xml` still has 12 rows. They are the same rows, updated. [TEST]
- No table has a duplicate row. [TEST]

**Not tested in this round.** Round 2 covered three of these points (section 12.7.15).

- The option `--force`. Round 2 tested it.
- Whether the component shows in UI Builder and renders on a page. Round 2 tested it.
- The smallest role for a deploy. Round 2 tested it in part.
- The command `develop`, the command `generate-update-set`, a login with OAuth and a large bundle. These stay open.

### 12.7.15 Round 2 of the test: render, UI Builder, --force and the smallest role

Round 2 ran on the same day on dev435256. [TEST]
The file `notes/instance/component-deploy-test.md` holds the notes, under the heading "Round 2".

**The component renders from a hand-made node.** [TEST]

The test used the page of the import test, `/now/uibm-it-1/home`. This page is in Global. [TEST]
Its `sys_ux_macroponent` row has the `sys_id` `77cc63b27eecfb49f0bb4d8a9b84690b`. [TEST]
One Table API PATCH added one node to `sys_ux_macroponent.composition`. [TEST]
The same PATCH added one item to `layout.default.items`. [TEST]
This is the node. [TEST]

```json
{"elementId":"uibm_hello_1","elementLabel":"UIBM Hello 1","definition":{"id":"68616fc77a72f6a2b45748cefb5e3d3c","type":"MACROPONENT"},"propertyValues":{"label":{"type":"JSON_LITERAL","value":"Hello from a hand-made node"},"emphasized":{"type":"JSON_LITERAL","value":true}}}
```

This is the layout item. [TEST]

```json
{"element_id":"uibm_hello_1","styles":{}}
```

`definition.id` is the `sys_id` of the `sys_ux_macroponent` row of the component. [TEST]
It is not the `sys_id` of the `sys_ux_lib_component` row. [TEST]
At run time, the page showed the label in bold, the button and the text "Clicks: 0". [TEST]
Two clicks gave "Clicks: 2". [TEST]

![The test component on the import test page at its runtime URL.](../images/13-custom-component-runtime.jpg)

Two results follow. [TEST]

- A page in Global can use a component from an `x_` scope. [TEST]
- A generator can place a custom component with the same minimal node form as a standard component. [TEST]

**UI Builder accepts the node.** [TEST]

- The editor opened the page with no error. [TEST]
- The content tree shows "UIBM Hello 1" under Body. [TEST]
- The Configure tab shows the two properties from `now-ui.json`. [TEST]
- They are a text field "Label" and a check box "Emphasized". Both hold the values of the hand-made node. [TEST]
- The Events tab lists the event by its label, "UIBM Hello clicked", with "Add handler". [TEST]
- In Add content, a search for "UIBM" gives one result, "UIBM Hello". [TEST]
- The result is under the filter group "Others (1)". All other groups show 0. [TEST]
- The tile shows a puzzle-piece icon. It does not show the `document-outline` icon of `sys_uib_toolbox_component.icon`. [TEST]

![The Add content search "UIBM" finds the custom component "UIBM Hello" in the category Others (1).](../images/req-ch12-01.jpg)

The test saved nothing in UI Builder. [TEST]
Section 12.9 shows the Configure tab and the toolbox tile in two figures.

**A Table API scope fact.** The test found this fact on the way. [TEST]

- A Table API POST had `sys_scope` and `sys_package` in the body. The current application of the session was Global. [TEST]
- The instance made the row in Global. It ignored both body fields. [TEST]
- The same POST with the URL parameter `sysparm_transaction_scope=<sys_app sys_id>` made the row in that application scope. [TEST]

The CLI sends this parameter on each record write (section 12.7.9). [NPM]

**The forced deploy.** This was the third deploy. [TEST]
First the test made two decoy rows in the scope `x_906694_uibm_cc`. They were not part of the build. [TEST]

| Decoy row | Table | Value |
|---|---|---|
| "UIBM force decoy page" | `sys_ux_macroponent` | `category` = `page` |
| "UIBM decoy event" | `sys_ux_event` | `event_name` = `UIBM_DECOY#EVENT` |

The command was `snc ui-component deploy --profile uibm --force`. [TEST]
The console printed these lines in this order. The notes shorten each `sys_id`. [TEST]

```
Found existing scope, x_906694_uibm_cc
Deleting UIBM Hello clicked (15d6841d...) in sys_ux_event
Deleting Label (1674461b...) in sys_ux_lib_component_attr
Deleting UIBM decoy event (1e5d93bd...) in sys_ux_event
Deleting UIBM force decoy page (295d53bd...) in sys_ux_macroponent
Deleting UIBM Hello (4c52a208...) in sys_uib_toolbox_component
Deleting UIBM Hello (68616fc7...) in sys_ux_macroponent
Deleting Emphasized (741fdde2...) in sys_ux_lib_component_attr
Deleting 8d032fa9... in sys_ux_lib_component_m2m_asset
Updating e7ef1c67... in sys_ux_lib_asset
Updating 0f6f3fce... in sys_ux_lib_asset
Updating x-906694-uibm-hello (8a486688...) in sys_ux_lib_component
Creating label / emphasized in sys_ux_lib_component_attr
Creating 15d6841d... in sys_ux_event
Creating UIBM Hello (68616fc7...) in sys_ux_macroponent
Creating UIBM Hello (4c52a208...) in sys_uib_toolbox_component
Creating 8d032fa9... in sys_ux_lib_component_m2m_asset
Finished deploying!
```

The run gave four findings. [TEST]

- The delete warning is proven. `--force` deleted both decoy rows, and they did not come back. [TEST]
- A UI Builder page is a `sys_ux_macroponent` row. So `--force` in a scope with pages deletes those pages. [TEST]
- `--force` updates `sys_ux_lib_asset` and `sys_ux_lib_component` rows in place. [TEST]
- It deletes the attribute, event, macroponent, toolbox and join rows and creates them again. [TEST]

The new rows have the same `sys_id` values as before. [TEST]
They have a new `sys_created_on` value, and `sys_mod_count` is 0. [TEST]
The page `/now/uibm-it-1/home` still rendered the component after the forced deploy. [TEST]
The reason is that the `sys_id` of the macroponent did not change. [TEST]

**DELETE rows in the Global update set.** [TEST]

- Each delete wrote one `sys_update_xml` row with `action` = `DELETE`. There are 8 such rows. [TEST]
- These 8 rows went to the Global `Default` update set. [TEST]
- That set is the `sys_update_set` row `0f069bb055b703102ca070799200e85d`. [TEST]
- The field `sys_update_xml.application` on these rows still names the component application. [TEST]
- The `INSERT_OR_UPDATE` rows stayed in the `Default` update set of the application. [TEST]
- After the run, the application has 22 `sys_update_xml` rows: 14 `INSERT_OR_UPDATE` rows and 8 `DELETE` rows. [TEST]
- The 14 rows are the 12 rows from before and the 2 decoy rows. [TEST]

So one record name can have a `DELETE` row in one set and an `INSERT_OR_UPDATE` row in another set. [TEST]
A move by update set after a forced deploy needs care with the commit order.

**The smallest role.** The test used impersonation. It did not use a second `snc` login. [TEST]
The test user was `uibm.roletest`. This user has no password. [TEST]
The user `admin` impersonated the test user in the browser. [TEST]
The call was `POST /api/now/ui/impersonate/<sys_id>`. [TEST]
Then the session sent Table API POSTs with `sysparm_transaction_scope` to five deploy tables. [TEST]
The test deleted its test rows afterwards. [TEST]

The table `sys_security_acl_role` gives these roles for create, write and delete. [TEST]

| Table | Roles on the ACLs |
|---|---|
| `sys_ux_lib_asset`, `sys_ux_lib_component`, `sys_ux_lib_component_attr`, `sys_ux_lib_component_m2m_asset` | `ui_builder_admin` only |
| `sys_uib_toolbox_component` | `admin`, `ui_builder_admin` |
| `sys_ux_event` | `delegated_developer`, `ui_builder_admin` |
| `sys_ux_macroponent` | `delegated_developer` (create only), `ui_builder_admin` and one more role |
| `sys_app` (write) | `admin` |

The role `admin` passes every ACL. [TEST]
The role `ui_builder_admin` contains the roles `ui_interaction_admin`, `canvas_user` and `workspace_admin`. [TEST]

| Roles of the test user | Result of the five POSTs |
|---|---|
| No role | Each POST returned 403, "ACL Exception Insert Failed due to security constraints". A read of `sys_ux_macroponent` returned 200. |
| Only `ui_builder_admin` | Each POST returned 201. The rows were in the scope `x_906694_uibm_cc`. |

So `ui_builder_admin` passes the ACLs of the component tables. [TEST]
It is enough for the record writes into a scope that exists. [TEST]
It is not enough for a full deploy. Round 3 corrects that reading (section 12.7.16). [TEST]
On an instance with the Basic Auth restriction, a Basic login also needs `snc_basic_auth_api_access`. [TEST]

This result has limits.

- The test did not run a real `snc ui-component deploy` as that user.
- This round did not cover the scope creation through `/api/now/appcreator`. Round 3 covered it.

**Not tested in this round.** Section 12.7.16 gives round 3 and the list of open points after all rounds.

### 12.7.16 Round 3 of the test: the role for a full deploy, and --force against a real page

Round 3 ran on the same day on dev435256. [TEST]
The file `notes/instance/component-deploy-test.md` holds the notes, under the heading "Round 3".

**The role for a full deploy.** This part corrects round 2. [TEST]
Round 2 found that `ui_builder_admin` is enough for the record writes.
Round 3 shows that it is not enough for a full deploy. [TEST]

The test user was again `uibm.roletest`, with the one granted role `ui_builder_admin`. [TEST]
The method was again impersonation in the browser, not a real `snc` login. [TEST]
With that one grant, `sys_user_has_role` shows the granted role and every role inside it. [TEST]
The notes list these roles. [TEST]

- `ui_builder_admin`, `workspace_admin`, `ui_interaction_admin`, `canvas_user`
- `workspace_user`, `workspace_list_admin`, `agent_workspace_user`
- `uxframework_user`, `uxframework_designer`
- `form_admin`, `ui_action_admin`, `personalize_form`, `template_read_global`
- `interaction_admin`, `interaction_agent`, `chat_admin`, `ui_notification_admin`
- `sn_uib_collab.user`, `snc_required_script_writer_permission`

The CLI makes three calls before it writes a record (section 12.7.9). [NPM]
The test sent the same three calls as the test user. [TEST]

| Call | Result as the test user |
|---|---|
| `POST /api/now/appcreator` | 403 "User Not Authorized", with the detail "Failed API level ACL Validation" |
| `GET /api/now/table/sys_app?sysparm_query=scope=x_906694_uibm_cc` | 403 "Insufficient rights to query records". This is a query ACL failure. The part below explains it. |
| `GET /api/now/table/sys_properties?sysparm_query=name=glide.appcreator.company.code` | 200 with an empty result. The user cannot read the property row. |

So a user with only `ui_builder_admin` has three gaps. [TEST]

- The user cannot make a scope. [TEST]
- The user cannot filter `sys_app` by `sys_app.scope`. So the user cannot look up a scope that exists. [TEST]
- The user cannot read the company code property. [TEST]

A real `snc ui-component deploy` as that user fails (section 12.7.18). [TEST]
This is also likely for a deploy into a scope that exists. [UNSURE]
Only a real login test can prove it. The test user now has `snc_basic_auth_api_access` for that test. [TEST]
The role `admin` works. [TEST]
Round 3 did not find the smallest role for the app creator endpoint. [TEST]
Round 4 found three roles that pass the call (section 12.7.17). [TEST]

**Why the `sys_app` lookup fails: a query ACL.** This part corrects rounds 3 and 4. [PDI] [DOC]
The 403 on the `sys_app` call is not a plain read failure. [PDI]
It is a query ACL failure. [PDI] The query ACL fails because the user cannot read the field. Round 6 showed the fix: two read rules, on `sys_app` and on `sys_app.scope`. With them the role can deploy into an existing scope, and no query ACL is needed (section 12.7.19). [TEST]
A query ACL decides if a user may filter or sort on a field (section 15.5.1). [DOC]
The call filters on `sys_app.scope` with an equals term. [TEST]
An equals term needs the operation `query_match`. [DOC]
No `sys_security_acl` row with the operation `query_match` exists for `sys_app.scope`. [PDI]
So the `*.*` `query_match` ACL applies. [PDI]
That ACL allows the filter only if the user can read the field. [PDI]
It uses the security attribute `HasRightsToReadIsTrue`. [PDI]
The read ACL `sys_app.*` has this script. [PDI]

```
(GlideSecurityManager.get().isScopeAdmin(current.sys_id) || gs.hasRole("admin")) && current.getValue("private") != 1
```

So only a user with `admin` or a scope administrator of the app can read the field. [PDI]
Any other user cannot filter on it. [PDI]
A list gives no error for the same filter. It drops the filter term and shows this message. [PDI]

```
Part of the query on sys_app has been ignored because of insufficient access for 'query_match' operation on sys_app.scope
```

The scope lookup of the CLI is a `scope=` filter on `sys_app` (section 12.7.9). [NPM]
So the lookup fails for a deploy user without `admin`. [PDI]
Two things can change this result. [PDI]

- The user is scope administrator of the app. [PDI]
- Someone adds a `query_match` ACL for `sys_app.scope`. [PDI]

One case is not tested. The app creator makes the creator of an app a delegated developer (section 12.7.17). [TEST]
We do not know if that user passes `isScopeAdmin` for the app. [UNSURE]

**The forced deploy against a real page.** This was the fourth deploy. [TEST]
The test first made a real page in the scope `x_906694_uibm_cc`. [TEST]
It wrote two rows with the Table API and `sysparm_transaction_scope`. [TEST]

| Row | `sys_id` | What it is |
|---|---|---|
| `sys_ux_macroponent` | `a850233583385310d6401665eeaad3e7` | `category` = `page`. A copy of the import test page, with the heading "Real page in the component scope" and the custom component node. |
| `sys_ux_screen` | `e450e33583385310d6401665eeaad314` | The name "Home cc scope variant". The same `app_config` and `screen_type` as the variant of the experience `uibm-it-1` that was there before. `order` = -10. That older variant has `order` = 0. |

Before the deploy, `/now/uibm-it-1/home` showed the new page. The lowest order wins. [TEST]
So the page was real and live. [TEST]
The command was `snc ui-component deploy --profile uibm --force`. [TEST]
The console had this line. [TEST]

```
Deleting Home cc scope variant (a850233583385310d6401665eeaad3e7) in sys_ux_macroponent
```

The console shows the `sys_name` of the row. The instance had set it to the name of the screen. [TEST]

After the deploy, the test found this. [TEST]

- The `sys_ux_macroponent` row of the page is gone. [TEST]
- The `sys_ux_screen` row stays. Its `macroponent` field is now empty. [TEST]
- On that row, `active` is still true and `order` is still -10. [TEST]
- `/now/uibm-it-1/home` shows the older variant again, with the heading "UIBM IT 1 works edited". [TEST]
- The runtime skipped the screen with no macroponent and used the next variant. [TEST]
- The page showed no error. [TEST]
- The records of the component came back with the same `sys_id` values, as in round 2. [TEST]

So `--force` deletes real UI Builder pages in the scope, and it gives no warning. [TEST]
It leaves `sys_ux_screen` rows with an empty `macroponent` field. [TEST]

**Not tested after all rounds.**

- The command `develop` and the command `generate-update-set`.
- A real `snc ui-component deploy` by a user with only `ui_builder_admin`.
- A real `snc` login with `ui_builder_admin` and one of the three roles that pass the app creator call (section 12.7.17).
- Which of those three roles contains which.
- `--force` in a scope with controllers, sub pages or the pages of a Fluent application.
- What UI Builder shows for a variant whose `sys_ux_screen.macroponent` is empty.
- A save of the page in UI Builder, and a handler on the event.
- A login with OAuth.
- A large bundle, which may go through the attachment path.
- A move of the component with its `Default` update set.

### 12.7.17 Round 4 of the test: which role passes the app creator call

Round 4 looked for the role that the app creator call needs. [TEST]
No REST endpoint ACL on the instance names `/api/now/appcreator`. We read all 99 ACLs of the type `REST_Endpoint`. [TEST]
So the check is in platform code, and we tested candidate roles one at a time. [TEST]

The user `uibm.roletest` kept the role `ui_builder_admin`. [TEST]
For each run we added one candidate role, sent the call as that user, and removed the role again. [TEST]
The call was `POST /api/now/appcreator` with the body keys `name`, `short_description` and `scope`. [TEST]

| Candidate role added | Result of the app creator call |
|---|---|
| none (`ui_builder_admin` only) | 403 "User Not Authorized", "Failed API level ACL Validation" |
| `delegated_developer` | 403, the same message |
| `sn_g_app_creator.app_creator` | 201. The call made the app `x_906694_uibm_r1`. |
| `sn_app_eng_studio.user` | 201. The call made the app `x_906694_uibm_r3`. |
| `app_engine_admin` | 201. The call made the app `x_906694_uibm_re`. |

[TEST]

A first try with `app_engine_admin` and the scope `x_906694_uibm_r4` returned 400 "Scope name invalid". The cause is not known. [TEST] [UNSURE]

Other results of round 4:

- After a successful create, the instance made the creator a delegated developer of the new app. [TEST]
- It granted `delegated_developer` and about 17 roles for that app, named `sn_dd_<app name>_<permission>`. [TEST]
- Examples are `sn_dd_uibm-roletest-1_uibuilder`, `sn_dd_uibm-roletest-1_allmetadata`, `sn_dd_uibm-roletest-1_tablesforms` and `sn_dd_uibm-roletest-1_deleteapplication`. [TEST]
- With `sn_g_app_creator.app_creator` or `app_engine_admin` added, the user still got 403 on a `sys_app` query by scope. [TEST]
- The cause of this 403 is the query ACL rule for `sys_app.scope`, not a plain read failure (section 12.7.16). [PDI]
- The same user still got an empty result for the property `glide.appcreator.company.code`. [TEST]
- So the scope lookup of the CLI fails for such a user, unless the user is scope administrator of the app. [PDI]
- We did not test if the creator of an app passes as its scope administrator. A real login test must decide this. [UNSURE]
- We did not check which of the three passing roles contains which. [TEST]
- `sn_g_app_creator.app_creator` is the narrowest by its description. [TEST]
- Its description is: "Allows non-admin users to access the Guided Application Creator to create new applications". [TEST]

The method has a limit. The test used impersonation in a browser session, not a Basic login by `snc`. [TEST]

Round 4 left three empty test apps on dev435256: `x_906694_uibm_r1`, `x_906694_uibm_r3` and `x_906694_uibm_re`. [TEST]
Their `sys_created_by` value is `uibm.roletest`. [TEST]
The user has only `ui_builder_admin` and `snc_basic_auth_api_access` again. [TEST]

### 12.7.18 Round 5 of the test: a real deploy as the role-only user

Rounds 2 to 4 used impersonation. Round 5 used a real `snc` login. [TEST]

The test user was `uibm.roletest`. The user had two direct roles: `ui_builder_admin` and `snc_basic_auth_api_access`. The `snc` profile `uibmrole` used Basic login for this user.

- `snc configure profile set` reported a successful connection. So Basic login works with these two roles. [TEST]
- The command was `snc ui-component deploy --profile uibmrole`, without `--force`. The scope `x_906694_uibm_cc` already existed.
- The build step passed.
- The deploy step failed at its first read. [TEST]

```text
Deploying component to https://dev435256.service-now.com...
Failed to deploy (Table Operation Failure: Table Operation READ Failure:
Response code 403 (Forbidden) : Field(s) present in the query do not have
permission to be read : Unable to deploy a component into instance)
```

The tool reads `sys_app` with a filter on `sys_app.scope`. The instance refuses the filter, because the user cannot read that field (section 12.7.19).

Three more facts came from this round.

- The tool wrote no record. The two `sys_ux_lib_asset` rows kept their old `sys_updated_on` value. [TEST]
- The process exit code was 0, although the deploy failed. [TEST] A script must read the output text. The exit code does not show the failure.
- The log is `tests/custom-component/deploy5-roleonly.log`.

So the role `ui_builder_admin` alone cannot deploy a component with `snc`. [TEST] This also holds for a scope that already exists.

Rounds 6 and 7 tested the remaining cases (section 12.7.19). [TEST]

### 12.7.19 Round 6 of the test: the ACLs that make the role-only deploy work

Round 6 added Access Control List (ACL) rules for the role `ui_builder_admin`, one step at a time. [TEST] A Fluent test app carried the rules. After each step, the user `uibm.roletest` ran the deploy again.

| Step | Rules for `ui_builder_admin` | Result |
|---|---|---|
| 1 | `query_match` on `sys_app.scope` | The same 403. The query ACL alone does not help. [TEST] |
| 2 | Step 1, plus `read` on `sys_app.scope` | The query passes, but it returns no row. The tool then tries to create the scope, and gets 403 from the app creator. [TEST] |
| 3 | `read` on `sys_app.scope` and `read` on `sys_app`. No `query_match` rule. | The deploy works. The tool finds the scope and updates all nine records. [TEST] |

So the real cause is a read gap. It is not a missing query ACL. [TEST]

- The Table API refuses a filter on a field that the user cannot read.
- The default `*.*` rule for `query_match` passes when the user can read the field. So no extra query ACL is needed.
- The closest read rule for `sys_app.scope` is `sys_scope.scope`, on the parent table. [PDI] That rule needs roles that the test user does not have.
- The row read on `sys_app` is a second gap. Without it the query returns nothing.

With the two read rules, these roles are enough to deploy into an existing scope: `ui_builder_admin` and `snc_basic_auth_api_access`. [TEST] The empty company code property did not stop this deploy. [TEST]

**The exit code is always 0.** Every run of `snc ui-component deploy` in rounds 5 and 6 ended with exit code 0. [TEST] This includes the runs that printed "Failed to deploy". A script or a pipeline cannot trust the exit code. It must search the output for "Finished deploying!" or "Failed to deploy".

**A new scope as a non-admin user fails in the tool.** The test user got the role `sn_g_app_creator.app_creator`. [TEST]

- The tool then failed 7 times in 7 runs at "Creating scope". Rounds 7 and 8 of the test hold these runs. The app creator answered 400 "Application could not be created". The instance made no `sys_app` row. [TEST]
- The same user made the same call in a browser session, by impersonation. The call passed with 201, four times. [TEST] The body held the same `name`, `scope` and `logo` values as the call of the tool.
- So the body is not the cause. The difference is the session: the tool uses a Basic login, and the test used a browser session. Round 9 proved that the session type is the cause (below). [TEST]
- The role `admin` does not have this problem. The first deploy created its scope through the tool. [TEST]
- We then added the role `app_engine_admin` to the test user. The tool failed with the same 400. So the cause is not one of the app creator roles. [TEST]
- The instance log (`syslog`) has no cause line. It holds only `ServiceException: Application could not be created` from `AppCreatorREST.createBasicApplication(AppCreatorREST.java:142)`, for the user `uibm.roletest`. [PDI]
- The tool posts to `api/now/appcreator`. By its source, the body is `{name, short_description, scope, logo}`. [NPM]
- We could not capture the real request of the tool. We set a Node `--require` hook through `NODE_OPTIONS`, but the hook never loaded. So `snc` does not pass that variable to the extension process. [TEST]
- Three cases are known. `admin` with a Basic login passes. A non-admin user in a browser session passes. A non-admin user with a Basic login fails. [TEST]
- Our best guess for the reason behind it is about the current application. The app creator must set the current application and the update set of the session. That step may fail in a REST session of a non-admin user. We did not test this guess. [UNSURE]
- One side effect supports the guess. The browser calls by impersonation switched the current application of `admin` to "uibm-hellofour". We set it back to Global. [TEST]

**Round 9: the cause is the session type.** Round 9 ran on 2026-11-28 with a new test user, `uibm.t.session`. [TEST] The user has three direct roles: `ui_builder_admin`, `snc_basic_auth_api_access` and `sn_g_app_creator.app_creator`. The user has a password, so no impersonation was needed. The same user made the same call three times in the same minute. The call was `POST /api/now/appcreator` with the body `{name, short_description, scope}`.

| Session of the call | Result |
|---|---|
| `curl` with a Basic login and no cookies | 400 "Application could not be created" |
| `curl` with a Basic login and a cookie jar: first a GET, then the POST in the same session | 400, with the same text |
| A real browser session: a login at `login.do`, then a fetch with the `X-UserToken` header | 201. The instance created the application `x_906694_uibm_s3`. |

Round 9 proves four points. [TEST]

1. The `snc` tool is not at fault. A plain `curl` call fails in the same way.
2. The app creator refuses a non-admin user in a REST session. A REST session is a session that a Basic login opens, with no interactive login.
3. The app creator accepts the same user in a browser session.
4. Cookies do not change the result. A REST session with a cookie jar still fails.

`admin` passes in both kinds of session. [TEST] The browser call also set the current application of the user to the new application, "UIBM S3". [TEST] This is the same side effect as in round 7. Why the platform refuses the REST session is still not known. [UNSURE]

**A new component in an existing scope works.** A browser call created the scope `x_906694_uibm_rf` for the test user. The tool then deployed a new component into it as that user. [TEST] It printed "Found existing scope", nine "Creating" lines and "Finished deploying!".

So a non-admin developer can deploy with `snc`, but an administrator must create the scope first. [TEST] The developer can also create the scope in a browser session, with an app creator role. The tool cannot do it for that developer. The developer needs `ui_builder_admin`, `snc_basic_auth_api_access` and the two read rules above.

**Fault 1: a deploy into an admin-made scope passes, but the rows are empty (test UIBT-156).** [TEST] The sentence above is true for the end message only. The role-only user `uibm.roletest` deployed into `x_906694_uibm_ka`, a scope that `admin` had made.

- Both runs, with and without `--force`, printed "Finished deploying!".
- After the forced run all 21 `sys_ux_lib_component_attr` rows were empty. `element`, `label`, `column_label`, `internal_type`, `model` and `default_value` held nothing. `name` was `var__m_sys_ux_lib_component_attr_`. The tool printed no error for them.
- The update of `sys_uib_search_facet_item_m2m_element` failed with 403 in both runs. The delete of the old `sys_attachment` failed with 403. The tile icon then had two attachments.
- The cause is in the ACL tables. The row rules of `sys_ux_lib_component_attr` carry `ui_builder_admin`. The field rules come from the parent tables: `var_dictionary.*` (create and write) and `sys_dictionary.*` (write). The user holds none of their roles. So the Table API saves the row and drops the field values, with an HTTP success.
- The same user wrote good rows in `x_906694_uibm_rf`, a scope that the user had made. There the user is a delegated developer. So the result depends on who made the scope.
- The component still rendered, and UI Builder still showed its properties. Both read `sys_ux_macroponent.props`.
- An `admin` deploy with `--force` repaired the rows (test UIBT-155, variant 11).

So check the attribute rows after a deploy by a user without the role `admin`. Do not trust the end message.

**Fault 2: one tag in two scopes replaces the code (test UIBT-155).** [TEST] A second project used the tag `x-906694-uibm-kb` of the first project, with the scope `x_906694_uibm_kc`.

- The tool looks for old rows only in its own scope. So it tries to create the rows again.
- Six inserts fail with "403 Error during insert", because the sys_ids exist. No row of the first scope changes.
- The tool writes its own two bundle assets. It also writes one `sys_ux_lib_component_m2m_asset` row. That row links the component of the FIRST scope to the NEW bundle.
- At run time the tag then runs the code of the second project. The test page showed the text of the second project.
- The run still ends with "Finished deploying!".
- To repair it, delete that one `sys_ux_lib_component_m2m_asset` row.

So a user who can deploy into any scope can replace the code of a component of another scope. Never reuse a component tag across scopes. Chapter 15, section 15.14, has the security view.


## 12.8 What a deploy creates

### 12.8.1 Overview

A deploy makes a scoped application and a set of records in that scope. [VID CdFnaYehZPQ 42:46]
Every record of the component has `sys_scope` set to the `sys_id` of the `sys_app` row. [SHARE]
The scope does not show in Studio. [VID 57kbG-dRxJ4 42:51]

Speakers count the application files. [VID YO-mKqtfmQA 12:55]

- Without the `uiBuilder` block: two files. They are the component definition and the source code.
- With the `uiBuilder` block: four files. The two extra files are the builder component and the macroponent.

Fewer than four files means that the UI Builder registration is missing. [VID ydtlrsFjwBA 57:12]
The videos do not read out the table names. The update sets below give them. [SHARE]
The CLI source gives the same table names (section 12.7.9). [NPM]

This section has three kinds of evidence.

- Share update sets and GitHub repositories show records that real deploys made. [SHARE] [GH]
- The CLI package shows what the code builds. [NPM]
- This project ran one deploy test with CLI version 30.2.0. Section 12.7.14 lists its records. [TEST]

![Records of a deployed custom component and their references.](../diagrams/ch12-deploy-records.svg)

The sources show two generations of the record set. [SHARE] [GH]
The difference is where the compiled JavaScript lives.

| Record (table) | CLICK (2023) | TUI (2023) | DRAWER (2025) |
|---|---|---|---|
| `sys_app` | 1 | 1 | 1 |
| `sys_ux_lib_component` | 1 | 1 | 1 |
| `sys_ux_lib_source_script` | 2 | 1 | 0 |
| `sys_ux_lib_asset` | 0 | 0 | 2 |
| `sys_ux_lib_component_m2m_asset` | 0 | 0 | 1 |
| `sys_ux_lib_component_attr` | 1 | 1 | 7 |
| `sys_documentation` | 1 | 1 | 0 |
| `sys_ux_lib_component_slot` | 0 | 0 | 3 |
| `sys_ux_lib_component_action` | 1 | 0 | 0 |
| `sys_ux_event` | 1 | 0 | 2 |
| `sys_ux_macroponent` | 1 | 1 | 1 |
| `sys_uib_toolbox_component` | 1 | 1 | 1 |
| `db_image` with `sys_attachment` and `sys_attachment_doc` | 0 | 0 | 1 |

CLICK, TUI and DRAWER are three update sets from ServiceNow Share. [SHARE]
CLICK is "Clickable Wrapper", TUI is "TUI Image Editor" and DRAWER is "Next Experience Drawer". [SHARE]
CLICK and TUI are exports from an instance. The CLI itself wrote DRAWER. [SHARE]

The older set keeps the code in `sys_ux_lib_source_script.script`. [SHARE]
The newer set keeps the code in `sys_ux_lib_asset.content`. [SHARE]
No source states which release made the change. [UNSURE]
One repository has file names for both tables. Whether both can exist for one component is not sure. [GH] [UNSURE]
The CLI package narrows the time. [NPM]

- The transform of version 24.0.1 names both tables. It puts the bundle in `sys_ux_lib_source_script`.
- DRAWER has `"tectonicVersion":"27.4.1"` and ships assets only. [SHARE]
- Version 30.2.0 lists `sys_ux_lib_component` and `sys_ux_lib_asset` in `FORCE_UPDATE_TABLES`. It does not list `sys_ux_lib_source_script` there.
- The test deploy with version 30.2.0 wrote assets only. It wrote no `sys_ux_lib_source_script` row. [TEST]

So the asset-only set exists by version 27.4.1 at the latest. The exact version is not known. [UNSURE]

A custom component needs no experience, page, route or screen record. [SHARE]
The toolbox row makes it show in every UI Builder page. [SHARE]

The instance dev435256 has three more tables in the same family. [PDI]
They are `sys_ux_lib_component_prop`, `sys_ux_lib_component_endpoint` and `sys_ux_lib_presource`.
No custom component file in the sources ships a row of these tables. [SHARE] [GH]
The CLI source of version 24.0.1 does not name them among the tables that it writes. [NPM]
Section 12.8.14 gives their fields and sample rows.

### 12.8.2 sys_app

| Field | CLICK | TUI | DRAWER | Evidence |
|---|---|---|---|---|
| `sys_app.scope` | `x_827743_clickab_0` | `x_758728_tui` | `x_363288_uib_drawr` | [SHARE] |
| `sys_app.js_level` | `es_latest` | `helsinki_es5` | `es_latest` | [SHARE] |
| `sys_app.ide_created` | `GAC` | not set | not set | [SHARE] |
| `sys_app.source` | the scope name | not noted | not noted | [SHARE] |

### 12.8.3 sys_ux_lib_component (UX Component Definition)

One row exists for each custom element tag. [PDI]
The instance dev435256 has 1879 rows in 535 scopes. [PDI]
The table has no `name` or `label` field. The display value is the tag. [SHARE]

| Field | Type | What it holds | CLICK value | Evidence |
|---|---|---|---|---|
| `tag` | string(255), mandatory | The custom element tag | `x-827743-clickable-wrapper` | [PDI] [SHARE] |
| `sys_name` | string | Same as the tag | `x-827743-clickable-wrapper` | [SHARE] |
| `source_script_name` | string(255) | Name of the code bundle | `clickable-wrapper-component` | [PDI] [SHARE] |
| `source_script` | reference to `sys_ux_lib_source_script` | Reference to the code row | empty | [PDI] [SHARE] |
| `required_translation_keys` | string(8000) | Message keys that the component uses | `[]` | [PDI] [SHARE] |
| `deprecated` | boolean, default `false` | Marks an old component | `false` | [PDI] [SHARE] |
| `inner_components` | glide_list of `sys_ux_lib_component` | Components used inside | empty | [PDI] [SHARE] |
| `default_children` | reference to `sys_ux_children` | Default child slot configuration | empty | [PDI] [SHARE] |
| `default_layout` | reference to `sys_ux_children_layout` | Default layout | empty | [PDI] [SHARE] |
| `overrides` | choice: `layout_only`, `children_and_layout` | Lets page elements override the child configuration | empty | [PDI] [SHARE] |
| `required_sys_props` | string(8000) | System properties that the component uses, one on each line | empty | [PDI] [SHARE] |
| `required_user_prefs` | string(8000) | User preferences that the component uses, one on each line | empty | [PDI] [SHARE] |
| `suspend_on_view_change` | boolean, default `false` | Not explained | not in the file | [PDI] |
| `sys_update_name` | string | `sys_ux_lib_component_<sys_id>` | `sys_ux_lib_component_810bc40ac0bda1bf22f1b9a6beb7a985` | [SHARE] |

The component finds its code by name. [SHARE]
`sys_ux_lib_component.source_script_name` equals `sys_ux_lib_source_script.name`. [SHARE]
On the instance, 1833 rows use `source_script_name` and only 62 use the `source_script` reference. [PDI]
DRAWER still sets `source_script_name = uib-drawer` although it ships no source script row. [SHARE]
The test deploy shows the same pattern. [TEST]
Its row has `source_script_name` = `uibm-hello` and an empty `source_script`. No source script row exists. [TEST]

DRAWER adds two fields that the older files lack: `iconLabel = list-outline` and `specialized = true`. [SHARE]
The dictionary dump of dev435256 does not list these two fields. [PDI]
What `specialized` does is not sure. [UNSURE]

### 12.8.4 sys_ux_lib_source_script (UX Source Code), older set

The instance dev435256 has 27 rows. [PDI]

| Field | Type | What it holds | CLICK value | Evidence |
|---|---|---|---|---|
| `name` | string(255), mandatory | Name of the bundle | `clickable-wrapper-component` | [PDI] [SHARE] |
| `type` | string(40), mandatory, default `script` | `script` (script body), `link` (script link), `attachment` (attached script) | `script` | [PDI] [SHARE] |
| `engine` | integer, mandatory, default `6` | `6` = Pre-Paris, `18` = Paris and Beyond | `18` | [PDI] [SHARE] |
| `script` | script_plain | The compiled bundle | `var __TECTONIC__clickable_wrapper_component=function(e){...}` | [PDI] [SHARE] |
| `inner_components` | glide_list of `sys_ux_lib_component` | Components that the bundle uses | empty | [PDI] [SHARE] |
| `externals` | string(8000) | External libraries | empty | [PDI] [SHARE] |
| `script_link` | url | URL of the script when `type = link` | empty | [PDI] [SHARE] |
| `config_option` | string(40) | Not explained | empty | [PDI] [SHARE] |

Facts about the bundle: [SHARE]

- The bundle is one webpack file. webpack is a tool that joins JavaScript modules into one file.
- The global name is `__TECTONIC__` plus the bundle name with each `-` changed to `_`.
- Platform libraries are not in the bundle. The bundle reads them from globals, such as `__TECTONIC__$servicenow_ui_core` and `__TECTONIC__$servicenow_ui_renderer_snabbdom`.
- TUI also reads `__TECTONIC__$servicenow_now_alert`, `..._now_input`, `..._now_loader`, `..._now_modal` and `..._ui_effect_http`.

TUI has `engine = 6`. CLICK and QuizNow have `engine = 18`. [SHARE] [GH]
The system property `glide.uxf.nxui_engine_version` is `18` on the instance. [PDI]

`inner_components` holds 5 `sys_id` values in TUI and 3 in QuizNow. [SHARE] [GH]
The QuizNow manifest lists 3 `innerComponents`. The counts match. [GH]
The values are likely the `sys_ux_lib_component` rows of those components. [UNSURE]

`externals` on stock rows holds one library on each line, such as `moment-2.29.1` and `cuid-2.1.8`. [PDI]
The form is the library name, a hyphen and the version. [PDI]

The TUI `script` field holds 3,661,458 characters. [SHARE]

### 12.8.5 sys_ux_lib_asset and sys_ux_lib_component_m2m_asset, newer set

`sys_ux_lib_asset` (UX Asset) has 19,971 rows on the instance. [PDI]

| Field | Type | What it holds | DRAWER code asset | Evidence |
|---|---|---|---|---|
| `name` | string(400), mandatory | Asset name | `uib-drawer/index` | [PDI] [SHARE] |
| `mime_type` | string(127), default `text/plain` | MIME type | `application/javascript` | [PDI] [SHARE] |
| `category` | string(40), mandatory, default `primary` | `primary`, `source_map`, `test_driver`, `library`, `stylesheet`, `font`, `image`, `managed_service_worker`, `component` | `component` | [PDI] [SHARE] |
| `es_module` | boolean, default `false` | `true` when the content is an ES module | `true` | [PDI] [SHARE] |
| `bundled_asset` | boolean | Not explained | `false` | [PDI] [SHARE] |
| `is_attachment` | boolean | `true` when the content is an attachment | `false` | [PDI] [SHARE] |
| `engine` | not in the dictionary dump of dev435256 | Engine version | `21` | [SHARE] [PDI] |
| `checksum` | string(256) | Checksum of the content | `6ca83f2c55831a182e571ac4a9d58f5a` | [PDI] [SHARE] |
| `content_meta` | string(8000) | JSON from static analysis of the content | see below | [PDI] [SHARE] |
| `content` | string(8000) | The code | see below | [PDI] [SHARE] |
| `dependencies` | glide_list of `sys_ux_lib_asset` | Other assets that this one needs | not set | [PDI] |
| `device_type` | choice: `desktop`, `mobile`, `tablet` | Device type; empty means desktop | not set | [PDI] |
| `config_option` | string(40) | Not explained | not set | [PDI] |
| `sys_policy` | string | Protection policy | `read` | [SHARE] |

An ES module is a JavaScript file that uses `import` and `export` statements.

The DRAWER `content_meta`: [SHARE]

```json
{"tectonicVersion":"27.4.1","imports":[{"kind":"import-statement","path":"/uxasset/externals/@servicenow/ui-core/index.jsdbx"},{"kind":"import-statement","path":"/uxasset/externals/@servicenow/ui-renderer-snabbdom/index.jsdbx"}],"exports":[]}
```

The DRAWER `content` starts like this and has 7140 characters. [SHARE]

```js
import*as e from"/uxasset/externals/@servicenow/ui-core/index.jsdbx";
import*as t from"/uxasset/externals/@servicenow/ui-renderer-snabbdom/index.jsdbx";
/*__ESM_BODY_START__*/ ...
```

So the newer code imports platform libraries from `/uxasset/externals/<npm name>/index.jsdbx`. [SHARE]

DRAWER ships a second asset: the source map. [SHARE]

| Field | Source map value |
|---|---|
| `name` | `uib-drawer/index.min.js.map` |
| `mime_type` | `application/json` |
| `category` | `source_map` |
| `es_module` | `false` |
| `content_meta` | `{"tectonicVersion":"27.4.1","imports":[],"exports":[]}` |

Other asset names in the sources: `loop91-totp-client-component/index` and `@snc/photobooth-uic-camera/index.min.js.map`. [GH]
The photobooth source map has `"tectonicVersion":"26.4.0"`. [GH]

`sys_ux_lib_component_m2m_asset` (UX Component Assets) joins a component to its code asset. [SHARE]

| Field | Type | DRAWER value | Evidence |
|---|---|---|---|
| `component` | reference to `sys_ux_lib_component` | `c63cfe44572f659374a0d69b3dc44499` | [PDI] [SHARE] |
| `asset` | reference to `sys_ux_lib_asset` | `3cee89130df738d2f21ee2b7e133d83d` (the code asset) | [PDI] [SHARE] |
| `sys_policy` | string | `read` | [SHARE] |

Only the code asset has a join row. The source map has none. [SHARE]
The test deploy with version 30.2.0 shows the same. [TEST]
The instance dev435256 has 4096 rows in `sys_ux_lib_component_m2m_asset`. [PDI]

Not every `sys_ux_lib_asset` row belongs to a custom component. [GH]
One GitLab repository has six asset rows with no `sys_ux_lib_component` row. [GH]
They are the build output of a React UI page. A UI page is a record in the table `sys_ui_page`.
Their names have the form `<scope>/<page>/main.js` and `<scope>/<page>/main.js.map`. [GH]
A `sn_glider_source_artifact` row links them to the page. [GH]

### 12.8.6 sys_ux_lib_component_attr (Component Attribute)

One row exists for each property. [SHARE] [GH]
The parent table is `var_dictionary`. So each row carries the full field list of a dictionary entry. [PDI] [SHARE]
The table adds one own field, `model`. [PDI]

| Field | CLICK | DRAWER (`isOpen`) | TUI | QuizNow |
|---|---|---|---|---|
| `element` | `disabled` | `isOpen` | `theme` | `choices` |
| `column_label` | `disabled` | `isOpen` | `Theme` | not noted |
| `label` | `Disabled` | `Is Open` | `Theme` | `Choices` |
| `internal_type` | `boolean` | `boolean` | `string` | `string` |
| `default_value` | `false` | `false` | `default` | not noted |
| `model` | `810bc40a...` (the component) | `c63cfe44...` | `afd00dca...` | the component |
| `model_id` | same `sys_id` | absent | same `sys_id` | not noted |
| `name` | `var__m_sys_ux_lib_component_attr_810bc40ac0bda1bf22f1b9a6beb7a985` | same pattern | same pattern | same pattern |
| `order` | `100` | `NaN` | `100` | not noted |
| `mandatory`, `read_only` | `false`, `false` | `false`, `false` | `false` | not noted |

The first three value columns come from Share update sets. The last comes from a GitHub repository. [SHARE] [GH]

`name` is always `var__m_sys_ux_lib_component_attr_<component sys_id>`. [SHARE] [PDI]
The name works as one variable model for each component. [SHARE]
Rows on the instance follow the same pattern, for example `element = xAxisTitle` with `internal_type = string`. [PDI]

DRAWER writes `order = NaN` on all 7 attributes. [SHARE]
DRAWER also sets `array_denormalized = false`. [SHARE]

A choice property is `internal_type = string` in this table. [SHARE]
The choices live only in `sys_ux_macroponent.props`. [SHARE]
The CLI code of version 24.0.1 has a simple rule for this field. [NPM]
`internal_type` is `boolean` when `fieldType` is `"boolean"`. For every other `fieldType` it is `string`. [NPM]
The same code sets `max_length` to 255. [NPM]
The QuizNow property `choices` has `fieldType` `json` in the manifest and `internal_type = string` here. [GH]

The older sets also ship one field label for each attribute. [SHARE]
The update name is `sys_documentation_var__m_sys_ux_lib_component_attr_<component sys_id>_<element>_en`. [SHARE]
The `<record_update>` of that payload has no `table` attribute. It wraps the row twice. [SHARE]

```xml
<record_update>
  <sys_documentation element="disabled" label="Disabled" language="en" table="var__m_sys_ux_lib_component_attr_810b…">
    <sys_documentation action="INSERT_OR_UPDATE">
      <element>disabled</element>
      …
      <plural>Disabled</plural>
      …
```

DRAWER ships no `sys_documentation` row. [SHARE]

### 12.8.7 sys_ux_lib_component_slot (Component Slot)

Only DRAWER ships this table. It has three rows. [SHARE]

| Field | What it holds | DRAWER values |
|---|---|---|
| `host` | The component | `c63cfe44572f659374a0d69b3dc44499` |
| `name` | Slot name | `header`, `content`, `footer` |

CLICK has one slot and no slot row. It declares the slot only in the macroponent. [SHARE]
The instance dev435256 has no table with this name. The Table API answers "Invalid table sys_ux_lib_component_slot". [PDI]
So this table does not exist on every release. No source states the release. [UNSURE]

The DRAWER file was committed on dev435256 on 2026-11-28 (test UIBT-105). [TEST]

- The preview gave 3 errors, one for each slot row: "Could not find a table sys_ux_lib_component_slot this update requires". The only action was "Skip remote update".
- After the three skips, 17 of 20 rows committed. The slot rows were not created.
- The component works. UI Builder 30.1.12 shows the slots `header`, `content` and `footer` in the content tree, and the run time fills all three.
- So UI Builder 30.1.12 reads slots from `sys_ux_macroponent.root_component_definition.availableSlots`. It needs no slot rows.
- The tables with this name prefix on the instance are `sys_ux_lib_component`, `sys_ux_lib_component_attr`, `sys_ux_lib_component_prop`, `sys_ux_lib_component_action`, `sys_ux_lib_component_endpoint` and `sys_ux_lib_component_m2m_asset`.
- A component built with a current CLI cannot be installed on this instance as a clean update set. Each slot row needs a skip.
- Test UIBT-155 confirmed this from the other side. [TEST] The update set file of CLI 30.2.0 holds the slot rows (2 for 2 slots). The deploy of the same version leaves them out: the table is in the `FILTER_RECORDS` list of the bundle. [NPM]

### 12.8.8 sys_ux_event and sys_ux_lib_component_action

`sys_ux_event` (UX Event) holds the event that UI Builder uses. [SHARE]

| Field | CLICK | DRAWER | QuizNow |
|---|---|---|---|
| `event_name` | `CLICKABLE_WRAPPER#CLICKED` | `DRAWER_OPENED` | `CHOICE_SELECTED` |
| `label` | `Clicked` | `Drawer opened` | `Choice Selected` |
| `sys_name` | `Clicked` | not noted | not noted |
| `description` | `Dispatched when the contents of the card are clicked` | not noted | `Will send the choice the player selected for the question` |
| `props` | `[ { "valueType": "string" } ]` | `[{"valueType":"string"}]` | see below |
| `interfaces` | `[]` | `[]` | `[]` |
| `required_translations` | `[ ]` | not noted | not noted |
| `schema_version` | `1.0.0` | `1.0.0` | not noted |
| `explicit_api_name` | empty | not noted | not noted |

The first two value columns come from Share. The last comes from GitHub. [SHARE] [GH]
DRAWER has a second event, `DRAWER_CLOSED`, with the same shape. [SHARE]

The QuizNow `props` value shows how a payload field lands in the record. [GH]

```json
[ { "description": "sys_id of the Quiz Question Choice record", "label": "Id", "name": "choiceId", "valueType": "string" } ]
```

CLICK and DRAWER write `props` as one object with only `valueType`. Their events carry no payload. [SHARE]

Event names are free text. The scope does not prefix `sys_ux_event.event_name`. [SHARE]
The CLI makes one `sys_ux_event` row for each event name. [NPM]
Its warning text is "We only generate a single sys_ux_event record per event name". [NPM]
The CLI prints it when two components of one project declare the same action. [NPM]

A page refers to the event by an API name with a scope prefix. [GH]
The Menu Builder page uses the keys `x_759224_menu_bu_0.JSON_IMPORTED`, `x_759224_menu_bu_0.TREE_UPDATED` and `x_759224_menu_bu_0.MENU_UPDATED`. [GH]
So the form is `<scope>.<event_name>`. Chapter 4 covers event mappings.
The prefix `x_759224_menu_bu_0` is the scope of the page application. [GH]
The component manifest in the sources has `scopeName` `x_759224_menu_bu_1`. [GH]
The sources do not explain the difference. The `sys_ux_event` rows of that component are not in the sources. [UNSURE]

`sys_ux_lib_component_action` (Component Action) is in the older sets only. [SHARE] [GH]

| Field | Type | What it holds | CLICK value | Evidence |
|---|---|---|---|---|
| `name` | string(255), mandatory | Action name | `CLICKABLE_WRAPPER#CLICKED` | [PDI] [SHARE] |
| `publisher` | reference to `sys_ux_lib_component`, mandatory | The component that sends the action | `810bc40ac0bda1bf22f1b9a6beb7a985` | [PDI] [SHARE] |
| `description` | translated_text | Description | `Dispatched when the contents of the card are clicked` | [PDI] [SHARE] |

So one action appears twice in the older set. [SHARE]
It is a component action that the tag owns. It is also a UX event that UI Builder uses. [SHARE]
The macroponent links to the `sys_ux_event` row, not to the component action. [SHARE]
DRAWER ships no component action. TUI has no events and ships neither table. [SHARE]
The instance has only 10 rows in `sys_ux_lib_component_action`, all from ServiceNow workspaces. [PDI]

### 12.8.9 sys_ux_macroponent: the UI Builder wrapper

Each custom component gets one macroponent. [SHARE]
A macroponent is a record in `sys_ux_macroponent` that describes one unit of user interface. Chapter 4 covers the table.
The wrapper has an empty composition and a `root_component`. [SHARE]

| Field | What it holds | CLICK value | Evidence |
|---|---|---|---|
| `name` | The label from `uiBuilder.label` | `Clickable Wrapper (Yansa Labs)` | [SHARE] [GH] |
| `category` | From `uiBuilder.category` | `primitives` | [SHARE] [GH] |
| `schema_version` | Schema version | `1.0.0` | [SHARE] |
| `root_component` | Reference to the `sys_ux_lib_component` row | `810bc40ac0bda1bf22f1b9a6beb7a985` | [SHARE] |
| `root_component_config` | JSON: passes each property to the element | `{"disabled":"@context/disabled"}` | [SHARE] |
| `root_component_definition` | JSON: the slots | `{"availableSlots":["content"]}` | [SHARE] |
| `props` | JSON list: the properties for the configuration panel | see below | [SHARE] |
| `dispatched_events` | Comma-separated `sys_id` values of `sys_ux_event` rows | `675b7001ad45b9a70f49deed524518a5` | [SHARE] |
| `associated_types` | Comma-separated `sys_id` values of `sys_ux_macroponent_type` rows | `d8899a0473000010f7353c78caf6a750,c1251a89db4c1010793ddf6b5e96199c` | [SHARE] [PDI] |
| `composition` | Empty list | `[ ]` | [SHARE] |
| `layout` | Empty object | `{}` | [SHARE] |
| `required_translations` | Empty list | `[ ]` | [SHARE] |

![The `sys_ux_macroponent` form of "UIBM Hello". Category is Primitive. "Root element definition" holds `x-906694-uibm-hello`.](../images/req-ch12-03.jpg)

These fields are empty in CLICK: `bundles`, `component_dependencies`, `data`, `description`, `extends`, `extension_point`, `handled_events`, `interactions`, `interfaces`, `internal_event_mappings`, `macroponent_dependencies`, `output_prop_mapping`, `state_properties`, `da_relay_models`, `ext_controller_dep`. [SHARE]

The CLICK `props` value: [SHARE]

```json
[ { "defaultValue": false, "fieldType": "boolean", "label": "Disabled", "mandatory": false,
    "name": "disabled", "readOnly": false, "valueType": "string" } ]
```

The DRAWER values, as the CLI wrote them: [SHARE]

```
name = Drawer     category = primitives
props = [{"name":"isOpen","label":"Is Open","fieldType":"boolean","defaultValue":false,
          "description":"Whether the drawer is initially open","valueType":"string"},
         {"name":"position","label":"Position","fieldType":"choice","readOnly":false,
          "typeMetadata":{"choices":[{"label":"Right","value":"right"},{"label":"Left","value":"left"}],
                          "schema":{"type":"string","enum":["right","left"]}},
          "defaultValue":"right","description":"Position of the drawer","valueType":"string"},
         {"name":"width","label":"Width","fieldType":"string","defaultValue":"500px",
          "description":"Width of the drawer (CSS value)","selectable":false,"valueType":"string"}, ...]
root_component_config = {"isOpen":"@context/isOpen","position":"@context/position","width":"@context/width",
          "height":"@context/height","showHeader":"@context/showHeader","showFooter":"@context/showFooter",
          "closeOnBackdropClick":"@context/closeOnBackdropClick"}
root_component_definition = {"availableSlots":["header","content","footer"]}
dispatched_events = 6d7b66431e984a31bf85e6ac4fea5ca1,2497ce12db5727d358e3839af04bc143
composition = []     layout = {}
```

The QuizNow values: [GH]

```
name = QuizNow Component     category = primitives
root_component_config = {"mode":"@context/mode","question":"@context/question","choices":"@context/choices",
          "timeLimit":"@context/timeLimit","timeElapsed":"@context/timeElapsed",
          "choiceSelected":"@context/choiceSelected","questionOver":"@context/questionOver",
          "showScoreBoard":"@context/showScoreBoard"}
root_component_definition = {"availableSlots":[]}
associated_types = d8899a0473000010f7353c78caf6a750,c1251a89db4c1010793ddf6b5e96199c
dispatched_events = 7e65d18932136a2fbaba60b07e96e053
```

TUI differs in three ways. [SHARE]

- `category = component`, not `primitives`.
- `root_component_definition` is absent, because TUI has no slots.
- `dispatched_events` is absent, because TUI has no events.

TUI has a choice property with a variant: `"typeMetadata":{"variant":"dropdown","choices":[{"label":"Default","value":"default"}, …]}`. [SHARE]

Keys of one object in `sys_ux_macroponent.props` for a custom component: [SHARE] [GH]

| Key | What it holds | Values seen |
|---|---|---|
| `name` | Property name | `disabled`, `isOpen`, `mode` |
| `label` | Label | `Disabled`, `Is Open` |
| `fieldType` | Editor type | `boolean`, `string`, `choice`, `json`, `number` |
| `defaultValue` | Default value | `false`, `"right"`, `"500px"` |
| `description` | Help text | `Position of the drawer` |
| `mandatory` | Mandatory flag | `false` |
| `readOnly` | Read-only flag | `false` |
| `selectable` | Not explained | `false` |
| `typeMetadata` | `choices`, `schema`, `variant` | see above |
| `valueType` | Always `"string"` in every file | `"string"` |

`valueType` is `"string"` for every property, also for `fieldType` `boolean`, `number` and `json`. [SHARE] [GH]
The manifests do not have `valueType`. The deploy adds it. [GH]

`@context/<name>` in `root_component_config` is a binding to a property of the macroponent. Chapter 4 covers the binding forms.
The three Share files and QuizNow all have the same two `associated_types` values. [SHARE] [GH]
Section 12.5.3 names them: the types `core` and `landing-page`. [PDI]

### 12.8.10 sys_uib_toolbox_component (Builder Component)

This row puts the component into the UI Builder toolbox. [SHARE]
The toolbox is the list of components that an author can add to a page.

| Field | Type | CLICK value | Evidence |
|---|---|---|---|
| `label` | translated_field, mandatory | `Clickable Wrapper (Yansa Labs)` | [PDI] [SHARE] |
| `macroponent` | reference to `sys_ux_macroponent` | `65bc727f51747010480aae5d0b3aeb38` | [PDI] [SHARE] |
| `description` | translated_text | `A wrapper that emits an onClick event` | [PDI] [SHARE] |
| `icon` | string, mandatory | `document-outline` | [PDI] [SHARE] |
| `image_icon` | reference to `db_image` | empty | [PDI] [SHARE] |
| `order` | integer, default `0` | `0` | [PDI] [SHARE] |
| `internal_component` | boolean, default `false` | `false` | [PDI] [SHARE] |
| `component_config` | json | `{}` | [PDI] [SHARE] |
| `external_configuration_sources` | string | `[]` | [PDI] [SHARE] |
| `config_layout` | json | empty | [PDI] [SHARE] |
| `group` | reference to `sys_uib_toolbox_group` | empty | [PDI] [SHARE] |
| `group_category` | translated_text | empty | [PDI] [SHARE] |
| `group_icon` | string | empty | [PDI] [SHARE] |
| `scripted_config_policy` | script | empty | [PDI] [SHARE] |
| `required_translations` | json_translations | not noted | [PDI] |

QuizNow has the same shape: `label = QuizNow Component`, `icon = document-outline`, `order = 0`. [GH]

DRAWER has no `icon`. It sets `image_icon` to the `sys_id` of a `db_image` row. [SHARE]
The dictionary marks `icon` as mandatory, but the CLI file leaves it out. [PDI] [SHARE]

```
db_image   name = sn_tile_icon/x-363288-uib-drawer.svg   category = tectonic   format = svg   active = true
           image = d18b7ba9ed53ee6af4a1857f8922aec7 (sys_attachment)   size_bytes = 398
sys_attachment   file_name = sn_tile_icon/x-363288-uib-drawer.svg   table_name = ZZ_YYdb_image
                 content_type = image/svg+xml   compressed = true   (same <record_update> as the db_image)
sys_attachment_doc   data = H4sIAAAA...   (gzip, base64)   position = 0   length = 356
```

The image name has the form `sn_tile_icon/<tag>.svg`. [SHARE] Test UIBT-155 saw the same form on dev435256. [TEST]

**The manifest keys of the toolbox row (test UIBT-155).** [TEST]

| `uiBuilder` key | Field |
|---|---|
| `internalComponent` | `sys_uib_toolbox_component.internal_component` |
| `configLayout.layout` | `sys_uib_toolbox_component.config_layout`, as JSON text |
| `externalConfigurationSources` | `sys_uib_toolbox_component.external_configuration_sources`, as JSON text |
| `externalConfigSources` | nothing. The schema has this name, but the record code does not read it. |
| `scriptedConfigPolicy` | `sys_uib_toolbox_component.scripted_config_policy` = the text of the `.js` file |
| `component_config` | `sys_uib_toolbox_component.component_config`, default `{}` |
| `searchFacets` | one `sys_uib_search_facet_item_m2m_element` row for each name, with `target_id` = the toolbox row |

- `configLayout` hides every property that it does not list. With three listed properties, the panel showed 3 of 21.
- UI Builder shows each external source as a link under the Configure tab.
- The computed `search_facet_item` ids match no `sys_uib_search_facet_item` row on dev435256. So the facet rows point at nothing there.

### 12.8.11 From now-ui.json to records

The QuizNow repository has the manifest and the deployed records side by side. [GH]
This table joins the two. Test UIBT-155 checked every row with CLI 30.2.0 (section 12.5.8). [TEST]

| `now-ui.json` key | Record field | Evidence |
|---|---|---|
| `scopeName` | `sys_app.scope`; `sys_scope` of every record | [GH] [SHARE] |
| `components` key (the tag) | `sys_ux_lib_component.tag` | [GH] |
| `innerComponents` | `sys_ux_lib_component.inner_components`: a list of md5 sys_ids, one for each tag (CLI 30.2.0). The older reading was `sys_ux_lib_source_script.inner_components`. | [GH] [TEST] |
| `uiBuilder.label` | `sys_ux_macroponent.name`, `sys_uib_toolbox_component.label` | [GH] |
| `uiBuilder.description` | `sys_uib_toolbox_component.description` | [SHARE] [NPM] |
| `uiBuilder.icon` | `sys_uib_toolbox_component.icon` | [GH] [NPM] |
| `uiBuilder.tileIcon` | `db_image` row and `sys_uib_toolbox_component.image_icon` | [SHARE] [NPM] |
| `uiBuilder.category` | `sys_ux_macroponent.category`; the instance keeps only a known choice value | [GH] [TEST] |
| `uiBuilder.associatedTypes` | `sys_ux_macroponent.associated_types` | [GH] [PDI] |
| `properties[]` | One object in `sys_ux_macroponent.props` (plus `valueType`) | [GH] |
| `properties[].name` | `sys_ux_lib_component_attr.element`; one `@context/<name>` entry in `root_component_config` | [GH] |
| `properties[].label` | `sys_ux_lib_component_attr.label` | [GH] |
| `properties[].required` | `mandatory` in `sys_ux_macroponent.props` and `sys_ux_lib_component_attr.mandatory` | [SHARE] [TEST] |
| `actions[].name` | `sys_ux_event.event_name`; `sys_ux_lib_component_action.name` (older set; CLI 30.2.0 wrote no such row) | [GH] [TEST] |
| `actions[].label` | `sys_ux_event.label` | [GH] |
| `actions[].description` | `sys_ux_event.description`; `sys_ux_lib_component_action.description` | [GH] |
| `actions[].payload[]` | One object in `sys_ux_event.props` (plus `valueType`) | [GH] [NPM] |
| (all actions) | `sys_ux_macroponent.dispatched_events`, from CLI version 24 | [GH] [NPM] |
| `properties[].fieldType` | `sys_ux_lib_component_attr.internal_type`: `boolean` or `string` | [NPM] |
| `slots[]` | The deploy of 30.2.0 writes `root_component_definition.availableSlots` only (test UIBT-155). `generate-update-set` also puts `sys_ux_lib_component_slot` rows in the file. The DRAWER file, a CLI build of 2025, has both (test UIBT-105). | [NPM] [TEST] |
| `properties[].readOnly` | `readOnly` in `sys_ux_macroponent.props`; `sys_ux_lib_component_attr.read_only` | [TEST] |
| `requiredSysProps`, `glideUserPreferences`, `requiredTranslationKeys`, `suspendOnViewChange` | `sys_ux_lib_component.required_sys_props`, `.required_user_prefs`, `.required_translation_keys`, `.suspend_on_view_change` | [TEST] |
| `uiBuilder.internalComponent`, `configLayout`, `externalConfigurationSources`, `scriptedConfigPolicy` | the fields of `sys_uib_toolbox_component` of the same names (section 12.8.10) | [TEST] |
| `id` (component level) | `sys_ux_lib_component.sys_id`, as written. Never use it. | [TEST] |

The CLI package confirms the main rows for version 24.0.1 (section 12.7.9). [NPM]
The md5 rule in section 12.8.13 gives the `sys_id` of the main records.

### 12.8.12 Update set envelope facts

`sys_update_xml.type` labels for these records: [SHARE]

| Table | `sys_update_xml.type` |
|---|---|
| `sys_ux_lib_component` | `UX Component Definition` |
| `sys_ux_lib_source_script` | `UX Source Code` |
| `sys_ux_lib_asset` | `UX Asset` |
| `sys_ux_lib_component_m2m_asset` | `UX Component Assets` |
| `sys_ux_lib_component_attr` | `Component Attribute` |
| `sys_ux_lib_component_slot` | `Component Slot` |
| `sys_ux_lib_component_action` | `Component Action` |
| `sys_ux_event` | `UX Event` |
| `sys_ux_macroponent` | `UX Macroponent Definition` |
| `sys_uib_toolbox_component` | `Builder Component` |
| `sys_documentation` | `Field Label` |
| `sys_app` | `Custom Application` |

An export from an instance and a CLI file differ. [SHARE]

| Point | Instance export (CLICK, TUI) | CLI file (DRAWER) |
|---|---|---|
| `sys_remote_update_set.description` | written by a person | `Automatically created by the CLI` |
| `sys_update_xml.sys_created_by` | a person | `CLI` |
| Root `<unload>` | has `unload_date` | no `unload_date` |
| `<record_update>` | has a `table` attribute | no `table` attribute, except on `sys_app` |
| `sys_update_xml.action` | present | absent |
| Record fields | all fields, with `sys_created_on` and `sys_package` | only the fields that the CLI sets |
| JSON style | pretty-printed; empty list as `[ ]` | minified; empty list as `[]` |

Both JSON styles are in real files. [SHARE]
This project did not import the files, so it has no load test for them.

The instance export adds one more element for translatable records. [SHARE]

```xml
<sys_translated_text action="delete_multiple" query="documentkey=<sys_id>"/>
```

This element is on `sys_ux_event`, `sys_uib_toolbox_component` and `sys_ux_lib_component_action`. [SHARE]

The record order in the CLI file is: app, assets, component, attributes, slots, events, macroponent, toolbox, asset join, image. [SHARE]

The records inside the DRAWER file have `sys_created_by` = `tectonic`. [SHARE]
That is the value that the CLI code puts in its payload (section 12.7.1). [NPM]

### 12.8.13 Record ids: the md5 rule

The CLI computes the `sys_id` of each record that it writes. [NPM]
md5 is a hash function. It turns a text into 32 hexadecimal characters.
The CLI hashes the fixed text `tectonic-mvp:` plus some parts. [NPM]
The code is in `@servicenow/cli-metadata-transform` of version 24.0.1. [NPM]

| Record | Text that the CLI hashes | Evidence |
|---|---|---|
| `sys_ux_lib_component` | `tectonic-mvp:component:<tag>` | [NPM] [SHARE] |
| `sys_ux_macroponent` | `tectonic-mvp:<tag>:macroponent` | [NPM] [SHARE] |
| `sys_ux_event` | `tectonic-mvp:<tag>:event:<event name>` | [NPM] [SHARE] [GH] |

This revision checked the rule against real files. The check ran `md5` on the texts on a local computer.

| File | Record | Text | md5 result | Same as the `sys_id` in the file |
|---|---|---|---|---|
| CLICK | component | `tectonic-mvp:component:x-827743-clickable-wrapper` | `810bc40ac0bda1bf22f1b9a6beb7a985` | Yes [SHARE] |
| CLICK | macroponent | `tectonic-mvp:x-827743-clickable-wrapper:macroponent` | `65bc727f51747010480aae5d0b3aeb38` | Yes [SHARE] |
| CLICK | event | `tectonic-mvp:x-827743-clickable-wrapper:event:CLICKABLE_WRAPPER#CLICKED` | `675b7001ad45b9a70f49deed524518a5` | Yes [SHARE] |
| DRAWER | component | `tectonic-mvp:component:x-363288-uib-drawer` | `c63cfe44572f659374a0d69b3dc44499` | Yes [SHARE] |
| DRAWER | macroponent | `tectonic-mvp:x-363288-uib-drawer:macroponent` | `2a9c8d4b9389534fb650fbd30beea33d` | Yes [SHARE] |
| DRAWER | event | `tectonic-mvp:x-363288-uib-drawer:event:DRAWER_OPENED` | `6d7b66431e984a31bf85e6ac4fea5ca1` | Yes [SHARE] |
| DRAWER | event | `tectonic-mvp:x-363288-uib-drawer:event:DRAWER_CLOSED` | `2497ce12db5727d358e3839af04bc143` | Yes [SHARE] |
| QuizNow | event | `tectonic-mvp:snc-quiznow-game:event:CHOICE_SELECTED` | `7e65d18932136a2fbaba60b07e96e053` | Yes [GH] |

So the rule holds for files from 2023 and from 2025. [SHARE]
DRAWER comes from CLI version 27.4.1. So that version uses the same rule as 24.0.1. [SHARE] [NPM]
The test deploy with version 30.2.0 also follows the rule. [TEST]
The component, the macroponent and the event got the md5 values for the tag `x-906694-uibm-hello`. [TEST]
Section 12.17.4 shows the three values.

The rule has four results. [NPM]

- A second deploy of the same tag addresses the same rows. That is why a redeploy is an upsert.
- One tag gets the same `sys_id` values on every instance.
- A page can refer to the macroponent by a `sys_id` that is known before any deploy.
- Two projects with the same tag collide on one instance, also from different scopes.

The test proved the first result with two deploys (section 12.7.14). [TEST]

The rule has limits in this book. [UNSURE]

- The notes give the text only for these three records. The texts for the other tables are not known.
- The test shows only that the other ids are stable. The attribute, toolbox, asset and join rows kept their ids on a second deploy. [TEST]
- The stock `now-button` row on dev435256 does not fit the component rule. Its `sys_id` is `a92afd29e4d430f1f2b58b31b57b02c0`. [PDI]
- The rule gives `a14085200555bbe64977085cea97a8fb` for `tectonic-mvp:component:now-button`. So stock rows get their ids in another way.
- The payload of 24.0.1 sets `sys_created_by` and `sys_updated_by` to `tectonic`. [NPM]
- On the test deploy with 30.2.0, every row has `sys_created_by` = `admin`, the login user. [TEST]
- The `sys_app` row does not follow the rule. The app creator gives it a normal instance `sys_id`. [TEST]

### 12.8.14 Three more tables of the component family

These tables hold data about components. The CLI of version 24.0.1 does not write them. [NPM] [PDI]
All rows on dev435256 belong to ServiceNow scopes. [PDI]

**`sys_ux_lib_component_prop` (Component Property).** 47 rows in 7 scopes. [PDI]
37 of the rows are in the scope `sn_agent_workspace` (Agent Workspace). [PDI]

| Field | Type | What it holds | Sample | Evidence |
|---|---|---|---|---|
| `host` | reference to `sys_ux_lib_component`, mandatory | "Component which hosts this Property" | `ff891030a5513bda4e7a49764cc1ec20` | [PDI] |
| `name` | string(255), mandatory | Property name | `@751979ff6730001075e8ebc172415a6d/selectedContent` | [PDI] |
| `description` | translated_text | Description | `recieve user preferences` (spelling as on the instance) | [PDI] |

**`sys_ux_lib_component_endpoint` (UX Component Endpoint Definition).** 67 rows in 15 scopes. [PDI]
A row declares one server endpoint that a component calls. [PDI]

| Field | Type | What it holds | Sample | Evidence |
|---|---|---|---|---|
| `component` | reference to `sys_ux_lib_component`, mandatory | The component that the endpoint belongs to | `sn-multi-record-associator` | [PDI] |
| `endpoint_name` | string(80), mandatory | Name | `MRA Related List Edit` | [PDI] |
| `path` | string(2048), mandatory | Path | `/api/now/related_list_edit/create` | [PDI] |
| `http_method` | string(40), default `GET` | `GET`, `PATCH`, `POST`, `PUT`, `DELETE` | `POST` | [PDI] |
| `type` | choice, mandatory | `processor`, `rest`, `graphql` | `rest` | [PDI] |

**`sys_ux_lib_presource` (UX Component Prefetched Resource).** 33 rows in 8 scopes. [PDI]
A row holds one GraphQL query that a component wants loaded early (section 12.4.8). [PDI]

| Field | Type | What it holds | Sample | Evidence |
|---|---|---|---|---|
| `component` | reference to `sys_ux_lib_component`, mandatory | The component | `sn-workspace-header` | [PDI] |
| `key` | string(255), mandatory | "Key used by Component implementation, for resource registration" | `wsUserData`, `snWorkspaceLogo`, `openFrameConfig` | [PDI] |
| `graphql_query` | string(8000) | The query | `query { GlideDomain_Query { user { preferences(name: ["workspace.notif…` | [PDI] |

The older registry `sys_ux_lib_component_action` (section 12.8.8) is the fourth table of this kind. [PDI]
Its 10 rows are in two scopes: 9 in `sn_agent_workspace` and 1 in `sn_rec_list_menu_c`. [PDI]
One sample is the action `WORKSPACE_NAV_SELECTED`, with the publisher `sn-workspace-nav`. [PDI]

So `sys_ux_lib_component_prop` and `sys_ux_lib_component_action` are a registry from the Agent Workspace time. [PDI]
A custom component from the current CLI needs none of the three tables in this section. [NPM] [SHARE]
One forum post of 2026 does not fit this statement. Its deploy tried to create `sys_ux_lib_component_prop` rows, and the instance refused the create (section 12.7.13). [COMM] We do not know the CLI version or the release of that post. [UNSURE]
Chapter 7 covers shipped components.

## 12.9 How properties and events show in UI Builder

### 12.9.1 The component in the toolbox

After a deploy, the author opens UI Builder and adds a component. [VID QjUk1HnZwp4 22:02]
The author searches for the label from `uiBuilder.label`. [VID LJRnEvM7JFM 14:10]
The custom component is in the same library as the shipped components. [VID svsT5rco43Q 7:19]
The TUI author says to load UI Builder "in any desired scope" and search the toolbox. [SHARE]

The test on dev435256 showed the toolbox entry of the component `uibm-hello`. [TEST]
In Add content, a search for "UIBM" gave one result, "UIBM Hello". [TEST]
The result is under the filter group "Others (1)". [TEST]
The tile shows a puzzle-piece icon, not the `document-outline` icon of `sys_uib_toolbox_component.icon`. [TEST]

![The test component in the Add content search of UI Builder.](../images/15-custom-component-uib-toolbox.jpg)

A new component may not show at once. Speakers name three fixes. [VID kiT_9OGvX5A 12:26] [VID LJRnEvM7JFM 16:44]

1. Refresh UI Builder fully.
2. In UI Builder, open the menu, then Developer, then "Clear UI Builder cache".
3. Clear the browser cache, or test in a private window.

### 12.9.2 Properties

![The configuration panel of a component in UI Builder. The properties of a custom component show in the same panel.](../images/05-component-configure-panel.jpg)

Each object in `sys_ux_macroponent.props` shows as one field in the configuration panel. [SHARE]
The `label` is the label in the panel. [GH]
The `fieldType` gives the type of the field. [SHARE]
A `choice` property carries its choices in `typeMetadata.choices`. [SHARE]

The test showed both properties of `uibm-hello` on the Configure tab. [TEST]
The string property is a text field, "Label". The boolean property is a check box, "Emphasized". [TEST]
Both fields held the values of the hand-made node (section 12.7.15). [TEST]

![The Configure tab of UI Builder with the two properties of the test component.](../images/14-custom-component-uib-config.jpg)

The instance holds a property in three places. [SHARE]

| Place | Purpose |
|---|---|
| One object in `sys_ux_macroponent.props` | The field in the configuration panel |
| One entry `"<name>":"@context/<name>"` in `sys_ux_macroponent.root_component_config` | Passes the value to the element |
| One `sys_ux_lib_component_attr` row | The attribute of the element |

In the source, the same property is in two places: `createCustomElement` and `now-ui.json`. [GH]

An author can bind a page parameter to any property of a custom component. [VID xEb6-E0Xk1w 55:18]
The page can also bind client state or data resource output, as for any component. Chapter 5 covers bindings.

### 12.9.3 Events

![Path of an event from the component code to a page event handler.](../diagrams/ch12-event-path.svg)

The path has four steps. [GH]

1. The component sends an action that no handler inside it stops.
2. `now-ui.json` declares the action under `components.<tag>.actions`. The component has a `uiBuilder` block.
3. The deploy makes a `sys_ux_event` row. The field `sys_ux_macroponent.dispatched_events` must hold its `sys_id`.
4. UI Builder shows the event on the component. The author binds a handler to it.

The object passed to `dispatch` is the event payload. [GH]

In old CLI versions, step 3 needed manual work. [VID fyBVjuAY1wo 2:28]
In Quebec, the CLI did not make the records for events at all. [VID fyBVjuAY1wo 2:28]
The developer made a `sys_ux_event` row by hand in the scope of the component. [VID fyBVjuAY1wo 2:28]
Then the developer added it to **Dispatched events** on the `sys_ux_macroponent` record. [VID fyBVjuAY1wo 2:28]

The Menu Builder README (Vancouver time) describes a smaller manual step. [GH]
The event records exist after the deploy. The developer opens the macroponent record.
The developer adds "Tree updated", "Menu updated" and "JSON imported" to the **Dispatched events** field and saves. [GH]
One later video still names this step after the first deploy. [VID kiT_9OGvX5A 9:11]

A speaker says that the Vancouver CLI deploys events correctly. [VID PdfKkQXckoU 22:30]
The CLI package agrees. [NPM]
From version 24, the code fills `dispatched_events` from the `actions` list of `now-ui.json`. [NPM]
The 24.0.0 README says that the actions "will automatically appear in the component events panel of UI Builder". [NPM]
The DRAWER file, written by the CLI, has `dispatched_events` filled. [SHARE]
So the manual step belongs to CLI versions below 24. A developer still checks the field after the first deploy.
The test with version 30.2.0 needed no manual step. [TEST]
The Events tab listed the event by its label, "UIBM Hello clicked", with "Add handler". [TEST]

![The Events tab of the custom component "UIBM Hello 1". It lists the event "UIBM Hello clicked" with "Add handler".](../images/req-ch12-02.jpg)

**The API name of a custom component event on a page.** A hand-made page of 2026-11-28 mapped the event of the CLICK component to a client script. [TEST] The mapping that worked has this form:

```json
{
  "sourceEventApiName": "x_827743_clickab_0.CLICKABLE_WRAPPER#CLICKED",
  "sourceEventSysId": "675b7001ad45b9a70f49deed524518a5",
  "sourceEventDefinition": { "id": "675b7001ad45b9a70f49deed524518a5" }
}
```

- The API name is the scope name, a dot, and `sys_ux_event.event_name`.
- `sourceEventSysId` and `sourceEventDefinition.id` hold the sys_id of the `sys_ux_event` row.
- Two clicks changed "Clicks: 0" to "Clicks: 2". The Events tab showed "Clicked" with "Execute - Client script".
- The block shows only the three keys named above. The other mapping keys are as in chapter 4, section 4.5.1.

Two Share components were committed and run on that day. [TEST] CLICK is a build of 2023 with the older script model (`sys_ux_lib_source_script`, `engine` 18). It loads and runs with no flag and no warning. Its toolbox icon `document-outline` is not shown; the picker shows a generic icon. DRAWER is a CLI build of 2025 (`sys_ux_lib_asset`, `engine` 21). Its icon, an `image_icon` with a `db_image` row, shows.

### 12.9.4 Slots

Each name in `root_component_definition.availableSlots` is a place where an author can put other components. [SHARE]
CLICK has one slot, `content`. DRAWER has three: `header`, `content`, `footer`. [SHARE]
Both components were committed on dev435256 on 2026-11-28. [TEST] UI Builder 30.1.12 shows the slot of CLICK and the three slots of DRAWER in the content tree. The run time fills them. One rule came out of the test page: a parent node with named slots must have no `overrides.layout`. With it, every slot stayed empty (chapter 4, section 4.17, rule 134). [TEST] Test UIBS-40 then placed children into both components by clicks in UI Builder. The builder wrote `overrides.composition` only, with `slot:"<name>"` on each child, and no `overrides.layout`. At runtime each child was a direct child of the component and sat in its slot. So the builder follows the same rule (chapter 7, section 7.3.4). [TEST]

One Share file has a real slot bug. [SHARE]
The record declares the slot `content`. The live code renders `<slot name="content">`.
An older orphan code row in the same file renders `<slot name="contents">`.
This mismatch is a good negative test case. [SHARE]

### 12.9.5 Other places

A custom component can sit on a legacy workspace landing page or sidebar. [VID M1lsoidXHzw 11:15]
In the Quebec release, a custom component was the way to repeat content. [VID ak2cGXClaJ0 21:18]

## 12.10 Styling with theme hooks

### 12.10.1 Styles of the element

The `styles` key takes the compiled SCSS of the component. [GH]
The styles are local to the element because of the shadow DOM. [VID hQB6HalLx0M 22:18]
The `styles` key must point at the imported SCSS identifier. [VID hQB6HalLx0M 22:18]

`:host` selects the custom element itself. [GH]

```scss
@import '@servicenow/sass-kit/host';

:host {
	display: block;
}

.card {
	padding: $now-global-space--md;
	font-size: $now-global-font-size--lg;
	box-shadow: $now-global-drop-shadow--md;
	max-width: now-fn-px2rem(480px);
	background-color: RGB($now-color--background-primary);
	border: 1px solid RGB($now-color--divider-secondary);
	@include now-mx-rtl-property(margin-left, auto);
}
```

The parts of this example all come from the sample projects. The combination is ours. [GH]

| Item | Kind | Examples | Evidence |
|---|---|---|---|
| `@import '@servicenow/sass-kit/host';` | Import | Gives the variables, functions and mixins | [GH] |
| `$now-global-space--*` | Static SCSS variable | `--sm`, `--md`, `--lg`, `--xxl` | [GH] |
| `$now-global-font-size--*` | Static SCSS variable | `--lg` | [GH] |
| `$now-global-drop-shadow--*` | Static SCSS variable | `--md` | [GH] |
| `now-fn-px2rem()` | Function | `now-fn-px2rem(480px)` | [GH] |
| `now-mx-rtl-property()` | Mixin | `@include now-mx-rtl-property(margin-left, auto);` | [GH] |
| `$now-color--*` | Theme hook as SCSS variable | `$now-color--background-primary`, `$now-color--divider-secondary` | [GH] |
| `now-m-block-end--lg`, `now-m-inline--xs` | Utility classes for spacing | used in `className` | [GH] |

### 12.10.2 Theme hooks

A theme hook is a named design value of the Now Design System, such as a color. [GH]
Chapter 11 covers hooks, their names and the theme records.
This section gives only what a component author needs.

One hook has three spellings. [GH]

| Spelling | Example |
|---|---|
| id | `now-color--primary-1` |
| CSS custom property | `--now-color--primary-1` |
| SCSS variable | `$now-color--primary-1` |

A color hook holds an RGB triplet such as `255,255,255`, not a hex code. [GH]
So the component wraps the value: `RGB($now-color--background-primary)`. [GH]
The triplet lets CSS apply an alpha value: `rgba(var(--now-…), alpha)`. [GH]

Static hooks have no CSS custom property. A theme cannot change them. [GH]
The newest hook data in the sources has 34 static hooks, all named `now-global-*`. [GH]
They cover font sizes, spacing, layers, border radius, opacity, drop shadows and line height. [GH]

### 12.10.3 Own hooks of a component

A component can define its own CSS custom properties. DRAWER uses the tag as the prefix. [SHARE]

```css
var(--x-363288-uib-drawer-background,var(--now-color_background--primary,255,255,255))
```

This value reads the component hook first. It falls back to a platform hook, then to white. [SHARE]
An extended theme can add theme variables for custom components to use. [VID 3KDrbJK25FA 17:27]

### 12.10.4 Styling shipped components inside

A custom component can hold a shipped component such as `now-dropdown`. [VID kiT_9OGvX5A 35:23]
In one video, SCSS in the parent did not style the inner button of `now-dropdown`. [VID kiT_9OGvX5A 41:58]
The speaker suspects the shadow DOM of the inner component. [VID kiT_9OGvX5A 41:58]

The same video shows one SCSS rule. [VID kiT_9OGvX5A 43:35]
`&.is-disabled` selects the same element when it has the class. A nested `.is-disabled` selects a descendant.

The local server may not show the instance theme. [VID kiT_9OGvX5A 26:20]
A community tool previews a component under each instance theme. [VID ih39JwwYzdM 1:36]
That tool proxies two kinds of path to the instance: UX assets and `/api`. [VID ih39JwwYzdM 1:36]

## 12.11 Third-party libraries

The build tool can bundle any JavaScript library. [VID CdFnaYehZPQ 41:54]
The limits are the licence of the library and how well it works with web components and the shadow DOM. [VID CdFnaYehZPQ 41:54]

### 12.11.1 Examples in the sources

| Component | Library | How | Evidence |
|---|---|---|---|
| TUI Image Editor | TUI image editor | All in one `sys_ux_lib_source_script.script` of 3,661,458 characters | [SHARE] |
| ui-framework-react-wrapper | React 17.0.2, `react-dom`, Tailwind CSS, `chart.js`, `react-chartjs-2` | React renders into a `div` inside the shadow root | [GH] |
| loop91 UI components | Google Maps embed, YouTube modal, QR code, copy button, TOTP, camera | Six components in one application | [GH] |
| Search sample | lodash `debounce` | Imported function | [VID CdFnaYehZPQ 35:55] |

Stock rows show a second way: the field `sys_ux_lib_source_script.externals`. [PDI]
It holds one library on each line, such as `moment-2.29.1` and `cuid-2.1.8`. [PDI]
No custom component in the sources sets this field. [SHARE]

One speaker got a question about the libraries Shoelace and Lit. [VID K1cJ5m9NsFg 6:57]
The answer was that a developer can use them through a CLI component. The answer was not exact. [UNSURE]
One speaker calls React components inside a custom component "technically possible". [VID CdFnaYehZPQ 43:36]

### 12.11.2 React inside a component

The React wrapper project shows the pattern. [GH]

```js
import { createCustomElement, actionTypes } from '@servicenow/ui-core';
import snabbdom from '@servicenow/ui-renderer-snabbdom';
import styles from './styles.scss';
import tailwindStyles from './../tailwind-generated.scss';
import ReactDOM from 'react-dom';
import React from 'react';
import retargetEvents from 'react-shadow-dom-retarget-events';
import {ReactBridge} from './ReactBridge';
import { ReactErrorBoundary } from './ReactErrorBoundary';

const { COMPONENT_BOOTSTRAPPED, COMPONENT_PROPERTY_CHANGED } = actionTypes;
const REACT_QUERY_SELECTOR = 'react-root-generated'

const renderReact = (host, properties, dispatch) => {
	const container = host.shadowRoot.querySelector(`#${REACT_QUERY_SELECTOR}`);
	if (!container) return;
	const genericDispatch = (eventName, payload) => {
		dispatch(eventName, payload);
	}
	ReactDOM.render(
		React.createElement(
			ReactErrorBoundary,
			null,
			React.createElement(ReactBridge, { ...properties, dispatch: genericDispatch })
		),
		container
	)
};

createCustomElement('x-513106-ui-framework-react-wrapper', {
	renderer: {type: snabbdom},
	view: () => null,
	styles: `
		${tailwindStyles}
		${styles}
		:host {
			display: block;
			width: 100%;
			height: 100%;
		}
	`,
	properties: {
		name: { default: 'Jan'}
	},
	events: {},
	actionHandlers: {
		[COMPONENT_BOOTSTRAPPED]: {
			effect({ host, properties, dispatch }) {
				const container = document.createElement('div');
				container.id = REACT_QUERY_SELECTOR;
				host.shadowRoot.appendChild(container);
				setTimeout(() => {
					renderReact(host, properties, dispatch);
					retargetEvents(host.shadowRoot);
				}, 50);
			}
		},
		[COMPONENT_PROPERTY_CHANGED]: {
			effect({ host, properties, dispatch }) {
				renderReact(host, properties, dispatch);
			}
		}
	}
});
```

The pattern has five points. [GH]

- The view returns `null`. The framework renders nothing.
- On `COMPONENT_BOOTSTRAPPED`, the code adds a `div` to `host.shadowRoot` and renders React into it.
- On `COMPONENT_PROPERTY_CHANGED`, the code renders React again with the new properties.
- The React code gets `dispatch` as a property. So React can send events to UI Builder.
- `react-shadow-dom-retarget-events` makes React events work inside the shadow root.

The author's tool is the npm package `ui-framework-react-wrapper-tool`. [VID FBCBxWtZKjI 0:01]
After a deploy, the author clears the UI Builder cache and reloads the page. [VID FBCBxWtZKjI 0:01]
A vendor video claims that a whole React application can be one web component in the UI Builder picker. It shows no build detail. [VID qeXMvFL72eE 0:00]

### 12.11.3 Shipped components as dependencies

A custom component can use shipped components such as the `now-card` family. [VID 6MbgVMrB8vo 12:12]
The developer imports each one, for example `import '@servicenow/now-button';`. [GH]
Some shipped components are on npm for this purpose. [VID xEb6-E0Xk1w 24:58]

Components that authors made in UI Builder cannot go inside a custom component. [VID 06CGO3sGKBI 21:54]
A custom component also cannot take every data shape. `now-dropdown` cannot take "a table and a field". [VID qVzkxmm22x0 28:17]
Its `items` property is a list of objects with the keys `id` and `label`. [VID qVzkxmm22x0 28:17]
The keys are not `value` and `label`. [VID qVzkxmm22x0 28:17]
Its `selectedItems` property is a list of ids. It also has the properties `icon` and `placeholder`. [VID qVzkxmm22x0 28:17]

Some shipped components take other components as templates. [VID lM-swfp8pN8 6:57]
The Kanban board refers to sub-components such as `sn-vtb-card` by name. A developer can supply other template components. [VID lM-swfp8pN8 6:57]

A community guide describes a newer setup. That guide is not from ServiceNow. [GH]
The public npm packages for `@servicenow/now-*` can be older than the components on an instance. [GH]
The guide declares such a package in `package.json` under `optionalDependencies` with the version `"instance"`. [GH]

```json
{
  "optionalDependencies": {
    "@servicenow/now-button": "instance"
  }
}
```

The same guide imports the framework through local files that read from `@servicenow/ui-mega`. [GH]

```js
// src/runtime/ui-core.js
import {servicenowUiCore} from '@servicenow/ui-mega';
export const {createCustomElement} = servicenowUiCore;

// src/runtime/snabbdom.js
import {servicenowUiRendererSnabbdom} from '@servicenow/ui-mega';
export const {createElement} = servicenowUiRendererSnabbdom;
export default servicenowUiRendererSnabbdom.default || servicenowUiRendererSnabbdom;
```

The guide then deploys with `snc ui-component deploy --fa`. [GH]
The flag is the option `--fetch-assets-from-instance`, short form `--fa` (section 12.7.10). [NPM] [TEST]
The CLI package of version 30.2.0 has the option on `develop`, `deploy` and `generate-update-set`. [NPM]
So the option is real. The rest of the setup has no ServiceNow source in this book. [UNSURE]

### 12.11.4 Other ways to host custom code

Two videos show ways that do not use the framework. [VID 94NunUG9KyE 3:12] [VID MFEQ_QMAzFA 0:20]

- An iframe component on a workspace page.
- A React single-file build in a system property, served by a Scripted REST resource. A module opens it by URL.

The second way has no theming and no UX routing. [VID MFEQ_QMAzFA 0:20]

## 12.12 Moving a component between instances

The source code is the real deliverable. [VID 6MbgVMrB8vo 8:00]
A developer who takes over a component runs `git clone` and then `npm i`. [VID 6MbgVMrB8vo 8:00]

There are two ways to move a component.

**Deploy from source.** The developer changes the prefix for the target instance. [VID aq5Ww9NPXEc 29:15]
The places to change are:

- `now-ui.json`: the component key and `scopeName`. [VID aq5Ww9NPXEc 29:15]
- `package.json`: the name, in two places. [VID aq5Ww9NPXEc 29:15]
- `src/<name>/index.js`: the tag in `createCustomElement`. [VID aq5Ww9NPXEc 29:15]
- `example/element.js`: the tag in the test page. [VID 6MbgVMrB8vo 43:37]

Source code with another company's prefix cannot deploy as it is. [VID aq5Ww9NPXEc 22:11]

A deploy from source gives the same `sys_id` values on every instance, because of the md5 rule (section 12.8.13). [NPM]
So a page that uses the component can move between instances that each got the component by a deploy.

**Move the compiled records.** The compiled component moves as an update set. [VID aq5Ww9NPXEc 22:11]
The CLI command for this is `generate-update-set` (section 12.7.10). [NPM]
It writes `.now-cli/sys_remote_update_set_<id>.xml` and changes nothing on an instance. [NPM]
With `--offline`, the command does not connect to an instance at all. [NPM]
Loading such an update set does not need the scope name to match the instance. [VID PdfKkQXckoU 22:30]
The Menu Builder ships one in its GitHub Releases. [GH]
The loop91 project ships update set XML files in its Releases. [GH]
The administrator imports the file with "Retrieved Update Sets", previews it and commits it. [SHARE] [GH]
After the commit, the components show in the component search. [VID ARmEdC5sf7U 0:49]

The deploy test points to one more possible way. [TEST]
A deploy leaves its records in a `Default` update set of the component application (section 12.7.14). [TEST]
An administrator could export that set and import it on another instance. This project did not test that move. [UNSURE]

The TUI author gives a different recipe. [SHARE]
The administrator makes a new scoped application on the target instance.
Then the administrator replaces the application `sys_id` and the scope name in the XML before the import.
The tag `x-758728-tui` inside the bundle stays the same. [SHARE]
Whether the platform checks the tag prefix is not sure. [UNSURE]

One speaker describes a full sharing model. [VID aq5Ww9NPXEc 6:37]
The source is in a repository. The compiled component is an update set in Releases.
The page that uses the component moves through source control. Each repository has one scope.

## 12.13 Limits

| # | Limit | Evidence |
|---|---|---|
| 1 | A component cannot be built or edited in the instance. | [VID 3okLSoPIqho 0:00] |
| 2 | The source cannot come back out of the instance. | [VID 6MbgVMrB8vo 8:00] [VID 57kbG-dRxJ4 35:29] |
| 3 | A component has client code only. | [VID dPYGhL41I7s 2:04] |
| 4 | The scope must start with the vendor prefix of the instance for a deploy. | [VID aq5Ww9NPXEc 22:11] |
| 5 | The scope name has at most 18 characters with the prefix. | [VID 6MbgVMrB8vo 23:28] [NPM] [DOC] |
| 6 | A tag needs a hyphen and cannot start with a digit. | [VID 57kbG-dRxJ4 4:52] [PDI] |
| 7 | A 2020 speaker said: "A scope can contain only one top-level component." This is wrong for CLI 30.2.0. Test UIBT-155 deployed two components from one project into one scope. They share one bundle asset. | [VID 57kbG-dRxJ4 17:53] [TEST] |
| 8 | Old CLI versions need a certain Node.js version: 12, 14 or 16. The template of 30.2.0 says 22. Node 26 worked with 30.2.0 in the test. | section 12.7.12 [TEST] |
| 9 | Old CLI versions were tied to one platform release. | [VID ydtlrsFjwBA 6:06] |
| 10 | The local server does not run UI Builder data resources. | [VID aq5Ww9NPXEc 24:16] |
| 11 | UI Builder components cannot go inside a custom component. | [VID 06CGO3sGKBI 21:54] |
| 12 | Outside SCSS does not reach into a shipped component's shadow DOM. | [VID kiT_9OGvX5A 41:58] |
| 13 | The manifest is separate from the code. A mismatch shows only at run time. | [GH] [VID aq5Ww9NPXEc 29:15] |
| 14 | `createGraphQLEffect` was internal only in 2020. | [VID 6MbgVMrB8vo 30:31] |
| 15 | A change to the component reaches every page that uses it. | [VID QjHOqdHRybk 56:18] |
| 16 | Some shipped workspaces use custom components that are not in the toolbox. | [VID 9cmCOxE2gaY 12:14] |
| 17 | `deploy --force` deletes every `sys_ux_macroponent` row of the scope that is not in the build. Pages of that scope are lost. A test deleted a live page variant this way, with no warning. | [NPM] [TEST] (sections 12.7.9 and 12.7.16) |
| 18 | A deploy has no rollback. The CLI logs a failed record and goes on. | [NPM] |
| 19 | The tool makes no update set call. The instance records the deploy in a `Default` update set of the new application. A move by file uses `generate-update-set`. A move with the `Default` set is not tested. | [NPM] [TEST] |
| 20 | The `sys_id` of a component comes from its tag. Two projects with one tag in two scopes do not overwrite rows: the inserts of the second deploy fail with 403. But the second bundle takes over the tag at run time through one new `sys_ux_lib_component_m2m_asset` row. The run still prints "Finished deploying!". Never reuse a tag across scopes (section 12.7.19). | [NPM] [TEST] |
| 21 | The CLI makes one `sys_ux_event` row for each event name in a project. When two components define one name, the last definition wins (test UIBT-155). | [NPM] [TEST] |
| 22 | The current CLI rejects the `now-cli.json` of old projects. | [NPM] (section 12.6) |
| 23 | The CLI of 24.0.1 accepts only seven `associatedTypes` names. It drops other names with no message. | [NPM] |
| 24 | The current CLI expects the program `snc`. `now-cli login` no longer logs in. | [NPM] (section 12.7.4) |
| 25 | The CLI collects usage metrics unless the developer turns them off. | [NPM] |
| 26 | The role `ui_builder_admin` alone is not enough for a deploy. It passes the ACLs of the component tables, but it cannot make a scope, filter `sys_app` by `sys_app.scope` or read the company code property. The filter fails on a query ACL rule. [PDI] The test used impersonation, not a real login. Three other roles pass the app creator call (section 12.7.17). With two read rules the role can deploy into an existing scope (section 12.7.19). But in a scope that `admin` made, the run prints "Finished deploying!" and writes empty `sys_ux_lib_component_attr` rows. The field ACLs of `var_dictionary.*` and `sys_dictionary.*` drop the values (test UIBT-156). | [TEST] (sections 12.7.16 and 12.7.19) |
| 27 | The manifest key `id` sets the `sys_id` of the component as written, also a text that is not 32 hex characters. Never use it. | [TEST] (section 12.5.8) |
| 28 | The key `externalConfigSources` of the schema writes nothing. A plain-string action writes nothing. An array `defaultValue` breaks the build. | [TEST] (section 12.5.8) |
| 29 | The deploy of 30.2.0 writes no `sys_ux_lib_component_slot` row, and no `sys_ux_lib_component_prop` row. | [TEST] [NPM] (section 12.5.8, test UIBW-12) |

Limit 7 has a second reading in the sources. [GH] Test UIBT-155 confirms it. [TEST]
The sample project `now-experience-component-examples` lists several component keys under one `scopeName`. [GH]
The loop91 application holds six components. [GH]
So one scope can hold more than one registered component in practice.

Speakers named these plans at the time. They are not facts about any release. [VID 06CGO3sGKBI 21:54]

- IntelliSense, TypeScript and webpack 5 for the CLI.
- "Fetch from instance", so that custom components can use more instance components.
- Component development inside the ServiceNow SDK.

The package of version 30.2.0 has two options with related names. [NPM]
They are `--type-check` and `--fetch-assets-from-instance` (section 12.7.7). [NPM]
Whether they deliver these plans is not sure. [UNSURE]

One speaker saw the title "Component Builder" in UI Builder. [VID Q2WfNusHfm4 1:41]
The speaker guessed that authors would write components in the platform. That is a guess, not a fact. [UNSURE]
A practitioner's blog reports that the component builder no longer makes a wrapper row in `sys_cb_metadata` for each component, since early 2026. [COMM] ([blog](https://myuibcorner.com/2026/02/12/ui-builder-dock-for-servicenow-v1-0-17/)) Chapter 8, section 8.7.3, has the detail.
Chapter 8 covers the Component Builder.

## 12.14 Debugging

| Tool | Use | Evidence |
|---|---|---|
| Browser Elements tab | Search the page tree for the tag with the scope prefix | [VID 6MbgVMrB8vo 36:50] |
| "Next Experience Developer Tools" (Chrome extension) | Inspect components | [VID QZaDPqlX6mw 56:30] |
| Inspector "State" pane | Shows the internal state of a component | [VID LQ55UUudd24 13:24] |
| Inspector | Shows the state and action handlers of a custom component | [VID eB1Kr7kp1_4 27:10] |
| Inspector "Logs" tab | Mainly useful for local component development | [VID LQ55UUudd24 24:44] |
| `console.log` in a handler | Seen in the events demo | [GH] |

Two community tools exist. They are not ServiceNow products. [VID ih39JwwYzdM 1:36]

- "Next UI Storybook" replaces the develop step with `pnpm storybook`. It has tabs for properties, dispatched actions and the instance connection.
- "Next UI MCP" gives written guidance to AI agents that work on component projects.

## 12.15 What this means for a transpiler

A transpiler in this book is a prompt that makes a model write UI Builder records as update set XML.
This section lists what the evidence allows.

**A transpiler cannot write the code of a component.** The code is a compiled bundle. [SHARE]
A build tool makes the bundle from the source. [VID V-wu7gaAzuc 24:38]
This book treats the bundle as an input, not as output.

**A transpiler can write the wrapper records.** These records are plain data. [SHARE]

| # | Case | Records to write | Check |
|---|---|---|---|
| C1 | Wrap an existing element as a toolbox component | `sys_ux_macroponent` (`root_component`, `root_component_config`, `props`, `composition = []`, `layout = {}`) and `sys_uib_toolbox_component` | The component shows in the UI Builder toolbox |
| C2 | A property of each `fieldType` (`boolean`, `string`, `choice`) | `sys_ux_macroponent.props`, `sys_ux_lib_component_attr`, `@context/<name>` | The property shows in the configuration panel |
| C3 | A component event | `sys_ux_event` and `sys_ux_macroponent.dispatched_events` | The event shows in the Events tab |
| C4 | Component slots | `root_component_definition.availableSlots` (and `sys_ux_lib_component_slot` where the table exists) | The drop zones show |

These four cases come from the Share notes. [SHARE]

**Rules for the records**, from the files:

- Set `category` to `primitives`. One real file uses `component`. [SHARE]
- Set `associated_types` to `d8899a0473000010f7353c78caf6a750,c1251a89db4c1010793ddf6b5e96199c`. [SHARE] [PDI]
- These two `sys_id` values are the Global rows `global.core` and `global.landing-page` on dev435256. [PDI]
- Do not treat every `sys_ux_lib_asset` row as a component asset. Some belong to a UI page. [GH]
- Write a page event mapping key as `<scope>.<event_name>`. Which scope goes there needs a test. [GH] [UNSURE]
- Write `valueType` as `"string"` on every property and every event payload field. [SHARE] [GH]
- Write one `@context/<name>` entry for each property. [SHARE]
- Keep the slot names in the record equal to the slot names in the code. [SHARE]
- Do not write `sys_ux_lib_component_slot` on an instance that lacks the table. [PDI] On UI Builder 30.1.12 the row gives a preview error whose only answer is "Skip remote update". `availableSlots` alone is enough there (test UIBT-105). [TEST]
- Name each attribute row `var__m_sys_ux_lib_component_attr_<component sys_id>`. [SHARE] [PDI]
- Set `sys_ux_lib_component_attr.internal_type` to `boolean` for a boolean property and to `string` for every other property. [NPM]
- Write one `sys_ux_event` row for each event name. [NPM]

**Rules for ids.** The md5 rule lets a transpiler predict ids (section 12.8.13). [NPM] [SHARE]

- For a component that the CLI deploys, compute the `sys_id` values with the rule. Do not make random ones.
- The component is `md5("tectonic-mvp:component:<tag>")`.
- The macroponent is `md5("tectonic-mvp:<tag>:macroponent")`.
- An event is `md5("tectonic-mvp:<tag>:event:<event name>")`.
- A page that the transpiler writes can then refer to the component before the developer deploys it.
- When the transpiler writes the wrapper records itself, the same ids keep a later CLI deploy from making a second set.

The last point is a deduction from the rule. No test in this project proves it. [UNSURE]
The test proves a nearby fact only. A second CLI deploy updates the rows that the first CLI deploy made. [TEST]

**Rules for the tool.** [NPM]

- Never tell a user to run `deploy --force` in a scope that holds pages. The test proved the delete. [TEST]
- Give each component project a scope of its own, apart from the page application.
- For a move by file, tell the user to run `generate-update-set`. The tool itself makes no update set call.
- Tell the user that a deploy leaves its records in a `Default` update set of the component application. [TEST]
- Do not tell a user to add `--force` for a normal redeploy. A redeploy without it updates the records in place. [TEST]
- Do not tell a user that `ui_builder_admin` is enough for a deploy. The proven login is `admin` (section 12.7.16). [TEST]
- Write `actions[].name` in a manifest, not `actions[].action`.
- Write `uiBuilder.label` in every manifest. For CLI 24, also write `uiBuilder.icon` as a string.
- Use only `associatedTypes` names from the list in section 12.5.3.
- Keep `scopeName` at 18 characters or fewer.
- Never write the component key `id` in a manifest. It sets the `sys_id` as written (test UIBT-155). [TEST]
- Never reuse a component tag across scopes. The second deploy takes over the code of the first component (test UIBT-155). [TEST]
- Write `externalConfigurationSources`, not `externalConfigSources`. Write an array default as a JSON string. [TEST]
- After a deploy by a user without the role `admin`, check that the `sys_ux_lib_component_attr` rows are not empty (test UIBT-156). [TEST]

**A transpiler can write the manifest and the source.** `now-ui.json` and `index.js` are plain text. [GH] [NPM]
Section 12.5.7 gives the schema of the manifest. Section 12.4 gives the grammar of the source.
The build still needs the CLI. So this path gives a project folder, not records.
Section 12.17 shows one such project written by hand.

**Using a custom component on a page.** No source shows a special record for this. [SHARE]
The test confirmed it (section 12.7.15). [TEST]
A node needs `definition.id` = the `sys_ux_macroponent.sys_id` of the component and `"type":"MACROPONENT"`. [TEST]
Such a hand-made node rendered on a Global page, and UI Builder opened the page with no error. [TEST]
Chapter 4 covers how a page composition refers to a component.

## 12.16 Open questions

| # | Question | Why it matters |
|---|---|---|
| 1 | Which release moved the code from `sys_ux_lib_source_script` to `sys_ux_lib_asset`? | The record set depends on it. Version 30.2.0 writes assets only. [TEST] The first version that did so is still not known. |
| 2 | Which releases have the table `sys_ux_lib_component_slot`? | The instance dev435256 lacks it. A CLI build of 2025 writes it. A commit works after the slot rows are skipped (test UIBT-105). [TEST] The release that adds the table is not known. |
| 3 | What do `sys_ux_lib_component.specialized` and `iconLabel` do? | Only the CLI file has them. |
| 4 | What is the full list of `fieldType` and `uiBuilder.category` values? Which `associatedTypes` names does CLI 30.2.0 know? | PARTLY ANSWERED [TEST] by test UIBT-155. CLI 30.2.0 knows the same seven type names as 24.0.1. The tool and the instance accept any `fieldType` string, so no list comes from the CLI. The instance keeps only a known `category` choice value; section 12.5.8 lists them. |
| 5 | Which `now-ui.json` key marks a property as translatable? Does `slots[]` fill both the slot rows and `availableSlots`? | The slot part is ANSWERED [TEST] by test UIBT-155: the deploy fills `availableSlots` only; `generate-update-set` writes both. The key for translation is still open. [UNSURE] |
| 6 | Closed. A manifest uses `actions[].name`. CLI 24.0.1 rejects `action` in the strict check (section 12.5.5). | |
| 7 | What does `innerComponents` do at run time? | An empty list still worked. Test UIBT-155: it fills `sys_ux_lib_component.inner_components`, and a list with a missing package did not stop the render. [TEST] More is not known. [UNSURE] |
| 8 | What are the options of `createGraphQLEffect`? | No source shows it. |
| 9 | What are the other lifecycle actions and their payloads? | The sources show three names only. |
| 10 | Closed. The instance records the Table API writes of a deploy in `sys_update_xml`. The rows are in a `Default` update set of the new application (section 12.7.14). [TEST] | The tool makes no update set call (section 12.7.9). [NPM] |
| 11 | Closed in part. `--fa` is `--fetch-assets-from-instance` (section 12.7.10). The help text says it fetches "the assets of optional dependency packages" (test UIBT-155). [TEST] What it fetches in detail is still open. | |
| 12 | Does the platform check the tag prefix on import of an update set? | The TUI recipe leaves the tag as it is. |
| 13 | Closed. `required: true` gives `"mandatory": true` in `sys_ux_macroponent.props` and `mandatory` = true on the attribute row (test UIBT-155). [TEST] | |
| 14 | Which scope prefixes the API name of a component event on a page: the component scope or the page scope? | The Menu Builder page uses `x_759224_menu_bu_0`, but the manifest says `x_759224_menu_bu_1`. |
| 15 | Closed in part. Section 12.8.14 shows what `sys_ux_lib_component_prop`, `sys_ux_lib_component_endpoint` and `sys_ux_lib_presource` hold. Can a custom component use them? | CLI 24.0.1 does not write them. CLI 30.2.0 does not write them either: the name `sys_ux_lib_component_prop` is not in its bundle (test UIBW-12). [TEST] Test UIBT-155 traced the manifest keys of 30.2.0 to tables (section 12.5.8). [TEST] |
| 16 | Do the pretty-printed and the minified JSON styles both load? | This project has no import test for the Share files. |
| 17 | What is in the `snc` download, and how does `snc` hand the login to the npm package? | Nobody opened the program. The test shows only where `snc` keeps a profile and its password (section 12.7.4). [TEST] |
| 18 | Closed for one date. On 2026-11-27, `snc extension add --name ui-component` installed version 30.2.0. [TEST] | Whether `snc` takes `latest` or a pinned version is not known. |
| 19 | Does `now-cli` 30.2.0 work without `snc` when it gets `--loginHost`, `--username` and `--password`? | The message text says so. Nobody ran it. |
| 20 | Does the instance need the "CLI Metadata" Store application for the extension? | No document read here says so. |
| 21 | Closed. `sys_created_by` does not stay `tectonic`. After the test deploy with 30.2.0 it was `admin`, the login user. [TEST] | The payload of 24.0.1 sets `tectonic`. [NPM] |
| 22 | Closed. `--force` in 30.2.0 deletes and recreates rows, and it deletes other rows of the scope (section 12.7.15). [TEST] | It updates `sys_ux_lib_asset` and `sys_ux_lib_component` in place. [TEST] |
| 23 | Which role is the smallest one that can deploy? | Part answered. `admin` works. [TEST] `ui_builder_admin` is enough for the record writes only. It gets 403 on `/api/now/appcreator` and on a `sys_app` query by scope, and it cannot read the company code property (section 12.7.16). [TEST] The `sys_app` 403 is a query ACL failure on `sys_app.scope`, not a plain read failure. [PDI] A real `snc` deploy with that role fails at the `sys_app` read (section 12.7.18). [TEST] Round 6 showed the fix: two read rules, on `sys_app` and on `sys_app.scope`. With them the role can deploy into an existing scope, and no query ACL is needed (section 12.7.19). [TEST] Round 4 found three roles that pass the app creator call: `sn_g_app_creator.app_creator`, `sn_app_eng_studio.user` and `app_engine_admin` (section 12.7.17). [TEST] `delegated_developer` does not pass. [TEST] With such a role the user still gets 403 on the `sys_app` query by scope, and still cannot read the company code property. [TEST] Rounds 6 and 7 settled most of it. With two read rules on `sys_app`, a non-admin user can deploy into an existing scope. [TEST] The tool cannot create a new scope for that user. Round 9 found the cause: `POST /api/now/appcreator` answers 400 for a non-admin user in a REST session and 201 for the same user in a browser session. So the `snc` tool is not at fault, and an administrator must create the scope first (section 12.7.19). [TEST] Why the platform refuses the REST session is not known. [UNSURE] The tests of the other roles used impersonation, not a real `snc` login. Test UIBT-156: in a scope that `admin` made, the run ends with "Finished deploying!" but the `sys_ux_lib_component_attr` rows are empty (section 12.7.19). [TEST] |
| 24 | What is `POST /api/now/v1/ux-auto-deploy` for? | It is in the bundle of 30.2.0. |
| 25 | What text does the CLI hash for the ids of attribute, toolbox, asset and slot rows? | The notes give the rule for three record types only (section 12.8.13). The test shows that the other ids are stable across two deploys. [TEST] |
| 26 | Which Node.js and npm versions does 30.2.0 need? | The template says Node 22 or higher. Node v26.10.0 with npm 11.19.1 worked. [TEST] The lowest version that works is not known. |

The deploy test of `uibm-hello` closed questions 10, 18 and 21. [TEST]
It gave part of an answer to questions 1, 17, 23, 25 and 26. [TEST]
Round 2 closed question 22. Rounds 2 and 3 gave part of an answer to question 23. [TEST]
Rounds 5 to 9 answered the rest of question 23. [TEST] With `ui_builder_admin`, `snc_basic_auth_api_access` and two read rules on `sys_app`, a non-admin user can deploy into an existing scope.
The same user cannot create a scope with the tool, because the app creator refuses a non-admin user in a REST session. An administrator must create the scope first (section 12.7.19).
One part stays open: why the platform refuses the REST session. [UNSURE]
Test UIBT-155 closed question 13 and gave part of an answer to questions 4, 5, 7, 11 and 15. [TEST] Test UIBT-156 added a limit to the answer of question 23: in a scope that `admin` made, the role-only deploy writes empty attribute rows (section 12.7.19). [TEST] Sections 12.5.8, 12.7.14 to 12.7.19 and 12.17 give the results.

## 12.17 Worked example: the test project uibm-hello

**Status: the test ran on 2026-11-27.** [TEST]
The run used route A: `snc` 1.1.3 with the `ui-component` extension 30.2.0. [TEST]
It deployed the project two times to the instance dev435256, without `--force`. [TEST]
Round 2 ran a third deploy with `--force` and checked the component in UI Builder. [TEST]
Round 3 ran a fourth deploy with `--force` against a real page in the scope. [TEST]
A read-only check before the run found no `sys_app` row with the scope `x_906694_uibm_cc`. [PDI]
The same check found no `sys_ux_lib_component` row with a tag that starts with `x-906694`. [PDI]
After the run, the instance has the application and its records. [TEST]

Sections 12.7.14, 12.7.15 and 12.7.16 give the full results. This section keeps the plan and sets the results beside it.
The file `notes/instance/component-deploy-test.md` holds the test notes.
The logs are `tests/custom-component/deploy1.log` and `tests/custom-component/deploy2.log`.

### 12.17.1 Where it is and what it is for

The project is in the folder `tests/custom-component/` of this book's working files.

| Path | What it is |
|---|---|
| `tests/custom-component/README.md` | The run plan: three routes, the checks after the deploy |
| `tests/custom-component/uibm-hello/` | The component project |
| `tests/custom-component/uibm-hello/legacy-vancouver/` | Three files for the classic CLI 24.0.1 |

The project has one purpose: to show which records a deploy writes on dev435256.
The component itself is small. It shows a label, a button and a click count.

| Item | Value | Why |
|---|---|---|
| npm package name | `uibm-hello` | The name needs a `-`, starts with a letter and uses only `a-z`, `0-9`, `-`. [NPM] |
| Tag | `x-906694-uibm-hello` | The vendor prefix `906694` starts with a digit, so the tag starts with `x-`. [NPM] [PDI] |
| Scope | `x_906694_uibm_cc` | It has 16 characters. `x_906694_uibm_hello` has 19, which is over the limit of 18. [NPM] |
| Properties | `label` (string, default `Hello from UIBM`), `emphasized` (boolean, default `false`) | One of each `internal_type` |
| Event | `UIBM_HELLO#CLICKED` with the payload fields `label`, `emphasized`, `clickCount` | One event with a payload |
| Toolbox label | `UIBM Hello` | From `uiBuilder.label` |

The project uses a new scope on purpose.
An earlier test left pages in the scope `x_906694_uibm_a`.
`deploy --force` in that scope could delete those pages (section 12.7.9). [NPM]
The first deploy makes the new scope through `/api/now/appcreator`. [NPM]

### 12.17.2 The files

A person wrote each file by hand from a template in the npm packages. Nobody ran `project`. [NPM]
T30 below means the templates of `@servicenow/cli` 30.2.0. T24 means the templates of `@servicenow/generator-ui` 24.0.1.

| File | Template | Changes by hand |
|---|---|---|
| `package.json` | T30 | `"private": true`; `@servicenow/ui-core` fixed at 24.1.1 |
| `now-cli.json` | T30 | none |
| `now-ui.json` | T24 (the `uiBuilder` block with `icon`) | label, description, `properties`, `actions`, scope |
| `index.js` | T24 | a comment |
| `src/index.js` | T24 | a comment |
| `src/x-906694-uibm-hello/index.js` | T24 (same shape in T30) | view, state, properties, dispatch |
| `src/x-906694-uibm-hello/styles.scss` | T24 | three small rules |
| `src/x-906694-uibm-hello/__tests__/test.x-906694-uibm-hello.js` | T24 | none |
| `example/element.js` | T24 and T30 (same file) | a `label` attribute and one listener that logs the event |
| `.gitignore` | T24 | none |

The main files fit the current CLI (30.2.0).
The folder `legacy-vancouver/` holds a `package.json`, a `now-cli.json` and a `.builderrc` text for CLI 24.0.1.
The two CLI versions cannot share these three files (sections 12.3.1 and 12.6). [NPM]

The manifest, complete:

```json
{
	"components": {
		"x-906694-uibm-hello": {
			"innerComponents": [],
			"uiBuilder": {
				"associatedTypes": ["global.core", "global.landing-page"],
				"label": "UIBM Hello",
				"icon": "document-outline",
				"description": "Monograph test component: shows a label and a button, and sends UIBM_HELLO#CLICKED.",
				"category": "primitives"
			},
			"properties": [
				{
					"name": "label",
					"label": "Label",
					"description": "Text shown before the button.",
					"readOnly": false,
					"fieldType": "string",
					"required": false,
					"defaultValue": "Hello from UIBM",
					"typeMetadata": {}
				},
				{
					"name": "emphasized",
					"label": "Emphasized",
					"description": "When true, the label is shown in bold.",
					"readOnly": false,
					"fieldType": "boolean",
					"required": false,
					"defaultValue": false,
					"typeMetadata": {}
				}
			],
			"actions": [
				{
					"name": "UIBM_HELLO#CLICKED",
					"label": "UIBM Hello clicked",
					"description": "Sent each time the button is clicked.",
					"payload": [
						{
							"name": "label",
							"label": "Label",
							"description": "Value of the label property at the time of the click.",
							"fieldType": "string"
						},
						{
							"name": "emphasized",
							"label": "Emphasized",
							"description": "Value of the emphasized property at the time of the click.",
							"fieldType": "boolean"
						},
						{
							"name": "clickCount",
							"label": "Click count",
							"description": "Number of clicks since the component was created.",
							"fieldType": "number"
						}
					]
				}
			]
		}
	},
	"scopeName": "x_906694_uibm_cc"
}
```

The manifest uses `icon`, not `tileIcon`. Both CLI versions accept `icon`. [NPM]
CLI 24.0.1 needs `icon` for the toolbox row (section 12.5.3). [NPM]

The component source, without its comments:

```js
import {createCustomElement} from '@servicenow/ui-core';
import snabbdom from '@servicenow/ui-renderer-snabbdom';
import styles from './styles.scss';

const UIBM_HELLO_CLICKED = 'UIBM_HELLO#CLICKED';

const view = (state, {updateState, dispatch}) => {
	const {clickCount, properties: {label, emphasized}} = state;

	const onClick = () => {
		const nextCount = clickCount + 1;
		updateState({clickCount: nextCount});
		dispatch(UIBM_HELLO_CLICKED, {
			label,
			emphasized,
			clickCount: nextCount
		});
	};

	return (
		<div className={emphasized ? 'uibm-hello -emphasized' : 'uibm-hello'}>
			<span className="uibm-hello__label">{label}</span>
			{' '}
			<button type="button" on-click={onClick}>Click me</button>
			{' '}
			<span>Clicks: {clickCount}</span>
		</div>
	);
};

createCustomElement('x-906694-uibm-hello', {
	renderer: {type: snabbdom},
	view,
	styles,
	initialState: {
		clickCount: 0
	},
	properties: {
		label: {default: 'Hello from UIBM'},
		emphasized: {default: false}
	}
});
```

The example shows the rules of this chapter in one place.

| Rule | Where in the example | Section |
|---|---|---|
| The tag in the code equals the key in `now-ui.json` | `x-906694-uibm-hello` in both files | 12.3.3 |
| Each property name in the code equals `properties[].name` | `label`, `emphasized` | 12.4.4 |
| The dispatched type equals `actions[].name` | `UIBM_HELLO#CLICKED` | 12.5.5 |
| The payload keys equal `actions[].payload[].name` | `label`, `emphasized`, `clickCount` | 12.5.5 |
| No handler stops the action, so it leaves the component | No `actionHandlers` key | 12.4.5 |
| DOM events use `on-<event name>` | `on-click` | 12.4.2 |

The file `example/element.js` holds one guess. [UNSURE]
It listens on `document.body` for a DOM event with the name `UIBM_HELLO#CLICKED`.
That assumes a dispatched action leaves the component as a DOM `CustomEvent` with the action type as its name.
A click on the local server will show whether the guess is right.

### 12.17.3 The three routes in the README

The README gives three ways to run the test. A run uses only one of them.

| Route | Tool | Login | State of knowledge |
|---|---|---|---|
| A | `snc` with the `ui-component` extension | A profile: `snc configure profile set --profile uibm` | The documented way [DOC]. The test used this route, and it worked. [TEST] |
| B | `now-cli` 30.2.0 without `snc` | `--loginHost`, `--username`, `--password` on each command | Not sure that it works. Not run. [UNSURE] |
| C | `now-cli` 24.0.1 (`@servicenow/cli@vancouver`) | `now-cli login`, kept in the keychain | Needs Node 14 and the `legacy-vancouver` files. Not run. |

Route A has these commands. The person at the keyboard types the password.

```sh
snc version
snc configure profile set --profile uibm
snc extension add --name ui-component
snc ui-component --version
npm install
snc ui-component develop --profile uibm --open
snc ui-component deploy --profile uibm
```

`snc version` must show a version above 1.1.0. [NPM]
The README adds an optional command that changes nothing on the instance:
`snc ui-component generate-update-set --profile uibm --offline`.
The README warns not to run `snc ui-component project` in the folder. The command refuses a folder with files. [NPM]

The computer for the test has Node v26.10.0 and npm 11.19.1.
The template of 30.2.0 asks for Node 22 or higher. The README starts with Node 22.
The test ran on Node 26 with no change. The build and the deploy worked. [TEST]

Two facts from the run add to the README. [TEST]

- The profile step failed until the user `admin` had the role `snc_basic_auth_api_access`. [TEST]
- Each `snc ui-component` command needed `--profile uibm`. [TEST]

### 12.17.4 What the deploy should write, and what it wrote

The expected values come from the CLI source of 24.0.1 and from the md5 rule. [NPM]
They were predictions. The last column gives the result of the test with version 30.2.0. [TEST]

| Table | Expected rows | Expected key values | Result [TEST] |
|---|---|---|---|
| `sys_app` | 1 | `scope` = `x_906694_uibm_cc` | As expected. `name` = `uibm-hello`. |
| `sys_ux_lib_component` | 1 | `tag` = `x-906694-uibm-hello`; `sys_id` = `8a486688f122e87b30db1924b58c1596` | As expected. |
| `sys_ux_lib_source_script` | 1 | The bundle. Route A or B may write `sys_ux_lib_asset` rows in its place. | Wrong for 30.2.0: 0 rows. The code is in 2 `sys_ux_lib_asset` rows. |
| `sys_ux_macroponent` | 1 | `name` = `UIBM Hello`; `sys_id` = `68616fc77a72f6a2b45748cefb5e3d3c` | As expected. |
| `sys_ux_event` | 1 | `event_name` = `UIBM_HELLO#CLICKED`; `sys_id` = `15d6841dcce2ae3d595053aa46589b35` | As expected. |
| `sys_uib_toolbox_component` | 1 | `label` = `UIBM Hello`; `icon` = `document-outline` | As expected. |
| `sys_ux_lib_component_attr` | 2 | `element` = `label` with `internal_type` = `string`; `element` = `emphasized` with `internal_type` = `boolean` | As expected. |
| `sys_ux_lib_component_m2m_asset` | not predicted | | 1 row. It joins the component to the bundle asset. |

The three `sys_id` values are the md5 results for this tag. The test rows have exactly these values. [TEST]

```
md5("tectonic-mvp:component:x-906694-uibm-hello")                 = 8a486688f122e87b30db1924b58c1596
md5("tectonic-mvp:x-906694-uibm-hello:macroponent")               = 68616fc77a72f6a2b45748cefb5e3d3c
md5("tectonic-mvp:x-906694-uibm-hello:event:UIBM_HELLO#CLICKED")  = 15d6841dcce2ae3d595053aa46589b35
```

A good run of CLI 24.0.1 prints these lines. [NPM]

- `Creating scope, x_906694_uibm_cc` on the first run, or `Found existing scope, …` later.
- One line for each record, such as `Creating … in sys_ux_lib_component`.
- `Finished deploying!` at the end.

A line with `Table Operation Failure` means that the CLI did not write that record. [NPM]
The test run of 30.2.0 printed the same kinds of lines. [TEST]
It printed no `Table Operation Failure` line. Section 12.7.14 shows the output. [TEST]

### 12.17.5 The checks after the deploy

The checks only read. They use the Fluent SDK command `now-sdk query` with the alias `pdi`. [SDK]

```sh
now-sdk query sys_ux_lib_component      -a pdi -q "sys_created_onRELATIVEGT@minute@ago@15"
now-sdk query sys_ux_lib_source_script  -a pdi -q "sys_created_onRELATIVEGT@minute@ago@15"
now-sdk query sys_ux_macroponent        -a pdi -q "sys_created_onRELATIVEGT@minute@ago@15"
now-sdk query sys_ux_event              -a pdi -q "sys_created_onRELATIVEGT@minute@ago@15"
now-sdk query sys_uib_toolbox_component -a pdi -q "sys_created_onRELATIVEGT@minute@ago@15"
now-sdk query sys_ux_lib_asset          -a pdi -q "sys_created_onRELATIVEGT@minute@ago@15"
now-sdk query sys_update_xml            -a pdi -q "sys_created_onRELATIVEGT@minute@ago@15"
```

One more query lists everything in the scope.

```sh
now-sdk query sys_metadata -a pdi -q "sys_scope.scope=x_906694_uibm_cc" -f sys_id,sys_class_name,sys_name,sys_created_by,sys_created_on,sys_updated_on
```

After a second deploy, the queries use `sys_updated_on` in place of `sys_created_on`.

The README lists six things to write down. The last column gives the result. [TEST]

| # | Check | Question that it answers | Result [TEST] |
|---|---|---|---|
| 1 | Which tables got rows, and how many | Section 12.8.1: which record set the current CLI writes (question 1) | The newer set: assets, no source script row (section 12.7.14) |
| 2 | Any `sys_update_xml` rows, and in which update set | Question 10 | 12 rows, in a new `Default` update set of the application `uibm-hello` |
| 3 | `sys_created_by` on the new rows: the user or `tectonic` | Question 21 | The user: `admin` |
| 4 | Whether `sys_ux_macroponent.dispatched_events` holds the event `sys_id` with no manual step | Section 12.9.3 | Yes |
| 5 | Whether the `sys_id` values equal the md5 values above | Section 12.8.13 | Yes, all three |
| 6 | In UI Builder: the component in the list, both properties in the panel, the event under Events | Section 12.9 | Yes, all three (section 12.7.15) |

The review notes of this project add a plan for the same test.
The plan is: deploy, deploy again, then run `generate-update-set`.
The plan never uses `--force` in a scope that holds pages.
The second deploy shows what an upsert changes.
The test ran the two deploys. It did not run `generate-update-set`. [TEST]

Three more checks belong to the same test.

- What the `snc` download holds. Not done.
- How `snc` passes the login to the npm package. Not done. The test found only where `snc` keeps the password. [TEST]
- The smallest role that can deploy. Done in part, with a test user and impersonation. [TEST]
- The result: `ui_builder_admin` is enough for the record writes only, not for a full deploy (section 12.7.16). [TEST]
- Round 4: the app creator call passes with `sn_g_app_creator.app_creator`, `sn_app_eng_studio.user` or `app_engine_admin` added (section 12.7.17). [TEST]
- Round 4 used impersonation, not a real `snc` login. If a full deploy works for such a user is not known. [UNSURE]

Sections 12.7.16 and 12.7.17 list everything that the test did not cover.
