# UIBT-145: The script API surface (read parts only)

- Date: 2026-11-28. Instance: dev435256. Batch: M-readonly.
- Status: **PARTIAL**. The batch is read-only, so the two test scripts of the backlog entry were NOT written and nothing was run in a browser.
- Letters: Q only (reads). R, B, S, I, F, N not run.
- Tool: `now-sdk query ... -a pdi`. Nothing was written to the instance.
- Method: the page runtime and the UI Builder script editor are stored as rows of `sys_ux_lib_asset` (field `content`). So the code that builds `api` and `helpers` can be read as a record. A code read shows what the code says. It does not show a run. Where a point asks for console output, the answer is "partly".
- Tag for all answers: [PDI].

## Rows read

| File in `reads/` | Row |
|---|---|
| `asset-library-uxf.json` | `sys_ux_lib_asset` `c2ef75af56be4fd26ce0417b23b2b920`, name `@devsnc/library-uxf/index`, 444,213 characters, updated 2026-10-05. The page runtime |
| `asset-sn-canvas-core-addon.json` | `sys_ux_lib_asset`, name `sn-canvas-core-addon/30.0.26/index`. The root behaviour that handles `NAV_ITEM_SELECTED` |
| `asset-sn-canvas-chrome.json` | `sys_ux_lib_asset`, name `sn-canvas-chrome/index`. The tab shell |
| `../UIBT-135/reads/u0172-asset-sn-builder-core.json` | `sys_ux_lib_asset` `2873052f2d9e7fff6fd49c7a06e79f96`, name `@servicenow/sn-builder-core/index`. The editor; holds the TypeScript typings that the script editor shows |
| `cs-userName.json` | 7 `sys_ux_client_script` rows whose `script` contains `session.user.userName` |

A `contentLIKE` query on the whole table times out after 30 seconds. A query with a name prefix works, for example `nameSTARTSWITH@devsnc^contentLIKEcopyUrlToClipboard`.

## What the code says, in short

Client script (`function handler({api, event, helpers, imports})`), from `library-uxf`:

```js
return{helpers:s,api:g()({emit:r,viewports:c},p,l)}       // p = {setState, setStates}; l = Ja(...)
function Ja(...){...return{context:Pa(s,f),elements:h,data:qa(...),state:za(l)}}
function Pa(e,t){return{props:Aa(e,t),app:Na(e),session:ba(e),deviceInfo:Ra(e),sysprops:Ca(e)}}
```

So `api` of a client script has exactly: `emit`, `viewports`, `setState`, `setStates`, `context`, `elements`, `data`, `state`. `api.context` has `props`, `app`, `session`, `deviceInfo`, `sysprops`. There is no `api.item` here; the repeater item of a handler is in `event.context.item`.

Inline script (`function evaluateProperty({api, helpers})`, `sys_ux_client_script.type` = `transform`), from `library-uxf`:

```js
(s=Ja(!1,t,n,o,[],e,r,i,a),c.viewports=ls(a),H(l)||(c.item=l)),g()({},s,c)
const h=_u(...),m={translateSync(e){...return(0,Nt.t)(e,...o)}};return Eu(e,u,{api:h,event:t,helpers:m})
```

So `api` of an inline script has `context`, `elements`, `data`, `state`, `viewports`, and `item` only when the node is inside a repeater. Its `helpers` has one member, `translateSync`.

## Open points

### U-0259
- Statement in the monograph: `ch06-scripts-events.md`, section 6.5.1 "`api.context`": "`api.context.session.user.userName`: Read by one platform script. Not in the docs [PDI] [UNSURE]".
- What the read showed: 7 `sys_ux_client_script` rows read it, not one (query `scriptLIKEsession.user.userName`): "Prep NLQ qb query" `15e28c1c…` and "Update qb state loaded" `8eb8a356…` (scope `sn_cmdb_ws`), "Mine Project clicked" `2d454087…` (`sn_po`), "IA Agent Message Handler" `6518bf5d…` (`sn_ia_config`), "KPI Filter" `8011fea4…` and two "Update URL Params" (`sn_app_analytics_w`). The editor itself uses the path in the help text of the formula operators EQUAL and NOT_EQUAL: `@context.session.user.userName = "admin"` (asset `sn-builder-core`). The runtime does not build the session object: `ba=e=>x(e,[ga,Ia])` passes on what the server sent. So the key list of `session.user` is not in the client code.
- settled: **partly**. The member is real and UI Builder documents it in its own formula help. The value was not printed in a console.

### U-0260
- Statement in the monograph: `ch06-scripts-events.md`, section 6.5.5 "`api.item`": "`api.item` is not in the official reference that the notes cover."
- What the read showed: The runtime sets it for inline scripts only: `H(l)||(c.item=l)` (asset `library-uxf`), where `l` is the repeater item. The client script `api` (see above) has no `item`. The editor types it: `null!=n&&n.repeaterItem&&(WN(n.repeaterItem,"api_item",t),l.item="api_item")` (asset `sn-builder-core`), so the script editor offers `api.item` when the node is in a repeater.
- settled: **yes**. `api.item` is a real member, present only in inline (transform) scripts of nodes inside a repeater.

### U-0261
- Statement in the monograph: `ch06-scripts-events.md`, section 6.5.6 "`api.elements`": "`api.elements` is not in the official reference that the notes cover."
- What the read showed: `function Qa(e){return new Proxy({},{get:(t,n)=>...new Proxy({},{get:(n,o)=>vu(null,null,[],{},e,void 0,Ka,{address:[t,o]})})})}` with `{ELEMENT_BINDING:Ka}`. So `api.elements.<elementId>.<property>` is resolved as an `ELEMENT_BINDING` with the address `[elementId, property]`. Any element id and any property name gives a lookup; there is no fixed key list. Both script kinds get it. In a preset transform script it is not supported (warning "… 'api.elements' is not supported in component preset client transform scripts"). The editor has an interface `api_elements`.
- settled: **yes**.

### U-0262
- Statement in the monograph: `ch06-scripts-events.md`, section 6.5.7 "`api.viewports`": "The script shows two members: `api.viewports.isRouteInitializationCompleted` and `api.viewports.<viewportElementId>.hasRoutes`."
- What the read showed: Runtime: `e[n]=new Proxy({activeRoute:x(o,"currentScreen.activeRoute",{}),routeDefinitions:r,hasRoutes:Object.entries(r).length>0},{set:()=>!1})`, plus the top key `isRouteInitializationCompleted`. Each entry of `routeDefinitions` is keyed by route type and holds `{name, icon, order, fields, optionalParameters, metadata:{}}`. An unknown viewport id returns `{hasRoutes:false}`. The whole object is read-only. Editor typings: `interface api_viewport { activeRoute: api_active_route; routeDefinitions: object; hasRoutes: boolean; }` and `interface api_active_route { routeType: string; fields: object; optionalParameters: object; }`. Both script kinds get `api.viewports`.
- settled: **yes**. The full list is `isRouteInitializationCompleted` plus, per viewport element id, `activeRoute`, `routeDefinitions`, `hasRoutes`.

### U-0263
- Statement in the monograph: `ch06-scripts-events.md`, section 6.6 "The `helpers` object": "So a transform script gets a smaller `helpers` object. The full member list of `TransformApiHelpers` is not in the notes."
- What the read showed: Editor typings (asset `sn-builder-core`): `export interface TransformApiHelpers {\n\ttranslateSync(template: string, ...args: string[]): string;\n}`. Runtime (asset `library-uxf`): `m={translateSync(e){...}}` is the whole `helpers` object of an inline script. The other way round, the client script helpers object has no `translateSync`: `Mw` builds `{snHttp, navigate, modal, modeless, screen, timing, focus, translate}` plus the role helpers plus `{writeText, getBaseUrl, copyUrlToClipboard, getCurrentExperienceUrl}`. On the instance 11 scripts with `function handler` call `helpers.translateSync`; by this code that call would fail there. That was not run.
- settled: **yes**. `TransformApiHelpers` has one member, `translateSync(template, ...args)`.

### U-0264
- Statement in the monograph: `ch06-scripts-events.md`, section 6.6.1 "`helpers.navigate`": "The sources disagree on `passiveNavigation`. The docs give it as the fifth argument. One video description puts `passiveNavigation: true` inside the third argument…"
- What the read showed: Runtime: `to(e,t){o("NAV_ITEM_SELECTED",{route:e,fields:t,params:arguments[2]??{},redirect:arguments[3]??false,passiveNavigation:arguments[4]??false,targetRoute:arguments[5]??null,external:arguments[6],title:arguments[7]})}` (shortened). Editor typings: `to(route: string, fields: object, params: object, redirect: boolean, passiveNavigation: boolean, targetRoute: string, external: object, title: string): void;`. The root behaviour reads the key at the top level of the payload: `(d||!0===l.passiveNavigation)&&{passiveNavigation:!0,updateUrl:!1}` (asset `sn-canvas-core-addon`; `d` is a meta or control key click). The tab shell does the same: `const{passiveNavigation:t=!1}=n`. No code in the three assets reads `params.passiveNavigation`.
- settled: **partly**. By the code the fifth argument is right, and a value inside the third argument is passed on as a plain parameter that nothing reads. Extra facts: `navigate.to` has eight arguments (the monograph gives six), and a meta or control key click also gives a passive navigation. The call was not run in both positions.

### U-0265
- Statement in the monograph: `ch06-scripts-events.md`, section 6.6.7 "Helpers seen only on the instance": "Their full contracts are [UNSURE]."
- What the read showed: Code in asset `library-uxf`, typings in asset `sn-builder-core`:
  - `helpers.writeText(text)`: `async function Rw(e){return navigator.clipboard.writeText(e)}`. Typing: `writeText: (text: string) => void`. It returns a promise.
  - `helpers.getBaseUrl()`: `function Cw(){return`${window.origin}`}`. Not in the monograph table.
  - `helpers.copyUrlToClipboard()`: `async function Pw(){await Rw(window.location.href)}`.
  - `helpers.getCurrentExperienceUrl()`: origin plus `window.ux_globals.siteName` as the path; "Returns the current experience URL, without any fields or parameters".
  - `helpers.hasRole(roleName)`, `helpers.hasAllRoles(names)`, `helpers.hasAnyRole(names)`, `helpers.getMatchingRoles(names)`: all async. They post the GraphQL query `query { now { sessionUser { matchedRoles: getMatchingRoles(roleNames:[…]) } } }` to `/api/now/graphql`. `hasRole(e)` is `hasAllRoles([e])`. An error gives `[]`, so `false`. The role helpers are NOT in the editor typings (`ApiHelpers` has no `hasRole`).
  - `helpers.focus(elementId, ...args)`: dispatches `MACROPONENT_FOCUS_ELEMENT_REQUESTED` with `{elementId, restParams}`. Typing: "`args` is optional & could to be passed in case the component is inside a repeater".
  - Also in the object and not in the monograph table: `helpers.modeless` (`open`, `close`, `show`, `minimize`, `dirty`, `select`, …).
- settled: **yes** for the signatures and what each call does. No call was run.

### U-0738
- Statement in the monograph: `ch16-lifecycle.md`, section 16.14.2 "Script techniques": "Log state: `console.log(api.state)`. It prints a Proxy. Expand `[[Target]]`. The exact code is not confirmed."
- What the read showed: `const Xa=["behaviors","properties"];function za(e){const t=be()(e,Xa);return new Proxy(t,{get:(e,t)=>Reflect.get(e,t),set(){console.warn("Use setState for state updates. Operation was ignored.")}})}`. So `api.state` is a Proxy around a plain copy of the state without the keys `behaviors` and `properties`. A browser console prints a Proxy with `[[Target]]`.
- settled: **partly**. The code agrees with the tip. The console output was not looked at.

## Monograph statements proven wrong or incomplete

1. ch06 section 6.5.1: "Read by one platform script" — 7 scripts read `api.context.session.user.userName`.
2. ch06 section 6.5.1: the table of `api.context` lacks `deviceInfo` and `sysprops`.
3. ch06 section 6.6.1: `helpers.navigate.to` has eight arguments: `route, fields, params, redirect, passiveNavigation, targetRoute, external, title`.
4. ch06 section 6.6 usage table: `helpers.translateSync` is not a member of the client script helpers object; it belongs to inline scripts only.
5. ch06 section 6.6.7: the list lacks `getBaseUrl`, `hasAllRoles`, `hasAnyRole`, `getMatchingRoles` and `modeless`.

## Confirmed

- ch06 section 6.5.5: `api.item` is the repeater item of an inline script.
- ch06 section 6.5.6: `ELEMENT_BINDING` is the binding behind `api.elements`.
- ch06 section 6.5.7: the two members named, plus `activeRoute` and `routeDefinitions`.
- ch06 section 6.6: a transform script gets a smaller `helpers` object.
- ch06 section 6.6.1: the docs' order (fifth argument) is what the code does.
- ch16 section 16.14.2: `api.state` is a Proxy.

## Not done (needs writes or a browser)

The two logging scripts of the backlog entry, and the `helpers.navigate.to` call with `passiveNavigation` in both positions.
