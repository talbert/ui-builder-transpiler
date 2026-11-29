# UIBW-22: which IndexedDB databases UI Builder uses (read only)

**Status: PASS as a read-only case.** No database was cleared and no component was deployed. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

Read with `indexedDB.databases()` in my own UI Builder editor tab (origin `https://dev435256.service-now.com`).

| Database (version) | Object stores (entries) | What it holds |
|---|---|---|
| **`UIB`** (1) | 35 stores, each named `<NAME>_CACHED`, 3 to 5 entries each | The editor's own cache. Each store has the keys `allDataCached` (boolean), `data`, `lastRefreshed` (a date); some add `sys_id` or `language`. Stores: APPLICATION_SCOPES, AUTO_REFLOW_RULES, COMPONENT_GROUP_LIST, **COMPONENT_LIST_ALL**, COMPONENT_PRESET_LIST_ALL, CONTROLLER_DEFINITION, CONTROLLER_PRESET_LIST_ALL, CURRENT_USER, CUSTOM_IMAGES_ALL, DATA_BROKER_DEFINITION, DOMAINS, EVENT_DEFINITIONS, EVENT_PROPS_CONFIG, EXPERIENCE_ASSISTANT_ALL_RULES, EXTENSION_POINTS, HOOK_DATA, ICONS_ALL, INTERACTION_LIST_ALL, INTERFACE_COMPONENTS, LAST_UPGRADE_DATE, LEARNING_CENTER, LEGACY_PAGE_TEMPLATES, **MACROPONENT**, PAGE_TEMPLATES, PLATFORM_EXPERIENCE_SCREENS, PLATFORM_SUPPLEMENTAL_APPLICATION_MENU_DATA, SCRIPT_INCLUDES, SEARCH_FACETS, SKILL_DEFINITION, TABLES_DICTIONARY_DATA, TABLE_LIST, TELEMETRY_APPS_INFO, UI_VIEWS, UNIFIED_NAV_MENU, USER_ROLES. |
| `POLARIS_CACHE` (2) | `macroponents` (8), `subroutes` (8), `POLARIS_SW_CONFIG_DATA_OBJECT_STORE` (1), `POLARIS_API_POST_CACHE_OBJECT_STORE` (0) | Runtime cache of the shell. `macroponents` key = `<macroponent sys_id>-<language>`, value `{data, timestamp, cacheBuster}`. `subroutes` key = `<macroponent sys_id>~<registry sys_id>-<language>`, the same value shape. |
| `POLARIS_SERVICE_WORKER` (2) | `CACHE_STATUS` (1) | key and value |
| `SN_PAR_COMPONENT_STORE` (2) | `SN_PAR_UIB_PANEL_DATABASE_config panel:9.0.13` (4) | configuration panel data of the Platform Analytics components |
| `SN_WFS_DB` (1) | `SN_FDG_STORE` (1) | one map keyed by sys_id |
| `Seismic` (1) | `gqlQueries` (0) | empty |
| `__nxui__unified_cache__*` (4 databases) | one store each (0 to 9) | shortcuts, layout bounds, `ux-runtime` |
| `dashboardLogsDB` | `logs` (1) | |

`UIB` > `COMPONENT_LIST_ALL_CACHED` > `data` is an array of 486 component entries with the keys `label`, `description`, `group`, `groupCategory`, `groupIcon`, `id` (macroponent sys_id), `icon`, `order`, `imageIcon`, `category`, `associatedTypes`, `sysId` (toolbox row sys_id), `rootComponentTag`, `internalComponent`. `lastRefreshed` was the time of my editor load. This is the list the toolbox is drawn from. `MACROPONENT_CACHED` and `LAST_UPGRADE_DATE_CACHED` had `allDataCached` = false and `data` = null in this tab.

| Statement | What the test showed | Settled |
|---|---|---|
| ch12 / web note "UI Builder caches component definitions in the browser IndexedDB" | True: database `UIB`, store `COMPONENT_LIST_ALL_CACHED` (and 34 more stores). The property list of one component is not in that entry; it comes from `MACROPONENT_CACHED` or the server (not seen filled). | yes for the fact of the cache; the "clear it after a redeploy" step was not run (needs `snc`) |
