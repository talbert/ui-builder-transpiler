# Chapter 5. Data resources, data brokers and binding

## 5.1 Terms used in this chapter

A page in UI Builder cannot call the server by itself. A page gets server data through a data resource. [VID 7pirVxwtmEY 0:45]

This chapter uses these terms.

| Term | Meaning |
|---|---|
| data resource | The name that UI Builder shows for a source of data on a page. [DOC] |
| data broker | The record that defines a data resource. It lives in a `sys_ux_data_broker_*` table. [DOC] [PDI] |
| data resource instance | One use of a data broker on one page. It is one entry in the JSON field `sys_ux_macroponent.data`. [PDI] |
| macroponent | The record that holds a page or a component as JSON. The table is `sys_ux_macroponent`. [DOC] |
| binding | A link from a property to a value that can change, such as the output of a data resource. [DOC] |
| formula | A function that a binding can use, such as `CONCAT` or `IF`. [DOC] |
| client state parameter | A variable that belongs to one page. [DOC] |
| ACL | Access control list. An ACL is a security rule in the table `sys_security_acl`. |
| sys_id | The 32-character key of a record. |
| JSON | JavaScript Object Notation. It is a text format for data. |
| EVAM | Entity View Action Mapper. It turns rows from many tables into cards of one shape. [PDI] |
| GlideAjax | The classic way for a client script to call a script include. UI Builder client scripts cannot use it. [VID 7pirVxwtmEY 0:45] |

The words "data resource" and "data broker" name the same thing from two sides. The builder says "data resource". The tables say "data broker". [DOC] [PDI]

The evidence for the tables comes from the test instance dev435256. The counts in this chapter are the counts on that instance. [PDI]

The tag [GH] covers application files from GitHub and from GitLab. This chapter names three such applications often.

| Short name in this chapter | Scope | Host | What it is |
|---|---|---|---|
| the Cafeteria application | `x_1183263_servic_0` | GitHub | A small workspace from a video series. It has no data broker of its own. |
| the GraphQL tutorial application | `x_530453_gqlt` | GitLab | A workspace with one GraphQL data broker and a scripted GraphQL API. |
| the help desk portal application | `x_555051_incatec_0` | GitLab | A large portal with 85 transform, 5 GraphQL and 5 composite data brokers. |

All rows are [GH].

## 5.2 Data resources in the builder

### 5.2.1 What a data resource does

A data resource fetches data from the server or writes data to the server. [VID 42ZmioVMfzA 4:30]

One data resource serves the whole page. Any component on the page can read its output. [VID hAG4oN-2Cu4 0:00]

A page can hold any number of data resources. [VID hAG4oN-2Cu4 0:00]

The official documents say that data resources "fetch data from Glide, GraphQL, and REST APIs". [DOC]

REST means Representational State Transfer. It is a common style for web requests. GraphQL is a query language for web requests.

### 5.2.2 Where the builder shows data resources

The editor has a panel named **Data and scripts** at the bottom left. The panel has a group named **Data resources**. [VID otX50211pv4 0:42]

![The Data and scripts panel lists the data resources of the page (bottom left). A bound property shows as a pill (right).](../images/05-component-configure-panel.jpg)

Older releases showed a **Data** button in the same place. [VID 7pirVxwtmEY 1:26]

A click on one data resource opens a dialog. The dialog has three tabs on the left: **Configure**, **Events** and **Usage**. [PDI]

The right side of the dialog shows the output of the data resource. The output has two views: **Pill view** and **JSON**. [PDI]

![The JSON view of the Form Controller output on the SOW Record page. The keys include `acl`, `actions` and `activityStream`.](../images/req-ch05-03.jpg)

The dialog shows the label, the ID and the type of the data resource. In the figure the type is `CONTROLLER`. [PDI]

![The data resource dialog: label, ID, type, the Configure, Events and Usage tabs, and the output in Pill view.](../images/06-data-resource-controller.jpg)

The output view updates at once. When the configuration changes, the output changes. [VID QjHOqdHRybk 34:34]

A copy action on an output node copies the binding path to that node. [VID 42ZmioVMfzA 36:20]

The dialog has a link that opens the data broker record. [VID NjvDtO5U8X0 43:10]

### 5.2.3 Label and ID

Each data resource instance has a label and an ID. [DOC]

The builder shows the label in lists. Bindings and scripts use the ID. [DOC]

The builder makes the ID from the name and a number. Examples from stored pages are `look_up_records_1`, `update_record_1` and `get_instance_name_1`. [GH]

The stored JSON key for the ID is `elementId`. The stored key for the label is `elementLabel`. [PDI]

A change of the ID does not change the bindings that use the old ID. The page then stops working. [VID cdXXnohwDyY 23:04]

Speakers advise that you rename a data resource before you bind to it. [VID EkVXnbJxhko 19:04]

A change of the label does not change the ID. [VID RcQJLoa5jLA 47:28]

A new name on the page does not rename the data broker record. [VID h81gYV03wCE 40:18]

### 5.2.4 The add dialog

The **Add data resource** action opens a dialog with the data brokers that exist on the instance. [VID 7pirVxwtmEY 1:26]

The dialog groups data brokers by the application that owns the data broker. It does not group by the application that you work in. [VID otX50211pv4 0:57] On dev435256 the dialog "Select a data resource" has no application list on the left. [PDI] It has groups such as "Querying and updating records" and "Data resources from current scope". [PDI]

The group **Global** holds the most common data brokers. [VID otX50211pv4 0:57]

A newer form of the dialog shows the most used data resources first. Then it shows the current scope. Then it shows all data resources. [VID A1Cun1VSUAY 26:30]

![The dialog "Select a data resource" on dev435256. It shows the groups "Querying and updating records" and "Data resources from current scope".](../images/req-ch05-01.jpg)

The dialog shows the inputs of a data broker before you add it. [VID otX50211pv4 1:41]

In one video, each card in the dialog shows the type of the data broker. [VID QrTc8PTOHmc 0:00] On dev435256 the cards show no type badge. [PDI] The badge (COMPOSITE, CONTROLLER) shows in the edit dialog of an added resource. [PDI]

A data broker with `sys_ux_data_broker.private` set to `true` does not show in the dialog. The help text of the field says "Mark private to keep hidden from selection menus". [PDI]

A plugin can add its own data brokers to the dialog. [VID ak2cGXClaJ0 26:08]

A deployed and active Now Assist custom skill also shows as a data resource. [VID F_QjTIF3m-E 20:59]

A new data broker record does not show in the dialog until you reload UI Builder. [VID jsnnARE95Io 3:18]

The **Create** action makes the new data broker in the current application scope. The dialog then lists it under that application. [VID 4IXL7Ki2oxI 4:40]

A data resource runs at once when you add it to a page. [VID KhySvnQ0j28 19:12] [VID QrTc8PTOHmc 12:25]

One speaker says that about 500 data resources exist and that not all have documents. The test instance has more than 1,700 data broker rows (see 5.3.1). [VID jPsoEgePh_I 49:01] [VID RAT6Awh6QDY 46:57] [PDI]

When a data broker record changes, UI Builder shows a banner. The banner offers to update the page. [VID xEb6-E0Xk1w 47:06]

To delete a data resource from a page, select it and use the trash-can icon. [VID xEb6-E0Xk1w 47:06]

### 5.2.5 The types that the builder names

The official documents list six types. [DOC]

| Type in the builder | Description in the official documents |
|---|---|
| Controller | "Encapsulates data and event logic and enables presets for components." |
| GraphQL | "GraphQL queries and mutations that are executed." |
| Transform | "Script that transforms the input data into another format." |
| Client state | "Client-side data resources that include the client information, domain-specific states or logic, user preferences, and so on." |
| Composite | "Single reusable data resource that contains multiple data resources." |
| REST | "Data resources that are made through REST API requests." |

The script reference also names **Scriptlet** as a type. [DOC]

The **Create** action in the add dialog lets you choose the type of a new data broker. One video lists six choices: GraphQL, Transform, Composite, REST, Scriptlet and Controller. [VID 8Q5gZMK_2Nk 0:49]

Another video lists five choices, without Controller. [VID QrTc8PTOHmc 0:00]

The **Create** action opens the form of the data broker in the classic interface. [VID QrTc8PTOHmc 4:33]

Section 5.3 maps each type to its table. Chapter 8 covers controllers.

### 5.2.6 Inherited and local data resources

A page can inherit data resources from its parent page or from the app shell. The app shell is the frame around every page of an experience. [DOC]

The builder shows two groups in that case: **Inherited data resources** and **Local data resources**. [VID Y8gfGxmj-zM 248:42]

Inherited data resources are read-only in the builder. [DOC]

A page can hold several local instances of the same data broker. [DOC]

A sub page is a page that a viewport shows inside another page. A sub page cannot bind to the data resources of the parent page directly. [VID PwZLd2phUZQ 41:45]

To pass a value to a sub page, use a page property of the sub page. [VID PwZLd2phUZQ 41:45]

The official documents state the same limit for pages in a page collection. [DOC]

### 5.2.7 Messages that the builder shows

| Message | When it shows | Evidence |
|---|---|---|
| "Something went wrong" | A new **Look up record** has no table and no record yet. | [VID qZfch57NrbY 9:08] |
| "ACL did not allow execution" | A custom data broker has no ACL that allows the user. A data broker with no ACL at all gives this for `admin` too (section 5.5.4). | [VID tbjxRXdhYmI 8:31] [TEST] |
| "The data resource is not configured" | The author did not save the REST data broker record, or the table name was wrong. | [VID C22oSsk5kNw 5:04] |
| "record not found" | Shows for a short time after you create a transform from UI Builder. | [VID 3SgY8E6T7oA 0:47] |
| "Invalid JSON for databroker properties" | The field `sys_ux_data_broker.props` does not parse as JSON on save. | [PDI] |
| "Invalid JSON for databroker output schema" | The field `sys_ux_data_broker_simple.output_schema` does not parse as JSON on save. | [PDI] |
| "Duplicate keys are not allowed in properties: {0}" | Two entries in `sys_ux_data_broker.props` have the same `name`. | [PDI] |

One video quotes the first JSON message as "Invalid JSON for data properties". The business rule on the test instance has the text in the table above. [VID tbjxRXdhYmI 16:52] [PDI]

## 5.3 The data broker tables

### 5.3.1 Class hierarchy

All data broker tables extend `sys_ux_data_broker`. That table extends `sys_metadata`, the base table for application files. [PDI]

![The data broker tables. An arrow points from a table to the table that it extends.](../diagrams/ch05-broker-classes.svg)

| Table | Label | Parent table | Rows | Type token on a page |
|---|---|---|---|---|
| `sys_ux_data_broker` | Data Broker | `sys_metadata` | 1765 in all classes, 2 in the base class | none seen |
| `sys_ux_data_broker_simple` | Simple Data Broker | `sys_ux_data_broker` | 1703 in all child classes | none; it is a middle layer |
| `sys_ux_data_broker_transform` | Data Broker Server Script | `sys_ux_data_broker_simple` | 1303 | `TRANSFORM` |
| `sys_ux_data_broker_graphql` | GraphQL Data Broker | `sys_ux_data_broker_simple` | 229 | `GRAPHQL` |
| `sys_ux_data_broker_rest` | REST Data Broker | `sys_ux_data_broker_simple` | 146 | `REST` |
| `sys_ux_data_broker_rest_external` | External REST Data Broker | `sys_ux_data_broker_simple` | 0 | not seen |
| `sys_ux_data_broker_scriptlet` | Data Broker Scriptlet | `sys_ux_data_broker_simple` | 25 | `SCRIPTLET` |
| `sys_ux_data_broker_composite` | Composite Data Broker | `sys_ux_data_broker` | 47 | `COMPOSITE` |
| `sys_ux_data_broker_proxy` | Proxied Data Broker | `sys_ux_data_broker` | 13 | `CLIENT_STATE` |

All rows in the table above are [PDI].

A page can also name a controller as a data resource. The type token is then `CONTROLLER`, and the record is in `sys_ux_controller`. [PDI]

The package of every data broker table is **UX Data Broker**. Each table itself is in scope `global`. [PDI]

The rows are in many scopes. The 1765 rows are in 98 scopes. 210 rows are in scope `global`. [PDI]

No row on the test instance was in an `x_` scope before our tests. [PDI]

Our write tests later added two transform rows (see 5.15.6). A count today gives 1767 rows in all, 1305 transform rows and 211 rows in scope `global`. One row is in the scope `x_906694_uibm_a`. [PDI] [TEST]

### 5.3.2 `sys_ux_data_broker` (all kinds)

Every data broker has these fields. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_data_broker.name` | translated_field, mandatory | The name that the add dialog shows. | `Look up multiple records` |
| `sys_ux_data_broker.api_name` | string(273) | The scope, a dot, and the name. A business rule fills it. | `global.Look up multiple records` |
| `sys_ux_data_broker.description` | translated_text | The text that the add dialog shows. | `Deletes a record on a given table.` |
| `sys_ux_data_broker.props` | string(8000) | A JSON array that describes the inputs. Help text: "JSON Array, describing the input API for this Data Broker". | see 5.3.4 |
| `sys_ux_data_broker.private` | boolean, default `false` | `true` hides the data broker from the add dialog. | `false` |
| `sys_ux_data_broker.batch_exclude` | boolean, default `false` | No help text. `true` on 7 rows. [UNSURE] what it does. | `false` |
| `sys_ux_data_broker.required_translations` | json_translations | A JSON array of texts to translate. | `[{"message":"App sys_id","comment":""}]` |
| `sys_ux_data_broker.schema_version` | string(40), mandatory | The schema version. `1.0.0` on 1764 of 1765 rows. | `1.0.0` |

The default of `sys_ux_data_broker.schema_version` is a script. [PDI]

```
javascript:gs.getProperty('com.glide.uxf.schema.version', '1.0.0')
```

`sys_ux_data_broker.private` is `true` on 79 rows. Private data brokers are parts of composite data brokers. [PDI]

The rows with `sys_ux_data_broker.batch_exclude` set to `true` include "Top growing tables", "Top largest tables" and "Record List Composite Data Broker". [PDI]

`sys_ux_data_broker.required_translations` holds each `label` and `description` from `props`. [SHARE]

```json
[{"message":"App sys_id","comment":""},{"message":"The sys_id of the application","comment":""}]
```

### 5.3.3 Business rules on `sys_ux_data_broker`

Three business rules run before insert and before update on `sys_ux_data_broker`. A business rule is a server script that runs when a record changes. [PDI]

| Business rule (`sys_script.name`) | What it does |
|---|---|
| Calculate Data Broker API Name | Sets `api_name` to `<scope>.<name>`. It uses `global` when the scope is empty. |
| Databroker Definition Validator | Parses `props` and `output_schema` as JSON. It stops the save when the parse fails. |
| Abort insert of duplicate properties | Parses `props`. It stops the save when two entries have the same `name`. |

The first rule has this script. [PDI]

```js
(function executeRule(current, previous /*null when async*/) {
	var scope = current.sys_scope.scope;

	if (scope.nil())
		scope = 'global';

	var api_name = '';

	if (!current.name.nil())
		api_name = scope + '.' + current.name;	

	current.api_name = api_name;
})(current, previous);
```

The rule keeps spaces and punctuation of the name. Examples are `global.Lanes` and `x_1738992_forge.Create / Update User Preference (Forge)`. [SHARE]

We found four rows on the test instance that do not follow the pattern. [PDI]

| `name` | Scope | `api_name` |
|---|---|---|
| Look Up User | `global` | `global.Composite Look Up User` |
| Record List CSDB | `sn_now_list_common` | `com.glide.ux.list.Record List Data Broker` |
| List Navigation Information | `sn_record_list_con` | `com.glide.ux.list.List Navigation Information` |
| Mobile app bridge | `sn_mobile_bridge` | `sn_mobile_bridge.Mobile App Bridge` |

The last row differs only in capital letters. [PDI]

The help desk portal application shows a fifth case. It has 95 data brokers with only 19 different names. Each name occurs five times. [GH]

One row of each name has the plain `api_name`. The other four rows have `_2`, `_3`, `_4` and `_5` at the end. [GH]

| `name` | `api_name` |
|---|---|
| EVAM data API with catalogId parameter binding | `x_555051_incatec_0.EVAM data API with catalogId parameter binding` |
| EVAM data API with catalogId parameter binding | `x_555051_incatec_0.EVAM data API with catalogId parameter binding_2` |
| Fetch catalog item variables | `x_555051_incatec_0.Fetch catalog item variables_3` |

The business rule above does not add such an ending. We do not know what added it. The test instance has no `api_name` that ends in `_2` or `_3`. [GH] [PDI] [UNSURE]

Test UIBT-108 added three facts. [TEST]

- **`sys_ux_data_broker.api_name` has a unique index.** `sys_dictionary.unique` is `true` for the field.
- A second broker with the same name in one scope is refused. The Table API answers 403 "Error during insert". The form makes no row. The rule writes `<scope>.<name>` with no number, so the unique index stops the second row.
- A commit does not run the rule. So a file can bring two brokers with one name and an empty `api_name`, and both go in.

So the writer of `_2` is not the business rule, not the Table API, not the form and not a commit. It is still not known. [UNSURE]
A broker with an empty `api_name` runs. A page that binds it by sys_id gets its output (test UIBT-108). [TEST] A call by API name from a script is not tested. [UNSURE]

So two data brokers in one scope can share a name. A page names a data broker by sys_id, so the shared name does not break the page. [GH]

These rules do not run when an application installs. After a Fluent install, `sys_ux_data_broker_transform.api_name` was empty. [TEST]

An update set commit keeps an `api_name` that the payload holds. Test UIBT-27 wrote `api_name` = `global.<name>` into the payload of three transform data brokers. The stored rows held the same value. [TEST]

Fluent is the code format of the ServiceNow SDK. Section 5.15 gives the detail.

### 5.3.4 The `props` JSON

`sys_ux_data_broker.props` is a JSON array. Each entry describes one input. [PDI]

| Key | Type | What it holds | Example |
|---|---|---|---|
| `name` | string | The input name. Scripts read `input.<name>`. Pages store it as a key of `inputValues`. | `"table"` |
| `label` | string | The text that the builder shows for the input. | `"Table"` |
| `description` | string | The help text for the input. | `"Table to look up"` |
| `readOnly` | boolean | `false` on all inputs that we read. | `false` |
| `fieldType` | string | The kind of editor and value. See the next table. | `"table_name"` |
| `mandatory` | boolean | `true` when the input must have a value. | `true` |
| `defaultValue` | any | The value when the page gives none. | `"1000"` |
| `typeMetadata` | object | Extra detail for the `fieldType`. | `{"reference":"@table"}` |
| `selectable` | boolean | Seen on one input of "Multi-table data". [UNSURE] what it does. | `false` |
| `valueType` | string | Seen on one input of "Multi-table data". | `"json"` |

All rows are [PDI].

`fieldType` values that we saw. [PDI] [GH]

| `fieldType` | Used for | `typeMetadata` seen with it |
|---|---|---|
| `string` | Text. | `{"choices":[{"label":"a to z","value":"asc"},{"label":"z to a","value":"desc"}]}` or `{"schema":{"type":"string"}}` |
| `boolean` (also `bool`) | True or false. | none |
| `integer` (also `Int`) | A number. `Int` is on "Fetch EVAM Data" and "Multi-table data". | none |
| `json` (also `JSON`) | Any JSON value. | none |
| `object` | A JSON object. | none |
| `array` | A JSON array. | none |
| `table_name` | A table picker. | none |
| `reference` | A record picker. | `{"reference":"@table"}` or `{"reference":"sys_user"}` |
| `field` | A field picker. | `{"table":"@table"}` |
| `field_list` | A picker for many fields. | `{"table":"@table"}` or `{"table":"@table","variant":"ordered"}` |
| `condition_string` | The condition builder. The value is an encoded query. | `{"table":"@table"}` |
| `collection` | A list of items, each with its own inputs. | `{"collection":{"cardProperties":{...},"properties":[...]}}` |

The text `@table` in `typeMetadata` points at another input of the same data broker. Here the other input has the name `table`. [PDI]

An encoded query is the text form of a ServiceNow filter, such as `active=true^priority=1`.

The shortest real `props` value has one input. [SHARE]

```json
[{"name":"id","label":"ID","description":"Input ID-dummy","fieldType":"string"}]
```

A fuller real value. [SHARE]

```json
[{"name":"appSysId","label":"App sys_id","description":"The sys_id of the application","readOnly":false,"fieldType":"string","mandatory":true,"defaultValue":""}]
```

Some data brokers have an empty `props` field. 4 of 19 transform data brokers in the ServiceNow Share files have none. [SHARE]

### 5.3.5 `sys_ux_data_broker_simple`

This table is a middle layer. It adds two fields to the transform, GraphQL, REST, external REST and scriptlet tables. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_data_broker_simple.mutates_server_data` | boolean | `true` when the data broker writes to the server. | `false` |
| `sys_ux_data_broker_simple.output_schema` | string(8000) | JSON that describes the output. Help text: "Describes schema of output value". | see below |

`mutates_server_data` is `true` on 338 of 1303 transform rows, 99 of 229 GraphQL rows and 60 of 146 REST rows. It is `true` on no scriptlet row. [PDI]

The composite and proxy tables do not have these two fields. [PDI]

`output_schema` is free JSON. We saw two forms. [PDI]

The first form is an array like `props`.

```json
[{"name":"tableExtensions","label":"Table extensions","description":"List of tables that extent the input table","readOnly":true,"fieldType":"array"}]
```

The second form is a sample object.

```json
{ "rows": [], "summary": { "eligible": 0, "notStarted": 0 } }
```

The field is often empty. It is empty on all 19 transform data brokers in the ServiceNow Share files. Bindings to `output` of those data brokers still work. [SHARE]

One video says that the output schema tells UI Builder the shape of the output when there are no rows. [VID tbjxRXdhYmI 6:51]

### 5.3.6 `sys_ux_data_broker_transform`

A transform data broker runs a server script. The label of the table is "Data Broker Server Script". [PDI]

![The form of the Data Broker Server Script "Data Driven Tabs Transform". It shows Properties, Script, Mutates server data and Private.](../images/req-ch05-07.jpg)

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_data_broker_transform.script` | script | A function named `transform` with one argument. | see 5.4.1 |
| `sys_ux_data_broker_transform.acl_failure_result` | json | The value that the data broker returns when the ACL denies. Help text: "This object will be returned if ACLs deny access". | `{"message":"User does not have required roles to perform this action."}` |

`acl_failure_result` has a value on 45 transform rows. Other real values are `{"isError": true,"error": "ACL fail"}` and `["ACL is missing"]`. [PDI]

### 5.3.7 `sys_ux_data_broker_graphql`

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_data_broker_graphql.type` | string(40), default `query` | `query` for a fixed query text. `script` for a script that builds the query. | `query` |
| `sys_ux_data_broker_graphql.query` | string(8000) | The GraphQL text. It can be a query or a mutation. | see 5.4.2 |
| `sys_ux_data_broker_graphql.script` | script | A server script that builds the query. | see 5.4.2 |
| `sys_ux_data_broker_graphql.use_record_domain` | boolean, default `false` | Help text: "Mark to dynamically add record's domain to GraphQL call." | `false` |

All rows are [PDI]. The choices of `type` are `query` (label Query) and `script` (label Script). [PDI]

### 5.3.8 `sys_ux_data_broker_rest`

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_data_broker_rest.api_url` | string(4000) | The path of the endpoint on the instance. | `/api/now/cmdb_ui_api/duplicate_task_recommendations/active` |
| `sys_ux_data_broker_rest.http_method` | string(40), default `GET` | One of `GET`, `POST`, `PUT`, `PATCH`, `DELETE`. | `GET` |
| `sys_ux_data_broker_rest.parameters` | string(8000) | The query parameters. | `[ { "name": "restrict", "value": "{{restrict}}" } ]` |
| `sys_ux_data_broker_rest.request_body` | string(8000) | The body of the request. | `{{requestBody}}` |

All rows are [PDI].

### 5.3.9 `sys_ux_data_broker_rest_external`

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_data_broker_rest_external.endpoint` | string(4000) | The endpoint. | no row on the test instance |
| `sys_ux_data_broker_rest_external.http_method` | string(40), default `GET` | One of `DELETE`, `GET`, `PATCH`, `POST`, `PUT`. | no row |
| `sys_ux_data_broker_rest_external.parameters` | string(8000) | The parameters. | no row |
| `sys_ux_data_broker_rest_external.request_body` | string(8000) | The body. | no row |

The table has no rows on the test instance. No other source in our notes shows a row. [PDI]

We do not know how the builder uses this table. [UNSURE]

### 5.3.10 `sys_ux_data_broker_scriptlet`

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_data_broker_scriptlet.script` | script | A function named `transform` with one argument. | see 5.4.4 |

The table has 25 rows. 14 of them are private. [PDI]

### 5.3.11 `sys_ux_data_broker_composite`

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_data_broker_composite.data_drivers` | string(8000) | A JSON object. Each key names one inner data broker and its inputs. Help text: "JSON describing list of Data Brokers that provide output data". | see 5.4.5 |
| `sys_ux_data_broker_composite.operations` | string(8000) | Help text: "JSON describing operations that can affect output data". | `[]` or empty |
| `sys_ux_data_broker_composite.output_properties` | string(8000) | A JSON array of the outputs. Help text: "Inclusion list of state exposed as publicly consumable outputs". | see 5.4.5 |

All rows are [PDI].

### 5.3.12 `sys_ux_data_broker_proxy`

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_data_broker_proxy.macroponent` | reference to `sys_ux_macroponent` | The macroponent that does the work in the browser. | `d98c3e14bdc2e01cc196c213497e1da5` (sn-record-list-data-broker) |
| `sys_ux_data_broker_proxy.operations` | string(8000) | A JSON array of the operations that a page can call. | see 5.4.6 |
| `sys_ux_data_broker_proxy.restricted_to_single_instance` | boolean, default `false` | Help text: "Mark single instance to keep only one instance of this data resource available per page macroponent". | `false` |

All rows are [PDI].

### 5.3.13 `sys_ux_macroponent_data_element_attribute`

This table tunes one data resource instance of one macroponent. It has one row on the test instance. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_macroponent_data_element_attribute.macroponent` | reference to `sys_ux_macroponent`, mandatory | The macroponent. | `c276387cc331101080d6d3658940ddd2` (Workspace App Shell) |
| `sys_ux_macroponent_data_element_attribute.data_element_id` | string(40) | The ID of the data resource instance. | `uxr_app_shell_data_source_1` |
| `sys_ux_macroponent_data_element_attribute.exclude_from_early_evaluation` | boolean, default `false` | No help text. | `true` |
| `sys_ux_macroponent_data_element_attribute.apply_to_macroponent` | boolean, default `false` | No help text. | `false` |
| `sys_ux_macroponent_data_element_attribute.priority` | integer, default `100` | No help text. | `100` |
| `sys_ux_macroponent_data_element_attribute.active` | boolean, default `true` | Turns the row on or off. | `true` |

We do not know what "early evaluation" does. [UNSURE]

## 5.4 Each kind of data broker, with real records

### 5.4.1 Transform

A transform data broker runs a script on the server. The script can use server APIs such as `GlideRecord`. [VID 8Q5gZMK_2Nk 0:49]

The script is a function with the name `transform`. It takes one argument. The argument holds the inputs by name. The return value is the output. [PDI]

The function must have the name `transform`. A function with no name gives the error "identifier expected". [VID KhySvnQ0j28 15:50]

The form of the record does not fill in the function for you. [VID tbjxRXdhYmI 3:51]

**Real record 1: a read.** `sys_ux_data_broker_transform` `910e99a5432211108b2b53c5abb8f242`. [PDI]

| Field | Value |
|---|---|
| `name` | `Look Up Table Extensions` |
| `api_name` | `global.Look Up Table Extensions` |
| `description` | `Retrieve the tables that extend the input table` |
| `private` | `false` |
| `mutates_server_data` | `false` |
| `sys_scope` | `global` |

`script`:

```js
function transform(input) {
    return {
        tableExtensions: j2js(GlideDBObjectManager.get().getTableExtensions(input.table))
	};
}
```

`props`:

```json
[{"name":"table","label":"Table Name","description":"Table whose extensions you want to look up","readOnly":false,"fieldType":"table_name","mandatory":true}]
```

`output_schema`:

```json
[{"name":"tableExtensions","label":"Table extensions","description":"List of tables that extent the input table","readOnly":true,"fieldType":"array"}]
```

**Real record 2: a read in an application scope.** "Check for user roles", `api_name` `sn_sow.Check for user roles`. [PDI]

```js
function transform(input) {
	var output = {};
	var roles = (input.roles || "").split(",");
	if(roles && roles.length > 0) {
		var size = roles.length;
		for(var i = 0; i < size; i++) {
			if(roles[i]) { output[roles[i]] = gs.hasRole(roles[i]); }
		}
	}
	return output;
}
```

**Real record 3: a write.** "Update and Schedule One Time Delete Rule", `mutates_server_data` `true`. [PDI]

```js
function transform(input) {
	const rule = input.rule;
	return new OnetimeDeleteRuleManager().updateAndScheduleRule(rule);
}
```

`props`:

```json
[{"name":"rule","label":"Data Management Rule","readOnly":false,"mandatory":true,"fieldType":"json","defaultValue":{}}]
```

**Real record 4: the smallest one.** "Get Instance Name" from a GitHub application has no `props` and no `output_schema`. [GH]

```js
function transform(input) {
    return gs.getProperty('instance_name');
}
```

**Argument styles.** The 19 transform scripts in the ServiceNow Share files use three styles. [SHARE]

| Style | Count | Example |
|---|---|---|
| `function transform(input)` | 9 | above |
| `function transform(inputs)` | 5 | same, other argument name |
| destructured argument | 5 | `function transform({name, value})` |

A real destructured script. [SHARE]

```js
function transform({name, value}) {
	const lib = "Data Broker";
	const func = "Create / Update User Preference (Forge)";
	try{
		gs.getUser().savePreference(name, value);
	} catch (e) {
		gs.error(`${lib} ${func} - ${e}`);
		throw new Error(e);
	}
}
```

**A script with a query.** Two videos build the transform below. It reads the choices of one field and returns them as items for a dropdown. The text is rebuilt from captions, so small details can differ. [VID QrTc8PTOHmc 7:20] [VID Y8gfGxmj-zM 220:49]

```js
function transform(input) {
    var response = [];
    var gr = new GlideRecord('sys_choice');
    gr.addQuery('name', input.table_name);
    gr.addQuery('element', input.element);
    gr.orderBy('sequence');
    gr.query();
    while (gr.next()) {
        var json = {};
        json.id = gr.getValue('value');
        json.label = gr.getValue('label');
        response.push(json);
    }
    return response;
}
```

Its `props`, as the speakers read them. [VID QrTc8PTOHmc 4:33]

```json
[
  {"name": "table_name", "label": "Table name", "description": "", "readOnly": false, "fieldType": "string", "mandatory": true, "defaultValue": ""},
  {"name": "element", "label": "Element name", "description": "Element name", "readOnly": false, "fieldType": "string", "mandatory": true, "defaultValue": ""}
]
```

The page binds the dropdown items to `@data.dropdown_list.output`. [VID Y8gfGxmj-zM 220:49]

**What a transform can do.** A transform script can call a script include. [VID O4mu-BL92Yo 55:25]

A transform script can call an outside endpoint with `sn_ws.RESTMessageV2`. [VID jsnnARE95Io 10:53]

A transform can take the output of another data resource as an input. It then changes the shape of that output for a component. [VID tEdB-0AZzyU 16:13]

A script in an application scope cannot do everything. One ServiceNow Share application keeps "Switch App Scope" in scope `global` for that reason. Its script calls `gs.setCurrentApplicationId(appSysId)`. [SHARE]

The page in the application scope names that data broker by sys_id like any other. [SHARE]

A transform that the author did not build for a new filter may not let the page filter again. [VID Lmdcura6wz4 45:53]

**Where to change the shape of data.** One speaker names three places: a script on the property, a client script with a client state parameter, or the server. His rule: when every user of the data wants the same shape, do the work on the server. [VID 1GkjLg4exsU 2:39]

**Output path.** The return value of a transform is at `output`. A binding reads `@data.<id>.output`. For an object, it reads `@data.<id>.output.<key>`. [VID 3SgY8E6T7oA 6:16]

### 5.4.2 GraphQL

A GraphQL data broker sends one GraphQL document to the instance. A GraphQL data broker is for one query, not for a whole API. [VID 1GkjLg4exsU 28:32]

The inputs in `props` become the GraphQL variables. [PDI]

A query with arguments must use GraphQL variables such as `$page`. The data broker must list a property in `props` for each variable. [VID eOVuWMJaDrQ 54:13]

One GraphQL document can hold several queries. [VID xEb6-E0Xk1w 43:30]

**Type `query`, a read.** "Get Help Request Eligibility", `api_name` `global.Get Help Request Eligibility`, `mutates_server_data` `false`. [PDI]

```graphql
query ($interaction_id: String!) {
  now { helpRequest { helpRequestEligibility(interaction_id: $interaction_id) {
        canRequestHelp canCancelHelp helpRequestedId
        additionalData { helpRequestedOnInteraction assignedTo } } } }
}
```

`props`:

```json
[{"name":"interaction_id","label":"Interaction ID","description":"Interaction sys id of the current record","fieldType":"string","mandatory":true}]
```

**Type `query`, a write.** "Update Multiple Records", `sys_id` `43f97dd2770300108d070d74c81061c2`, `mutates_server_data` `true`. [PDI]

```graphql
mutation($table: String!, $query: String!, $templateFields: String) {
  GlideUXFMutation_Mutation {
    update(table: $table,
      query: $query,
      template: $templateFields) {
			error
    }
  }
}
```

The field `type` stays `query` when the text is a mutation. The flag `mutates_server_data` marks the write. [GH] [PDI]

**Type `script`.** The script gets two values: `query` and `inputs`. The default script of the field is this. [PDI]

```js
(function buildQuery(query, inputs) {
	var qb = new GraphQLQueryBuilder(query, inputs);
	// return appropriate query here
	return qb;
})(query, inputs);
```

The platform data brokers for records use one method call each. [PDI]

| Data broker | `sys_id` | `mutates_server_data` | Call in `script` |
|---|---|---|---|
| GlideRecord Query | `54e9c8d25310101024e5ddeeff7b12db` | `false` | `query.appendRecordQuery(inputs);` |
| GlideRecord Collection Query | `21f155c65310101024e5ddeeff7b1210` | `false` | `query.appendRecordsQuery(inputs);` |
| Aggregation Query | `546cccd25310101024e5ddeeff7b123b` | `false` | `query.appendAggregateQuery(inputs);` |
| Create Record | `beda4252770300108d070d74c810618f` | `true` | `query.appendInsertMutation(inputs);` |
| Update Record | `9b4b978353211010cbc2ddeeff7b1245` | `true` | `query.appendUpdateMutation(inputs);` |
| Delete Record | `00cd9b8353211010cbc2ddeeff7b1205` | `true` | `query.appendDeleteMutation(inputs);` |

A full real script, from "Create Record". [PDI]

```js
(function buildQuery(query, inputs) {	
	query.appendInsertMutation(inputs);
})(query, inputs);
```

**A GraphQL data broker for your own API.** An application can ship a scripted GraphQL API and a data broker that calls it. [GH]

```
name = Save Menu ; api_name = x_759224_menu_bu_0.Save Menu ; type = query ; mutates_server_data = true ; use_record_domain = false ; private = false
```

```json
[{"name":"sys_id","label":"Sys ID","description":"The sys_id of the UX Page Property","fieldType":"string","mandatory":true},
 {"name":"json","label":"JSON","description":"The JSON to set the UX Page Property value to","fieldType":"string","mandatory":true}]
```

```graphql
mutation ($sys_id: String!, $json: String!) {
	x759224MenuBu0 { menuBuilder { saveMenu(sys_id: $sys_id, json: $json) } }
}
```

The query names the application namespace first and the schema namespace second. Here they are `x759224MenuBu0` and `menuBuilder`. [GH]

The application namespace is the scope name in camel case with no underscores. [VID h81gYV03wCE 26:15]

The same application ships these records for the API. [GH]

| Table | What the row holds |
|---|---|
| `sys_graphql_schema` | `application_namespace`, `namespace`, the `schema` text, `requires_authentication`, `requires_snc_internal_role`, `requires_acl_authorization` |
| `sys_graphql_resolver` | A script that returns the data. It reads arguments with `env.getArguments()`. |
| `sys_graphql_resolver_mapping` | `path`, such as `Mutation:saveMenu` or `Query:getMenus` |

The resolver mapping has a path such as `Query:getLeaderboard`. One resolver can serve several fields. [VID h81gYV03wCE 4:17]

Speakers met these errors and limits in a scripted GraphQL schema. [VID h81gYV03wCE 9:26] [VID 1GkjLg4exsU 18:17]

- A field with no arguments must not have empty parentheses `()`. The error text starts with "expected Name, found".
- If the `schema { }` block names `mutation: Mutation`, the type `Mutation` must exist.
- The number type is `Int`, not `Integer`.
- The character `!` after a type means that the value cannot be null.
- The schema namespace must be unique in the application namespace.
- A field that returns an object type needs a selection of sub-fields in the query.
- The field names of a type must match the property names of the object that the resolver returns. The directive `@source(value: "...")` maps a different name.

**A page with no login.** One team could not use the platform data resources on a public page. They wrote a scripted GraphQL API and cleared **Requires authentication** on the schema. [VID h81gYV03wCE 11:08] [VID eOVuWMJaDrQ 20:53]

**Output path.** The output of a GraphQL data broker has the shape of the query. A binding reads `@data.<id>.output.data.<application namespace>.<schema namespace>.<field>`. [VID h81gYV03wCE 41:05]

For a query on `GlideRecord_Query`, the rows are at `output.data.GlideRecord_Query.<table>._results`. [VID xEb6-E0Xk1w 48:41]

**A full stored example of that path.** The GraphQL tutorial application ships the data broker "Student and Incidents". Its sys_id is `f93203ed2fe091109622bcb62799b66e`. [GH]

| Field | Value |
|---|---|
| `api_name` | `x_530453_gqlt.Student and Incidents` |
| `description` | `Get a student record with an array of Incidents included.` |
| `type` | `query` |
| `mutates_server_data` | `false` |
| `private` | `false` |
| `use_record_domain` | `false` |
| `output_schema` | empty |

`props`:

```json
[{"name":"studentSysId","label":"Student Sys Id","description":"Student's Sys ID","readOnly":false,"fieldType":"string","mandatory":true,"defaultValue":""}]
```

`query`:

```graphql
query ($studentSysId: ID!) {
	x530453Gqlt {
		university {
			getStudent(id: $studentSysId) {
				id
				name
				email
				phone
				city
				state
				incidents {
					id
					number
					shortDescription
				}
			}
		}
	}
}
```

The field `script` of this row still holds the default script, though `type` is `query`. [GH]

The schema row in `sys_graphql_schema` has `application_namespace` `x530453Gqlt` and `namespace` `university`. It has `requires_authentication` `true`, `requires_snc_internal_role` `true` and `requires_acl_authorization` `false`. [GH]

The page "Repeater Example" of the same application uses the data broker. This is its whole `data` array. [GH]

```json
[{"definition":{"id":"f93203ed2fe091109622bcb62799b66e","type":"GRAPHQL"},"elementId":"student_and_incidents_1","elementLabel":"Student and Incidents 1","eventMappings":[],
  "inputValues":{"studentSysId":{"type":"CONTEXT_BINDING","binding":{"address":["studentSysId"],"category":"props"}}},"readEvaluationMode":"EAGER"}]
```

Two components on that page bind to the output. These are the stored addresses. [GH]

```json
["student_and_incidents_1", "output", "data", "x530453Gqlt", "university", "getStudent", "name"]
["student_and_incidents_1", "output", "data", "x530453Gqlt", "university", "getStudent", "incidents"]
```

The first address is the value of the property `headingName` of a card. The second is the value of the key `repeatWith` of a repeater node. [GH]

Inside the repeater, two texts use `REPEATER_ITEM_BINDING` with the category `value`. Their addresses are `["number"]` and `["shortDescription"]`. [GH]

So the stored address has the same parts as the path in the video: the ID, `output`, `data`, the two namespaces and the field. [GH]

**Why speakers prefer GraphQL.** The product team recommends GraphQL data resources for most work. A transform "can do anything" and is as fast as your script. [VID KhySvnQ0j28 7:31]

With GraphQL the page asks only for the fields that it needs. The server does not run resolvers for the other fields. [VID h81gYV03wCE 3:26]

A platform mutation can have inputs that no document lists. "Insert Knowledge Comment" takes the comment text, the article sys_id and a parent ID. In one test, the server did not save the comment when the parent ID was missing, and the page showed no error. [VID 8oltOmJFqLc 0:53]

### 5.4.3 REST

A REST data broker calls a REST endpoint on the same instance. [VID 8Q5gZMK_2Nk 0:49]

Inputs go into the URL, the parameters or the body with two braces around the input name: `{{name}}`. [PDI] [SHARE]

**Real record 1: GET with parameters.** "Run Code Search", `api_name` `x_1738992_forge.Run Code Search`. [SHARE]

| Field | Value |
|---|---|
| `api_url` | `/api/sn_codesearch/code_search/search` |
| `http_method` | `GET` |
| `request_body` | empty |
| `mutates_server_data` | `false` |
| `private` | `false` |
| `output_schema` | empty |

`parameters` (first three of the array):

```json
[{"name":"search_group","value":"{{searchGroup}}"},{"name":"term","value":"{{searchTerm}}"},{"name":"current_app","value":"{{currentApp}}"}]
```

**Real record 2: GET with an input in the path.** [GH]

```
api_url = /api/now/table/sys_user/{{sys_id}}
parameters = sysparm_fields=first_name,last_name,email,user_name,sys_id
```

Here `parameters` is a plain query string, not a JSON array. Both forms occur. [GH] [PDI]

**Real record 3: POST with a body.** "Process NextForm Data". [GH]

```
api_name = x_snc_nf.Process NextForm Data ; name = Process NextForm Data
api_url = /api/x_snc_nf/nextform/process ; http_method = POST ; mutates_server_data = true ; private = false
props = [{ "name": "nextform_id", "label": "NextForm Sys ID", "fieldType": "string", "mandatory": true }, { "name": "nextform_data", "fieldType": "json", "mandatory": true }]
request_body = { "nextform_id": "{{nextform_id}}", "nextform_data": {{nextform_data}} }
schema_version = 1.0.0
```

The author puts quotes around a string input. The author puts no quotes around a `json` input. [GH]

**Real record 4: a platform POST.** "Create Experience Artifacts" in scope `sn_ace` calls `POST /api/now/uxframework/experiences`. [PDI]

```json
{"name":"{{name}}","appShellUI":"{{appShellUI}}","path":"{{urlPath}}","homepage":"home","roles":[]}
```

One speaker advises a REST data broker only when a scripted REST API already exists. For other work he uses a transform. [VID C22oSsk5kNw 0:07]

**Outside endpoints.** Two speakers say that the REST data broker is only for endpoints inside the instance. They use a transform for outside endpoints. [VID 3SgY8E6T7oA 0:00] [VID jsnnARE95Io 1:42]

We did not test that claim. The table `sys_ux_data_broker_rest_external` exists but has no rows. [UNSURE]

**Output path.** A script reads the output of a REST data broker at `api.data.<id>.output`. [PDI]

### 5.4.4 Scriptlet

A scriptlet data broker has the same function form as a transform. It has only the field `script`. [PDI]

The platform scriptlets do not call Glide APIs. They use a global object named `scriptlet` to log. [PDI]

```js
var envLogger = scriptlet;
envLogger.print("Get Results transform error: invalid input for property " + key + " (type: " + typeof(key) + ")");
```

**Real record.** "GlideRecord Query Results Scriptlet", `sys_id` `49595ad153131010c495ddeeff7b1225`, `private` `true`. [PDI]

Its description says: "Returns the _results property from the GlideRecord_Query GraphQL response. Not exposed to UIB currently - only used in composite brokers." [PDI]

`props`:

```json
[
  {"name":"query","label":"Query result","description":"Query result from GraphQL GlideRecord Query","readOnly":false,"fieldType":"object","mandatory":true,"defaultValue":""},
  {"name":"first","label":"First","description":"Take the first item from arrays of length 1","readOnly":false,"fieldType":"boolean","mandatory":true,"defaultValue":true}
]
```

`script`:

```js
function transform(input) {
	var envLogger = scriptlet;	
	
	// depth first search for _results array field
	function _recursFindKey(obj, key) {
		if (typeof(obj) !== "object" || typeof(key) !== "string") {
			envLogger.print("Get Results transform error: invalid input for property " + key + " (type: " + typeof(key) + ")");
			return null;
		}
		for (var k in obj) {
			if (k == key) 
				return obj[k];
			
			var child = obj[k];
			if (typeof(child) !== 'object')
				continue;
			
			var result = _recursFindKey(child, key);
			if (result != null)
				return result;
		}
		return null;
	}
	
	var results = _recursFindKey(input.query, "_results");
	if (!results)
		return [ "Get Results transform error: invalid input param. Expected to find property '_results'" ];
	
	// un pack first item if array length == 1
	if (results.length == 1 && input.first == true) {
		var result = results[0];
		var tableMetadata = _recursFindKey(input.query, "_table_metadata");
		if (tableMetadata)
			result["_table_metadata"] = tableMetadata;
		return result;
	}
	
	return results;
}
```

**Where a scriptlet runs.** The sources do not agree.

- Two videos say that a scriptlet is plain client-side JavaScript. [VID 8Q5gZMK_2Nk 0:49] [VID cGrj_NuyAX0 11:54]
- One scriptlet in a GitHub application calls `gs.getProperty`, which is a server API. That record is a deleted record in the repository. [GH]
- The platform scriptlets use no server API. [PDI]

Test UIBT-129 tested where a scriptlet runs. [TEST] It runs on the server, in a closed scope with no Glide API.

- The test scriptlet saw `typeof window`, `document`, `gs` and `GlideRecord` as `undefined`.
- The error text for `window.location` was `ReferenceError: "window" is not defined.` That is the wording of the server script engine, not of a browser.
- The page load sent `POST /api/now/uxf/databroker/exec`.
- The result is under `output`: `@data.scriptlet_1.output.upper` held the value, and `@data.scriptlet_1.upper` was empty.

So the two videos are right that a scriptlet is plain JavaScript. They are wrong about the place: it does not run in the browser. The videos may be out of date. A scriptlet that calls `gs.getProperty` would fail on dev435256. [TEST]

The stored `data` entry of the test:

```json
{"definition":{"id":"<sys_ux_data_broker_scriptlet sys_id>","type":"SCRIPTLET"},
 "inputValues":{"text":{"type":"JSON_LITERAL","value":"<text>"}}}
```

The exact bodies are in `tests/uibt/UIBT-129/records.json`.

A scriptlet is most often the second step of a composite data broker. [VID 8Q5gZMK_2Nk 0:49]

### 5.4.5 Composite

A composite data broker joins several data brokers into one. One inner data broker runs, and its output is the input of the next. [VID 8Q5gZMK_2Nk 0:49]

The usual pattern is one fetch and one step that changes the shape. [VID O4mu-BL92Yo 15:48]

`data_drivers` is a JSON object. Each key is the ID of one inner step, named a driver. [PDI]

| Key in one driver | What it holds |
|---|---|
| `definition.id` | The sys_id of the inner data broker. |
| `definition.type` | `GRAPHQL`, `SCRIPTLET`, `TRANSFORM` and so on. |
| `elementId` | The ID of the driver. It is the same as the key. |
| `elementLabel` | A label for the driver. |
| `inputValues` | One typed value for each input of the inner data broker. |

Two value types exist only inside a composite data broker. [PDI] [GH]

| `type` | Meaning | Example |
|---|---|---|
| `BROKER_INTERNAL_INPUT_BINDING` | An input of the composite itself. | `{"type":"BROKER_INTERNAL_INPUT_BINDING","binding":{"address":["table"]}}` |
| `BROKER_INTERNAL_STATE_BINDING` | The output of another driver. | `{"type":"BROKER_INTERNAL_STATE_BINDING","binding":{"address":["recordQuery","output"]}}` |

A driver can also take a fixed value with `JSON_LITERAL`. [PDI]

`output_properties` is a JSON array. Each entry names one output and the driver that gives it. [PDI]

```json
{ "name": "result", "label": "Result", "description": "Result", "origin": { "type": "data", "id": "result" } }
```

**Real record: "Look up a single record".** `sys_ux_data_broker_composite` `9664d48053461010cbc2ddeeff7b128e`. [PDI]

![The three drivers of the composite data broker "Look up a single record".](../diagrams/ch05-composite-lookup.svg)

`data_drivers` (white space reduced):

```json
{
  "recordQuery": {
    "definition": { "id": "54e9c8d25310101024e5ddeeff7b12db", "type": "GRAPHQL" },
    "elementId": "recordQuery",
    "inputValues": {
      "table": { "type": "BROKER_INTERNAL_INPUT_BINDING", "binding": { "address": [ "table" ] } },
      "recordId": { "type": "BROKER_INTERNAL_INPUT_BINDING", "binding": { "address": [ "recordId" ] } },
      "returnFields": { "type": "BROKER_INTERNAL_INPUT_BINDING", "binding": { "address": [ "returnFields" ] } },
      "returnTableMetadata": { "type": "BROKER_INTERNAL_INPUT_BINDING", "binding": { "address": [ "returnTableMetadata" ] } },
      "returnFieldMetadata": { "type": "BROKER_INTERNAL_INPUT_BINDING", "binding": { "address": [ "returnFieldMetadata" ] } }
    },
    "elementLabel": "Record Query"
  },
  "result": {
    "definition": { "id": "49595ad153131010c495ddeeff7b1225", "type": "SCRIPTLET" },
    "elementId": "result",
    "inputValues": {
      "query": { "type": "BROKER_INTERNAL_STATE_BINDING", "binding": { "address": [ "recordQuery", "output" ] } },
      "first": { "type": "JSON_LITERAL", "value": true }
    },
    "elementLabel": "Result"
  },
  "items": {
    "definition": { "id": "11e9dad153131010c495ddeeff7b1283", "type": "SCRIPTLET" },
    "elementId": "items",
    "inputValues": {
      "query": { "type": "BROKER_INTERNAL_STATE_BINDING", "binding": { "address": [ "recordQuery", "output" ] } },
      "labelField": { "type": "JSON_LITERAL", "value": "label" },
      "idField": { "type": "JSON_LITERAL", "value": "value" },
      "valueField": { "type": "JSON_LITERAL", "value": "displayValue" }
    },
    "elementLabel": "Items"
  }
}
```

`output_properties`:

```json
[
  { "name": "result", "label": "Result", "description": "Result", "origin": { "type": "data", "id": "result" } },
  { "name": "items", "label": "Items", "description": "Items", "origin": { "type": "data", "id": "items" } }
]
```

`operations` is empty on this record. [PDI]

**A composite with operations.** Only one composite data broker on the test instance has a value in `operations`. It is "Visual Board Mutation Composite Data Broker", `api_name` `sn_vtb.Visual Board Mutation Composite Data Broker`. It has 15 operations. [PDI]

Each operation names an inner data broker and maps the event payload to its inputs. [PDI]

```json
{"name":"ADD_CARD","type":"broker",
 "eventProperties":[{"name":"boardId","label":"Board id","fieldType":"string","readOnly":false,"mandatory":true,"description":"Board id"}],
 "targetActionType":"GRAPHQL",
 "targetActionId":"60252b28b7b61010ad44ea56ee11a9ee",
 "targetActionInputValues":{"createCardInput":{"type":"MAP_CONTAINER","container":{
   "boardId":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["boardId"]}},
   "taskId":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["taskId"]}}}}}}
```

We shortened the example. The real `eventProperties` array has six entries and the real container has six keys. [PDI]

| Key of one operation | What it holds |
|---|---|
| `name` | The operation name that a page can call. |
| `type` | `broker` on all 15 operations. |
| `eventProperties` | The inputs of the operation, in the same form as `props`. |
| `targetActionType` | The type of the inner data broker, here `GRAPHQL`. |
| `targetActionId` | The sys_id of the inner data broker. |
| `targetActionInputValues` | Typed values that map the payload to the inputs of the inner data broker. |

All rows are [PDI].

**A deeper address.** A `BROKER_INTERNAL_STATE_BINDING` can point at a value deep inside the output of a driver. "EVAM Data Resource" uses this address. [PDI]

```json
["compositeQueryMeta", "output", "data", "GlideCompositeDataMetadata_Query", "getMetadata"]
```

**A composite in a customer application.** One GitHub application ships a composite with one GraphQL driver and one scriptlet driver. [GH]

```json
{ "vehicleQuery": { "definition": { "id": "417d275887a15550bf924085dabb3553", "type": "GRAPHQL" }, "elementId": "vehicleQuery",
    "inputValues": { "vehicleSysId": { "type": "BROKER_INTERNAL_INPUT_BINDING", "binding": { "address": [ "vehicleSysId" ] } } } },
  "vehicle": { "definition": { "id": "a1727c3087ad9550bf924085dabb350b", "type": "SCRIPTLET" }, "elementId": "vehicle",
    "inputValues": { "vehicleGQL": { "type": "BROKER_INTERNAL_STATE_BINDING", "binding": { "address": [ "vehicleQuery", "output" ] } } } } }
```

```json
[ { "name": "vehicle", "label": "Vehicle", "origin": { "type": "data", "id": "vehicle" } } ]
```

**A composite with four drivers.** The help desk portal application ships "EVAM data API with catalogId parameter binding". It copies the platform composite "EVAM Data Resource" (see 5.13.10) and adds one step. [GH]

| Driver | Inner data broker | `definition.type` | Inputs |
|---|---|---|---|
| `compositeQueryMeta` | Fetch EVAM Metadata (`83b97b30773300108d070d74c81061f7`) | `GRAPHQL` | `evamDefinitionId` from the composite input |
| `compositeMetaWithCatalogParameterBinding` | Transform metadata to add catalog filter (in the application) | `TRANSFORM` | `graphqlData` from `["compositeQueryMeta","output"]`; `catalogSysId` from the composite input |
| `compositeDataEntities` | Fetch EVAM Data (`eaafa603773300108d070d74c81061b6`) | `GRAPHQL` | `evamMetadata` from `["compositeMetaWithCatalogParameterBinding","output"]`; `pageNumber`, `pageSize`, `pageCursor` from the composite inputs |
| `compositeDataViews` | Bind data to component prop (`7b652701773300108d070d74c81061b8`) | `TRANSFORM` | `graphqlData` from `["compositeDataEntities","output"]` |

All rows are [GH].

So a composite in an application scope can mix platform data brokers and its own data brokers. A transform can be a middle driver. [GH]

The `output_properties` of that composite. [GH]

```json
[ { "name": "compositeDataViews", "label": "Composite Data", "description": "Stream of data objects from composite sources", "origin": { "type": "data", "id": "compositeDataViews" } } ]
```

The script of the middle driver. It adds a condition to one data source of the EVAM metadata. [GH]

```js
function transform(input) {

	var compositeMetadata = input
		.graphqlData
		.data
		.GlideCompositeDataMetadata_Query
		.getMetadata;
	var END_QUERY = '^EQ';
	var AND = '^';
	compositeMetadata.datasources.map(function(source) {
		if (source.table === 'sc_2_sc') {
			var catalogFilter = 'sc_cat_item=' + input.catalogSysId + END_QUERY;
			source.query = source.query? new String(source.query).replace(END_QUERY, "") + AND + catalogFilter : catalogFilter;
		}
	});
	
	return compositeMetadata;
}
```

The script shows the shape of the metadata. It has a `datasources` array. Each data source has `table` and `query`. [GH]

**Output path.** Each name in `output_properties` is a key of the output. A binding reads `@data.<id>.<output name>`, for example `@data.lookup_record_1.result`. [DOC] [PDI]

### 5.4.6 Proxy (the "Client state" type)

A proxy data broker points at a macroponent that runs in the browser. Ten of the 13 macroponents have the category `client_state_data_broker`, with the label "Data Broker Proxy". The other three have the category `component`. [PDI]

On a page, the type token of a proxy data broker is `CLIENT_STATE`. [PDI] The builder writes this token for Service Catalog Glide Form, AMB Watcher and Record Watcher (test UIBS-07). [TEST] The proxy "Client Information" was not added in that test. [UNSURE] The builder still writes every input of these entries, for example 11 keys for Service Catalog Glide Form, although `props` is empty on the proxy row. Where it reads them is open (5.17, point 12). [TEST]

`operations` is a JSON array. Each entry maps one operation name to an event that the macroponent handles. [PDI]

```json
[
  { "type": "DELEGATE", "name": "SUBSCRIBE",
    "delegate": { "handledEventApiName": "sn_record_watcher.RECORD_WATCHER#SUBSCRIBE" } },
  { "type": "DELEGATE", "name": "UNSUBSCRIBE",
    "delegate": { "handledEventApiName": "sn_record_watcher.RECORD_WATCHER#UNSUBSCRIBE" } }
]
```

That value is from "Record Watcher", `sys_id` `bba46ec077223010f5025df90f5a9920`. Its macroponent is "Component Data Broker for Record Watcher". [PDI]

The `props` field of "Record Watcher" and of "Glide Form" is empty. [PDI]

Pages still store inputs for them. For "Record Watcher" the stored input keys are `table`, `filterConditions` and `subscribe`. [SHARE]

The macroponent declares exactly those input names (read-only case UIBT-135). [PDI] "Component Data Broker for Record Watcher" (`29e2794f8a83b8d100ad48cae37c62e9`) has the `category` `client_state_data_broker`. Its `props` are `table`, `filterConditions`, `subscribe` (all mandatory) and `subscription`. Its `root_component_config` maps each one to `@context/<name>`. [PDI] "Glide Form" points to "Component Data Broker for Form" (`d8df214579298b9e2b995730cb53b9e3`), which has 34 props. [PDI] Nobody watched the editor read its input list from there. [UNSURE]

The 13 proxy data brokers on the test instance. [PDI]

| Name | `api_name` | Macroponent (`sys_ux_macroponent.name`) | Macroponent category | `restricted_to_single_instance` | Operations |
|---|---|---|---|---|---|
| Record Watcher | `sn_record_watcher.Record Watcher` | Component Data Broker for Record Watcher | `client_state_data_broker` | `false` | 2 |
| AMB Watcher | `sn_uibtk_api.AMB Watcher` | sn-uibtk-amb-watcher-proxy | `component` | `false` | 0 |
| Meeting Watcher | `sn_mtg_watcher.Meeting Watcher` | Component Data Broker for Meeting Watcher | `client_state_data_broker` | `false` | 2 |
| Glide Form | `sn_now_record_form.Glide Form` | Component Data Broker for Form | `client_state_data_broker` | `true` | 57 |
| Service Catalog Glide Form | `global.Service Catalog Glide Form` | Component Data Broker for Catalog Item | `client_state_data_broker` | `true` | 0 |
| Record List CSDB | `com.glide.ux.list.Record List Data Broker` | sn-record-list-data-broker | `component` | `false` | 66 |
| List Navigation Information | `com.glide.ux.list.List Navigation Information` | sn-list-navigation-client | `component` | `true` | 0 |
| Client Information | `sn_canvas_core.Client Information` | Client Information CSDB | `client_state_data_broker` | `true` | 0 |
| Chrome State For App Shell UI | `sn_canvas_chrome.Chrome State For App Shell UI` | Component Data Broker For App Shell UI | `client_state_data_broker` | `true` | 0 |
| Playbook Data Broker | `sn_playbook_exp.Playbook Data Broker` | Playbook Data Broker | `client_state_data_broker` | `false` | 22 |
| Playbook Activity UI | `sn_playbook_exp.Playbook Activity UI` | Component Data Broker for a Playbook Activity UI | `client_state_data_broker` | `false` | 9 |
| Certificate Generator | `sn_app_skytale.Certificate Generator` | Component Data Broker for Certificate Generator | `client_state_data_broker` | `false` | 4 |
| Mobile app bridge | `sn_mobile_bridge.Mobile App Bridge` | Mobile app bridge | `client_state_data_broker` | `false` | 20 |

The last column is the number of entries in `sys_ux_data_broker_proxy.operations`. Every entry on these 13 rows has the type `DELEGATE`. The `props` field is empty on all 13 rows. [PDI]

AMB means Asynchronous Message Bus. It pushes record changes from the server to the browser. [PDI]

"Glide Form" has 57 operations. Every operation has the type `DELEGATE`. [PDI]

The operations map to events with three prefixes. [PDI]

| Prefix of `delegate.handledEventApiName` | Operations | Example |
|---|---|---|
| `sn_now_record_form.GFORM#` | 40 | `SET_VALUE`, `SAVE`, `VALIDATE` |
| `sn_now_record_form.SN_FORM_DATA_CONNECTED#` | 16 | `EXECUTE_UI_ACTION`, `QUERY_CHANGED`, `SET_RELATED_LISTS` |
| `sn_now_record_form.GFORM_EXTEND#` | 1 | `SET_SECTION_EXPANDED` maps to `sn_now_record_form.GFORM_EXTEND#SECTION_EXPANDED_STATE_CHANGED` |

The 16 operations with the second prefix are `SET_SECTION_EXPANDED_USER_PREF`, `EXECUTE_UI_ACTION`, `CLOSE_OPENED_MODAL`, `SET_TRANSACTION_SCOPE`, `CLEAR_TRANSACTION_SCOPE`, `QUERY_CHANGED`, `REFRESH_ACTION_BAR`, `CLIENT_SCRIPT_EXECUTION_REQUESTED`, `RELATED_LIST_FETCH_SUCCEEDED`, `RELATED_LIST_COUNT_UPDATED`, `TIME_WORKED_FIELD_UPDATED`, `ATTACHMENT_PREVIEW_REQUESTED`, `ATTACHMENT_DOWNLOAD_REQUESTED`, `ATTACHMENT_UPLOAD_REQUESTED`, `MRA_ASNYC_FLOW_LISTENER` and `SET_RELATED_LISTS`. [PDI]

The 57 operation names are these. [PDI]

`SET_VALUE`, `CLEAR_VALUE`, `ADD_INFO_MESSAGE`, `ADD_WARNING_MESSAGE`, `ADD_ERROR_MESSAGE`, `CLEAR_MESSAGE`, `CLEAR_MESSAGES`, `ADD_FORM_MESSAGE`, `CLEAR_FORM_MESSAGES`, `REMOVE_FORM_MESSAGE`, `CLEAR_ALL_FORM_MESSAGES`, `SHOW_FIELD_MESSAGE`, `HIDE_FIELD_MESSAGE`, `HIDE_ALL_FIELD_MESSAGES`, `SHOW_RELATED_LISTS`, `HIDE_RELATED_LISTS`, `SHOW_RELATED_LIST`, `HIDE_RELATED_LIST`, `SET_VISIBLE`, `SET_READ_ONLY`, `SET_MANDATORY`, `RELOAD`, `SAVE`, `SUBMIT`, `CLEAR_OPTIONS`, `ADD_OPTION`, `REMOVE_OPTION`, `ADD_DECORATION`, `REMOVE_DECORATION`, `SET_LABEL`, `SET_FIELD_PLACEHOLDER`, `SET_SECTION_DISPLAY`, `SET_USER_VALUE`, `TOGGLE_ANNOTATIONS`, `SET_FIELD_INVALID`, `APPLY_TEMPLATE_VALUE`, `SET_SECTION_EXPANDED`, `SET_SECTION_EXPANDED_USER_PREF`, `EXECUTE_UI_ACTION`, `CLOSE_OPENED_MODAL`, `SET_TRANSACTION_SCOPE`, `CLEAR_TRANSACTION_SCOPE`, `QUERY_CHANGED`, `REFRESH_ACTION_BAR`, `CLIENT_SCRIPT_EXECUTION_REQUESTED`, `RELATED_LIST_FETCH_SUCCEEDED`, `RELATED_LIST_COUNT_UPDATED`, `TIME_WORKED_FIELD_UPDATED`, `ATTACHMENT_PREVIEW_REQUESTED`, `ATTACHMENT_DOWNLOAD_REQUESTED`, `ATTACHMENT_UPLOAD_REQUESTED`, `VALIDATE`, `MRA_ASNYC_FLOW_LISTENER`, `SET_RELATED_LISTS`, `UPDATE_UI_ACTION`, `ADD_AI_DECORATIONS`, `REMOVE_AI_DECORATIONS`.

The script reference documents these as methods of a form data resource, for example `addInfoMessage`, `addOption`, `executeUiAction` and `showFieldMessage`. [DOC]

The official documents say: "Only one GlideForm is supported per page in UI Builder." [DOC]

**Output path.** The output keys of a proxy data broker come first after the ID. There is no `output` key in between. [GH]

The list page of the Cafeteria application shows this. The list component reads the proxy data broker "List Navigation Information" with these stored bindings. [GH]

```json
"table":   {"binding": {"address": ["list_navigation_information", "listMenuData", "table"]},      "type": "DATA_OUTPUT_BINDING"},
"columns": {"binding": {"address": ["list_navigation_information", "listMenuData", "columns"]},    "type": "DATA_OUTPUT_BINDING"},
"query":   {"binding": {"address": ["list_navigation_information", "listMenuData", "conditions"]}, "type": "DATA_OUTPUT_BINDING"}
```

The output `listMenuData` holds the values of the selected `sys_ux_list` row. `listMenuData.table` is `sys_ux_list.table`. `listMenuData.columns` is `sys_ux_list.columns`. `listMenuData.conditions` is `sys_ux_list.condition`. [GH]

The same page binds 38 `hide*` properties of the list to `listMenuData` in the same way. Chapter 9 covers `sys_ux_list`. [GH]

The proxy data broker also fires its own event. The page maps the event `PROPERTY_CHANGED` of `list_navigation_information` to a client script. [GH]

### 5.4.7 Rows in the base table

Two rows have the class `sys_ux_data_broker` itself. They are "SOW - Announcements set total records" and "Fetch Promin Project Playbook Status". [PDI]

The first has `props` but no script. We do not know why these rows are in the base table. [UNSURE]

### 5.4.8 Controllers as data resources

A controller is a data resource that holds data and event logic. It makes component presets work. [DOC]

A page stores a controller in the same `data` array, with `definition.type` `CONTROLLER`. The `definition.id` is a `sys_ux_controller` sys_id. [PDI] [GH]

Chapter 8 covers the controller tables.

## 5.5 Access control for data brokers

### 5.5.1 The ACL row

No data broker table has an ACL field. A separate ACL row controls access to each data broker. [PDI]

![How a page, a data broker and its ACL point at each other.](../diagrams/ch05-page-to-broker.svg)

| Field | Value for a data broker ACL | Evidence |
|---|---|---|
| `sys_security_acl.type` | `6d9c40e9531210101cb3ddeeff7b12f6`, the `sys_security_type` row with the name `ux_data_broker` | [PDI] [SHARE] [SDK] |
| `sys_security_acl.operation` | `execute` | [PDI] |
| `sys_security_acl.name` | The sys_id of the data broker | [PDI] |
| `sys_security_acl.active` | `true` | [PDI] |
| `sys_security_acl.admin_overrides` | `true` on 1322 rows, `false` on 108 | [PDI] |
| `sys_security_acl.decision_type` | `allow` on 1404 rows, `deny` on 26 | [PDI] |
| `sys_security_acl.advanced` | `true` on 37 rows; then `script` decides | [PDI] |
| `sys_security_acl.security_attribute` | No named attribute on 1253 rows; `UserIsAuthenticated` on 151; `HasUDCBasicRead` on 12; `sn_studio_commons__HasUserLoggedIn` on 5; `isUIBuilderUser` on 3; six other rows | [PDI] |

The roles are in `sys_security_acl_role`. Each row links one ACL (`sys_security_acl_role.sys_security_acl`) to one role (`sys_security_acl_role.sys_user_role`). [PDI]

The test instance has 1429 ACL rows with type `ux_data_broker` and operation `execute`. It has one with operation `read`. [PDI]

The ACL is most often in the scope of the application that owns the data broker. Another application can add its own ACL for the same data broker. The ACL for "Look up a single record" in 5.5.3 is in scope `sn_fdih_dashboards`, and the data broker is in scope `global`. [PDI]

The one ACL with operation `read` is also in scope `sn_fdih_dashboards`. [PDI] In test UIBT-27 a `read` ACL did not let any user run the data broker (section 5.5.4). [TEST]

### 5.5.2 Which data brokers have an ACL

| Class | Rows with one or more ACL | Rows in the class |
|---|---|---|
| `sys_ux_data_broker_transform` | 1293 | 1303 |
| `sys_ux_data_broker_graphql` | 22 | 229 |
| `sys_ux_data_broker_rest` | 17 | 146 |
| `sys_ux_data_broker_composite` | 17 | 47 |
| `sys_ux_data_broker_scriptlet` | 3 | 25 |
| `sys_ux_data_broker_proxy` | 1 | 13 |

All rows are [PDI].

So the execute ACL mainly controls access to transform data brokers. [PDI]

The platform data brokers "Create Record", "Update Record", "Delete Record" and "Look up multiple records" have no ACL row. [PDI]

Table ACLs protect the data of GraphQL data brokers. Test UIBT-128 proved it. [TEST] A GraphQL data broker on `incident` gave an empty list to users without `itil`, and rows to a user with `itil`. Field ACLs were not tested. [UNSURE]

Ten transform data brokers have no ACL row. We did not run them. Test UIBT-27 ran its own transform data broker with no ACL row. It failed for every user, also for `admin` (section 5.5.4). [TEST]

Every video that creates a transform says that it needs an ACL. Without one the data broker returns no data. [VID 4IXL7Ki2oxI 4:53] [VID tbjxRXdhYmI 8:31] Test UIBT-27 confirms this. [TEST]

The 20 data brokers in the ServiceNow Share files each ship with exactly one ACL. [SHARE]

51 transform data brokers in one GitHub application each have one ACL. [GH]

The help desk portal application has the same pattern as the test instance. Each of its 85 transform data brokers has one execute ACL of type `ux_data_broker`. Its 5 GraphQL and 5 composite data brokers have none. [GH]

The GraphQL tutorial application ships one GraphQL data broker and no ACL of type `ux_data_broker`. Its only ACL has the type `ux_route`. [GH]

So application authors ship GraphQL and composite data brokers with no execute ACL. [GH] We did not run those applications. Test UIBT-128 ran such data brokers of its own. [TEST]

- GraphQL and composite data brokers need no `ux_data_broker` ACL. They run for every user.
- An `execute` ACL on such a data broker is not enforced. A user without its role was not refused.
- A composite data broker fails with status 500 when an inner transform data broker refuses. The error is the error of the inner data broker.
- An `execute` ACL with no role, no script and no condition is open to every logged-in user.

Chapter 15, section 15.4.12, has the table of all nine cases.

The Cafeteria application has no data broker and no ACL of type `ux_data_broker`. Its pages use only platform data brokers. [GH]

### 5.5.3 Real ACL rows

| Data broker | ACL `sys_id` | How it allows | Evidence |
|---|---|---|---|
| Look Up Table Extensions (`910e99a5…`) | `3891a569432211108b2b53c5abb8f2d1` | `decision_type` `allow`, `admin_overrides` `true`, role `admin` | [PDI] |
| Check for user roles (`sn_sow`) | `dd02ed2177f11110ad2e53cf6b5a9944` | role `sn_sow.sow_user` | [PDI] |
| Check session user roles (`585971d1…`) | `81b0c611ff9032100856ffffffffff0d` | role `public`, `admin_overrides` `false` | [PDI] |
| Now DateTime (`5d461388…`) | `7527f25c53231010c495ddeeff7b12a2` | `advanced` `true`, script `gs.getSession().isLoggedIn();` | [PDI] |
| Data Driven Items (`8e8b6d63…`) | `6204f5a153131010c495ddeeff7b1200` | `advanced` `true`, script `gs.getSession().isLoggedIn();` | [PDI] |
| Look up a single record (`9664d480…`) | `30eaa3dd5b100110ab933520b881c792` | scope `sn_fdih_dashboards`, role `flow_designer` | [PDI] |

Other real ACL scripts. [PDI]

```js
answer = new global.OCCalendarUtils().canRead();
```

```js
var gr = new GlideRecordSecure('sys_user_group'); answer = gr.canRead();
```

```js
answer = gs.getSession().isLoggedIn(); if (!answer) { answer = gs.getProperty('glide.security.allow_unauth_roleless_acl', false); }
```

**Allow and deny pairs.** "Update and Schedule One Time Delete Rule" has two ACL rows with the same name. One has `decision_type` `allow`. The other has `decision_type` `deny`. Both list the roles `admin` and `data_mgmt_tools_admin`. [PDI]

**When the ACL denies.** A transform data broker returns the value of `acl_failure_result` when the ACL denies. That is what the help text of the field says. [PDI] With an empty field the output is empty, and the error is "ACL failed for data_broker with no defined failure result." (test UIBT-27). [TEST] Test UIBT-128 tested a filled field. [TEST]

- The refused user gets status 200 and no error, not 403.
- The JSON of the field is the `executionResult` itself. It has no `output` key. A normal answer has the shape `{"output":{...}}`. So a binding to `output.text` stays empty for the failure result.
- With no ACL row at all, the failure result comes back for everyone, also for `admin`.

```json
{"text":"T128 E failure result"}
```

That value was in `acl_failure_result` of the test data broker E, and it came back as `executionResult`. [TEST]

**How the ACL looks in an update set.** On the two `sys_update_xml` rows, the field `table` holds the ACL name. The ACL name is the data broker sys_id. [SHARE]

Newer files also carry these ACL fields: `decision_type` `allow`, `local_or_existing` `Local`, `applies_to`, `security_attribute` and `controlled_by_refs`. [SHARE]

Chapter 15 covers the other ACL types for pages and routes.

### 5.5.4 The test of the execute ACL (test UIBT-27)

Test UIBT-27 ran on 2026-11-28 on dev435256, with UI Builder 30.1.12. [TEST]
It imported one page and three transform data brokers by update set. The preview showed 0 problems.

| Data broker | ACL | `admin` | User with the role | User without the role |
|---|---|---|---|---|
| "UIBM T27 Broker A" | type `ux_data_broker`, operation `execute`, role `uibm_t27_role` | works | works | fails, status 403 |
| "UIBM T27 Broker B" | none | fails, status 403 | fails, status 403 | fails, status 403 |
| "UIBM T27 Broker C" | the same as A, but operation `read` | fails, status 403 | fails, status 403 | fails, status 403 |

So three rules hold on this instance. [TEST]

- An `execute` ACL with a role works for the role holder and for `admin`.
- A transform data broker with no ACL fails for everyone, also for `admin`.
- An ACL with the operation `read` fails for everyone, also for `admin`.

**The call.** The page runs all its data brokers in one call: `POST /api/now/uxf/databroker/exec/macroponent`. [TEST]
The HTTP status is 200 in every case. The body is multipart. It has one JSON part for each data resource.
Each part holds its own status. This is the part of a data broker that worked:

```json
{"pipelineId":"t27_a_1","evaluationId":"PrHRx","evaluation":[{"executionResult":
 {"output":{"text":"T27 broker A ran for the T27 page as admin"}},
 "errors":[],"status":200,"parentResourceId":null,"executionTime":1,
 "sysId":"8a6a554a7204ff711cf5d685108d59ef"}]}
```

A refused part has `"executionResult":{}`, `"status":403` and this entry in `errors`: "ACL failed for data_broker with no defined failure result."
The text names the field `sys_ux_data_broker_transform.acl_failure_result`. All three test data brokers left that field empty.

The call `/api/now/uxf/databroker/exec` is a different call. The app shell sends it for the page properties. It answers 200 with `uxPropertiesAndAuthRoutes`. [TEST]

**What the user sees.** A refused data broker gives an empty output. A heading that binds the output showed only its fixed text, "B:". The page shows no error message. [TEST]

**More facts from the test.** [TEST]

- The `data` entry of the page has `"definition":{"id":"<data broker sys_id>","type":"TRANSFORM"}` and `"readEvaluationMode":"EAGER"`.
- The headings read the output with `DATA_OUTPUT_BINDING` and the address `["t27_a_1","output","text"]`.
- The script runs as the session user. `gs.getUserName()` returned the name of that user.
- The update set payload wrote `api_name` = `global.<name>`. The instance kept the value as written.

Chapter 15, section 15.4.10, has the same test from the security side.


## 5.6 The common data resources that ship with the platform

### 5.6.1 Overview

Most of the data resources below are in scope `global` and in the package **UX Data Broker**. [PDI]

"Check session user roles" is in the package **UX Framework**. "EVAM Data Resource", "Fetch EVAM Metadata" and "Fetch EVAM Data" are in the package **Entity View Action Mapper (EVAM)**. "Search EVAM Data Resource" is in the package **Text Search API**. [PDI]

| Name in the builder | Class | `sys_id` | Writes? | Output key |
|---|---|---|---|---|
| Look up a single record | composite | `9664d48053461010cbc2ddeeff7b128e` | no | `result`, `items` |
| Look up multiple records | composite | `b997a84053021010cbc2ddeeff7b1228` | no | `results` |
| Create Record | GraphQL | `beda4252770300108d070d74c810618f` | yes | not read |
| Update Record | GraphQL | `9b4b978353211010cbc2ddeeff7b1245` | yes | not read |
| Delete Record | GraphQL | `00cd9b8353211010cbc2ddeeff7b1205` | yes | not read |
| Update Multiple Records | GraphQL | `43f97dd2770300108d070d74c81061c2` | yes | `error` in the mutation |
| Delete Multiple Records | GraphQL | `f97b8252770300108d070d74c81061a9` | yes | `error` in the mutation |
| Aggregation Query | GraphQL | `546cccd25310101024e5ddeeff7b123b` | no | `output` |
| GlideRecord Query | GraphQL | `54e9c8d25310101024e5ddeeff7b12db` | no | `output` |
| GlideRecord Collection Query | GraphQL | `21f155c65310101024e5ddeeff7b1210` | no | `output` |
| Multi-table data | GraphQL | `9d736b7b776031104b5497228a1061e8` | no | `output` |
| Look Up User | composite | `84ac0df353211010cbc2ddeeff7b12a6` | no | `user` |
| Look Up User Preferences | composite | `83114bc453231010c495ddeeff7b12d9` | no | `result` |
| Look Up Properties | composite | `268e647553121010c495ddeeff7b1250` | no | `properties` |
| Check session user roles | transform | `585971d1ff5032100856ffffffffff7f` | no | `output.matchedRoles` |
| Now DateTime | transform | `5d46138853231010c495ddeeff7b121d` | no | `output` |
| Data Driven Items | transform | `8e8b6d6353211010cbc2ddeeff7b12cc` | no | `output` |
| EVAM Data Resource | composite | `e6af35d9dbb810106b3982c9689619e5` | no | `compositeDataViews` |
| Fetch EVAM Metadata | GraphQL | `83b97b30773300108d070d74c81061f7` | no | `output` |
| Fetch EVAM Data | GraphQL | `eaafa603773300108d070d74c81061b6` | no | `output` |
| Search EVAM Data Resource | composite | `0cac8b3073ad101052c7d5fdbdf6a78a` | no | not read |
| Record Watcher | proxy | `bba46ec077223010f5025df90f5a9920` | no | events |
| Glide Form | proxy | `dc6e87a5232200100e4bc50947bf654b` | by operations | form data |

All rows are [PDI]. The scope of "Record Watcher" is `sn_record_watcher`. The scope of "Glide Form" is `sn_now_record_form`. [PDI]

The fields `sys_ux_data_broker_simple.output_schema` of "Create Record", "Update Multiple Records", "Aggregation Query" and "Multi-table data" are empty. So the records do not describe the output of these data resources. [PDI]

The names changed over time. "Look up record" became "Look up a single record". "Look up records" became "Look up multiple records". One speaker dates the change to the Washington release. [VID A1Cun1VSUAY 26:30]

Stored pages show the old labels: "Look Up Records 1" with the ID `look_up_records_1`. [GH]

The four most used data resources are the two look-ups, Create Record and Update Record. [VID 7pirVxwtmEY 1:26]

### 5.6.2 Look up multiple records

Its description is: "Return the records that meet the search criterion. To set up you will need a table name and conditions to filter suitable records from that tale." [PDI]

![The dialog "Edit AIA Execution Plan lookup", Configure tab. It shows "When to evaluate this data resource", Table, conditions, Return fields and Order by.](../images/req-ch05-02.jpg)

Inputs, from `props`. [PDI]

| Input `name` | Label in the builder | `fieldType` | Mandatory | Default | Notes |
|---|---|---|---|---|---|
| `table` | Table | `table_name` | yes | `""` | |
| `encodedQuery` | Conditions | `condition_string` | no | `""` | `typeMetadata` `{"table":"@table"}` |
| `returnFields` | Return fields | `field_list` | no | none | `typeMetadata` `{"table":"@table","variant":"ordered"}` |
| `orderBy` | Order by | `field` | no | none | `typeMetadata` `{"table":"@table"}` |
| `sortType` | Sort type (asc/desc) | `string` | no | `"asc"` | choices `asc` (a to z), `desc` (z to a) |
| `limit` | Max results | `string` | no | `"1000"` | see below |
| `offset` | Pagination offset | `string` | no | none | |
| `queryCategory` | Query category | `string` | no | `""` | description: "Read replica query category" |
| `returnFieldMetadata` | Return field metadata | `boolean` | no | `false` | |

The description of `limit` says that the value has an upper limit of 1000. The system property `glide.graphql.gliderecord.maxResults.limit` changes the upper limit. [PDI]

Prompt v1.3 test T6 (2026-11-30) used "Look up multiple records" with `limit` as the `JSON_LITERAL` string `"1000"` and `returnFields` = `"sys_id"` only. [TEST] The look-up returned 181 rows, more than the default page size of 100. `results.length` was 181, the same as the live count of active incidents. So `sys_id` alone is enough to count with `results.length`. The batch response was about 6.2 KB. This held on both paths, Global and scoped. The detail is in `tests/prompt-v1.3/results-T6.md`.

The composite has two drivers. `recordsQuery` runs "GlideRecord Collection Query". `results` runs "GlideRecord Query Results Scriptlet" with `first` set to `false`. [PDI]

The composite sets two inner inputs to fixed values: `returnRowCount` is `false` and `returnTableMetadata` is `false`. [PDI]

So this data resource does not return a total row count. One speaker reports the same and uses a second data resource to count. [VID FSf0qUo4qPQ 43:36]

**Output.** `results` is an array. Each element is one row. [DOC]

| Path in one row | What it holds | Evidence |
|---|---|---|
| `_row_data.uniqueValue` | The sys_id of the row. | [DOC] [VID cGrj_NuyAX0 16:01] |
| `_row_data.displayValue` | The display value of the row. | [VID cGrj_NuyAX0 16:01] |
| `<field>.value` | The stored value of a returned field. For a reference field it is a sys_id. | [VID 7pirVxwtmEY 6:03] |
| `<field>.displayValue` | The display value of a returned field. | [DOC] |

Binding examples.

```
@data.look_up_multiple_records_1.results
@data.look_up_records_1.results.0.title.value
```

The first is from the official documents. The second is from a video. [DOC] [VID PwZLd2phUZQ 38:19]

Script example from the official documents. [DOC]

```js
api.data.sys_user_lookup.results   // rows: row._row_data.uniqueValue, row.name.displayValue
```

**Return fields.** With no return fields, a row has the row data and the display field, for example `number`. [VID cGrj_NuyAX0 8:36]

A field must be in **Return fields** before you can bind to it. `sys_id` is not there unless you add it. [VID Y8gfGxmj-zM 70:36]

Two videos say that dot-walked return fields work in newer releases, for example `user.name`, and that they did not work in the Quebec and Rome releases. [VID Aaiz37jKGDM 5:02] [VID mxQ0GZDhIWA 37:40] Test UIBT-129 did not see this on UI Builder 30.1.12. A hand-written `returnFields` value with `caller_id.name` gave no key for that field. [TEST] Tests UIBS-07 and UIBS-41 used the field picker: **Choose fields** > Caller, then Caller > Email. The builder wrote `returnFields` = `"caller_id,caller_id.email"`. [TEST] So the picker writes the same dot form as the hand-written value. Whether the dot-walked key comes back at runtime with the picker value was not checked. [UNSURE]

A look-up with no conditions returns all rows up to the limit. In one demo it returned 2011 rows, and the filtered look-up returned 3. [VID 8N9ciNzzrwc 14:43]

To page through rows, bind **Pagination offset** and **Max results** to client state parameters. [VID FSf0qUo4qPQ 43:36]
The component Pagination control counts pages from 0. So the offset is `selectedPage` times the page size. We read this in the definition of the component. [PDI]

One speaker could not order by a dot-walked field. He did not say what failed. [VID RcQJLoa5jLA 26:13] In test UIBT-129 it works: `orderBy` = `caller_id.name` ordered the rows correctly, with `sortType` `asc` and `desc`. [TEST] The video may be out of date. One limit showed in the same test: the dot-walked return field `caller_id.name` in `returnFields` did not come back. Each row had only the keys `number` and `caller_id`. [TEST]

**Conditions.** The **Edit conditions** control is a condition builder. A value in a condition can be a binding. [VID mxQ0GZDhIWA 14:34]

Speakers date this condition builder to the Rome release. Before it, the control gave only a fixed encoded query. [VID mxQ0GZDhIWA 14:34]

The condition builder also has related list conditions, a sort, an undo action and saved filters. A drop-down named "use existing filter" loads a saved filter and keeps the binding. A saved filter belongs to one table. [VID mxQ0GZDhIWA 14:34] Test UIBS-19 used it in UI Builder 30.1.12. [TEST] List Controller > Edit fixed filter > **Use existing filter** > "My work" > Apply copied the conditions of the saved filter. The builder stored the encoded query, not a reference to the filter row: `data[].inputValues.fixedFilter` = `{"type":"JSON_LITERAL","value":"active=true^assigned_to=javascript:gs.user_id()"}`. So a later change of the saved filter does not reach the page. The button **Save Filter** was not clicked.

The operator "is (dynamic)" with the value "Me" works in a condition. There is no "is not (dynamic)". For that case, bind the value to `@context.session.user.sys_id`. [VID cdXXnohwDyY 19:44]

To type a binding in a condition value, clear the value box and type `@`. [VID EkVXnbJxhko 27:16]

The whole **Conditions** input can also be bound to one client state parameter that holds an encoded query. [VID tEdB-0AZzyU 19:09]

One client script can build the encoded query into one client state parameter. Then the look-up and the aggregation both bind to that parameter. [VID NxDBVxHlNJU 38:22]

A stored page shows a third way. The `encodedQuery` input is a `CONCAT` formula of a fixed text and a client state parameter. [GH]

```json
"encodedQuery":{"type":"CLIENT_TRANSFORM","transform":{"operands":{"type":"LIST_CONTAINER","container":[
   {"type":"JSON_LITERAL","value":"request="},
   {"type":"STATE_BINDING","binding":{"address":["requestSysId"]}}]},"operator":"CONCAT"}}
```

A route property in the `CONCAT` gives an editor warning too. [TEST] In prompt v1.3 test T3 (2026-11-30), a detail page had a look-up with `encodedQuery` = `CONCAT("sys_id=", props.sysId)`. UI Builder 30.1.12 showed the Performance warning "This data broker is not eligible for early evaluation" for this look-up. The page still loaded the right record. So the warning does not come only from a `STATE_BINDING` input (chapter 4, rule 57). The detail is in `tests/prompt-v1.3/results-T3.md`.

### 5.6.3 Look up a single record

Its description is: "Look up a record that meets the search criterion. To set up you will need a table name and a record number." [PDI]

| Input `name` | Label in the builder | `fieldType` | Mandatory | Default | Notes |
|---|---|---|---|---|---|
| `table` | Table | `table_name` | yes | none | |
| `recordId` | Record | `reference` | yes | `""` | `typeMetadata` `{"reference":"@table"}` |
| `returnFields` | Return fields | `field_list` | no | `""` | `typeMetadata` `{"table":"@table","variant":"ordered"}` |
| `returnTableMetadata` | Return table metadata | `boolean` | no | `false` | |
| `returnFieldMetadata` | Return field metadata | `boolean` | no | `false` | |

All rows are [PDI].

**Output.** The composite has two outputs. [PDI]

| Output | Driver | What it holds |
|---|---|---|
| `result` | "GlideRecord Query Results Scriptlet", `first` `true` | One row object. Each field has `value` and `displayValue`. |
| `items` | "Label ID/Value Scriptlet" | A list of label and ID pairs made from the same query. |

When the scriptlet finds table metadata, it adds the key `_table_metadata` to `result`. [PDI]

Binding example from the official documents. [DOC]

```
@data.lookup_record_1.result.number.displayValue
```

The output key is `result`, with no "s". The other look-up uses `results`. [VID qZfch57NrbY 11:36]

The static record picker wants the number of the record, not a pasted sys_id. [VID 6hPuZMy-xJE 1:20]

### 5.6.4 Create Record

Its description is: "Create and return a record on a given table. After adding this data resource, you can specify the table and record to create within an event handler configuration." [PDI]

| Input `name` | Label in the builder | `fieldType` | Mandatory | Notes |
|---|---|---|---|---|
| `table` | Table | `table_name` | yes | description: "Target table to edit" |
| `templateFields` | Field Values | `condition_string` | yes | description: "Field value map to apply"; an encoded query of `field=value` pairs |
| `useSetDisplayValue` | Use Display Values | `boolean` | no | description: "Use display values when inserting the record" |

All rows are [PDI].

The data resource shows no inputs in the data panel. You give the inputs when you call it. [VID 7pirVxwtmEY 10:36]

Call from a client script. The keys are the `props` names above. [PDI] [VID 7pirVxwtmEY 11:39]

```js
api.data.create_record_1.execute({
    table: 'incident',
    templateFields: 'short_description=testing UI builder script^urgency=2'
});
```

A real call from a ServiceNow Share application. [SHARE]

```js
api.data.create_record_1.execute({ table, templateFields: fields, useSetDisplayValue: '' });
```

The character `^` joins the pairs in `templateFields`, like `sysparm_query` in the classic interface. [VID bv0gbgIizDc 37:25]

Test UIBT-26 wrote a Create Record entry by hand on UI Builder 30.1.12. [TEST] The entry had `readEvaluationMode` `EXPLICIT` and three `inputValues` keys: `table` and `templateFields` = `""`, and `useSetDisplayValue` = `null`. Real entries on the instance carry the same three keys. [PDI] A button ran a `DATABROKER_OP` target with `EXECUTE`. The payload was a `MAP_CONTAINER` with `table`, `templateFields` and `useSetDisplayValue`. One click made one `incident` row. Nothing was written on page load. Nothing was written when UI Builder showed the page. [TEST]

The builder writes the same three keys with defaults: `table` "", `templateFields` "", `useSetDisplayValue` null (test UIBS-07). [TEST]

**`EXECUTE` ignores the stored `inputValues` (test UIBT-208).** [TEST] The page entry stored `table` "incident" and a `templateFields` text. A button sent `EXECUTE` with the payload `{}`. The call returned `GlideRecord_Mutation: {insert_table_not_defined: null}` with status 200. `DATA_OP_SUCCEEDED` fired, not `DATA_OP_FAILED`. No record was made. A second button sent the inputs in the payload, and the incident was made. So always send `table` and `templateFields` in the operation payload. The success event alone does not prove that a record was made.

After the create, the new sys_id is at `event.payload.data.output.data.GlideRecord_Mutation.insert_<table>.sys_id.value` (test UIBT-208, section 5.8.3). [TEST]

Two teams had trouble with date values. One wrote a custom data resource in place of Create Record. The other used a scripted Execute handler, because a value in milliseconds did not bind into a date and time field. [VID hzLjmo577Ro 14:49] [VID p6mWrFEmpC0 48:32]

The field values editor of the handler has a data binding toggle. A reference field accepts a binding such as `@item...` only after you switch the toggle on. [VID cHo_uWPeoec 34:06]

### 5.6.5 Update Record

Its description starts: "Update a record on a given table." [PDI]

| Input `name` | Label in the builder | `fieldType` | Mandatory | Notes |
|---|---|---|---|---|
| `table` | Table | `table_name` | yes | |
| `recordId` | Record | `reference` | yes | description: "Record to edit" |
| `templateFields` | Field Values | `condition_string` | yes | |
| `useSetDisplayValue` | Use Display Values | `boolean` | no | description: "Use display values when updating the record" |

All rows are [PDI].

The input is `recordId`, not `sysId`. One live demo failed for that reason. [VID cXkMWtMmHL8 32:45]

On a stored page from a repository, an "Update Record" instance has no input values and the mode `EXPLICIT`. [GH] UI Builder 30.1.12 does not write this form. It writes all four inputs with defaults: `recordId` "", `table` "", `templateFields` "", `useSetDisplayValue` null, mode `EXPLICIT` (test UIBS-07). [TEST] The `{}` below may come from a hand-made or older page.

```json
{"definition":{"id":"9b4b978353211010cbc2ddeeff7b1245","type":"GRAPHQL"},"elementId":"update_record_1","elementLabel":"Update Record 1","eventMappings":[],"inputValues":{},"readEvaluationMode":"EXPLICIT"}
```

The server rules of the table still apply. To resolve an incident, the same update must set the resolution code and the resolution notes. [VID 9pZ3WQDjwVs 10:04]

Create Record and Update Record do not belong to one table. One of each is enough for a page. [VID XnWAgdbmD6U 40:21]

### 5.6.6 Delete Record

Its description is: "Deletes a record on a given table." [PDI]

| Input `name` | Label in the builder | `fieldType` | Mandatory |
|---|---|---|---|
| `table` | Table | `table_name` | yes |
| `recordId` | Record | `reference` | yes |

All rows are [PDI].

A stored event handler that deletes the row of a repeater item. [GH]

```json
{"type":"DATABROKER_OP","operation":{"dataBrokerId":"00cd9b8353211010cbc2ddeeff7b1205","operationName":"EXECUTE",
   "parentResourceId":"delete_contact",
   "payload":{"type":"MAP_CONTAINER","container":{
       "recordId":{"binding":{"address":["_row_data","uniqueValue"],"category":"value"},"type":"REPEATER_ITEM_BINDING"},
       "table":{"type":"JSON_LITERAL","value":"x_snc_bam_you_i_0_contact"}}}},"targetId":"…"}
```

### 5.6.7 Update Multiple Records and Delete Multiple Records

| Data resource | Input `name` | Label | `fieldType` | Mandatory |
|---|---|---|---|---|
| Update Multiple Records | `table` | Table name | `table_name` | yes |
| Update Multiple Records | `query` | Query condition | `condition_string` | yes |
| Update Multiple Records | `templateFields` | Field/values | `condition_string` | yes |
| Delete Multiple Records | `table` | Table | `table_name` | yes |
| Delete Multiple Records | `query` | Conditions | `condition_string` | yes |

All rows are [PDI].

The builder writes all inputs with defaults, as `GRAPHQL` and `EXPLICIT` (test UIBS-07). [TEST] Update Multiple Records: `query` "", `table` "", `templateFields` "". Delete Multiple Records: `query` null, `table` "".

The query text of "Delete Multiple Records". [PDI]

```graphql
mutation($table: String!, $query: String) {
  GlideUXFMutation_Mutation {
    delete(table: $table,
      query: $query) {
			error
    }
  }
}
```

### 5.6.8 Aggregation Query

Its description is: "Return aggregation information (COUNT, SUM, MIN, MAX, AVG) for records that meet the search criterion." [PDI]

| Input `name` | Label | `fieldType` | Mandatory | Default |
|---|---|---|---|---|
| `table` | Table | `table_name` | yes | `""` |
| `encodedQuery` | Conditions | `condition_string` | no | `""` |
| `groupBy` | Group by | `field` | no | none |
| `orderBy` | Order by | `field_list` | no | `""` |
| `having` | Having clause | `string` | no | none |
| `sumField` | Sum field | `field` | no | none |
| `maxField` | Max field | `field` | no | none |
| `minField` | Min field | `field` | no | none |
| `avgField` | Avg field | `field` | no | none |
| `queryCategory` | Query category | `string` | no | none |
| `returnRowCount` | Return rowcount | `boolean` | no | `true` |

All rows are [PDI].

The usual use is a total row count for pagination. The aggregation gets the same table and the same conditions as the look-up. [VID NxDBVxHlNJU 26:44]

The count is under `@data.<id>.output.data`. [VID ldZicE9rfmg 8:35] Test UIBT-129 read the full path. [TEST]

| Case | Address | Value in the test |
|---|---|---|
| No group | `@data.<id>.output.data.GlideAggregate_Query.0.count` | 135 |
| With `groupBy` | `@data.<id>.output.data.GlideAggregate_Query[n]` = `{count, groupBy:[{field, value, displayValue}]}` | 5 groups for `priority` |

**A true count on a sub-page in a tab.** [TEST] In round 2 of test PV110-T6 this data resource gave the number of active incidents, on both paths. The page showed 270, and the live count was 270. It has no limit of 1000 rows, as a count of the rows of a look-up has. (The test had fewer rows than that.) `readEvaluationMode` was `EAGER`, and all eleven inputs were written:

```json
{"table":{"type":"JSON_LITERAL","value":"incident"},"encodedQuery":{"type":"JSON_LITERAL","value":"active=true"},
 "returnRowCount":{"type":"JSON_LITERAL","value":true},"groupBy":{"type":"JSON_LITERAL","value":""},
 "orderBy":{"type":"JSON_LITERAL","value":""},"avgField":{"type":"JSON_LITERAL","value":null},
 "having":{"type":"JSON_LITERAL","value":null},"maxField":{"type":"JSON_LITERAL","value":null},
 "minField":{"type":"JSON_LITERAL","value":null},"queryCategory":{"type":"JSON_LITERAL","value":null},
 "sumField":{"type":"JSON_LITERAL","value":null}}
```

The call goes out at the first click on the tab (chapter 7, section 7.13.4).

### 5.6.9 GlideRecord Query and GlideRecord Collection Query

These two GraphQL data brokers are the inner steps of the two look-ups. They are not private, so a page can use them directly. [PDI]

"GlideRecord Query" has the same five inputs as "Look up a single record". [PDI]

"GlideRecord Collection Query" has the inputs of "Look up multiple records" and two more. [PDI]

| Extra input `name` | Label | `fieldType` | Default |
|---|---|---|---|
| `returnRowCount` | Return rowcount | `boolean` | `true` |
| `returnTableMetadata` | Return table metadata | `boolean` | `false` |

Their output is the raw GraphQL result at `output`. The rows are under a key named `_results`. [PDI]

### 5.6.10 User and session data resources

**Session data needs no data resource.** A binding reads it at `@context.session`. [DOC]

The platform fills `@context.session` with its own data brokers. The transform "Canvas_User_Session_DB_Transform" has this description: "Session transform data broker to shape the "@context.session" data." [PDI]

A comment in its script shows the shape. [PDI]

```
{
   "isLoggedIn": true,
   "user": {
     "sys_id": "6816f79cc0a8016401c5a33be04be441",
     "firstName": "System",
     "lastName": "Administrator",
     "fullName": "System Administrator",
     "userName": "admin"
     "roles": ["admin"],
     "avatar": "c148e1d13741310042106710ce41f149.iix?t=small",
     "initials": "SA",
     "timeZone": "America/Los_Angeles",
     "timeFormat": "HH:mm:ss",
     "dateFormat": "MM-dd-yyyy"
     "language": "en",
     "domain": "global",
   },
   "properties": {
     "sessionTimeout": { "value": "30" },
     "sessionTimeleft": { "value": "2" },
     "activeSessionTimeleft": { "value": "2" },
     "trackingEnabled": { "value": "true" },
     "forgetMe": { "value": "true" },
     "awaEnabled": { "value": "false" },
     "ambSessionLogout": { "value": "true" }
   }
}
```

The script reference also lists `user.preferences` and `user.timeZoneOffset`. It says that `user.roles` is null when the user has no roles. [DOC]

**Look Up User.** `api_name` `global.Composite Look Up User`. Description: "Retrieves user and presence information for the selected user (defaults to currently logged in user)." [PDI]

| Input `name` | Label | `fieldType` | Mandatory | `typeMetadata` |
|---|---|---|---|---|
| `userSysId` | User | `reference` | no | `{"reference":"sys_user"}` |

The output `user` comes from the private transform "GlideDomain User Query Transform". Its script sets these keys: `sys_id`, `userName`, `fullName`, `avatar`, `avatarPath`, `imageSrc`, `initials`, `timeZone` and `presence`. [PDI]

**Look Up User Preferences.** Description: "Retrieves information for the selected preferences for the current user." [PDI]

| Input `name` | Label | `fieldType` | Mandatory | Default |
|---|---|---|---|---|
| `preferences` | Preferences | `string` | yes | `""` |
| `includeRoles` | Include Roles | `boolean` | no | `false` |

The output is `result`. A real script reads `api.data.look_up_user_preferences.result`. [PDI]

**A preference that a script writes on the server does not reach a session that is already open.** In test OPS-1 a background script wrote a `sys_user_preference` row, once with GlideRecord and once with `gs.getUser().savePreference`. The page of the signed-in user went on reading the old value. Only a save from that same session changed what the page reads. [TEST] So test a preference with a save from the page, not with a row that you wrote on the side.

**Look Up Properties.** Description: "Retrieves information for the selected properties." It has one input, `properties` (`string`, mandatory, "List of property names"). The output is `properties`. [PDI]

**Check session user roles.** Description: "Check whether session user has given roles". It has one input, `roleNames` (`string`, mandatory, comma-separated). [PDI]

```js
function transform(input) {
    var matchedRoles = [];
    if (!input.roleNames) {
        return {
            matchedRoles: matchedRoles
        };
    }
    var roles = (input.roleNames || "").split(",").map(role=>role.trim());
    roles.forEach(role => {
        if (role && gs.hasRole(role)) {
            matchedRoles.push(role);
        }
    });
    return {
        matchedRoles: matchedRoles
    };
}
```

**Now DateTime.** Description: "Retrieves date-time information." Its inputs are `days`, `months`, `weeks`, `years` and `seconds`. Each adds that amount to the current time. [PDI]

The output keys that we read are `displayValue`, `utcValue`, `displayDate`, `utcDate`, `displayDayOfMonth`, `utcDayOfMonth`, `displayMonth`, `utcMonth`, `displayYear`, `utcYear`, `numericValue` and `dateFormat`. The script returns more keys after these. [PDI]

**Data Driven Items.** Description: "Retrieves label-id item pairs for the selected table and element." [PDI]

| Input `name` | Label | `fieldType` | Mandatory |
|---|---|---|---|
| `table` | Table | `table_name` | yes |
| `element` | Element | `field` | no |
| `dependentValue` | Dependent value | `string` | no |

Its output is an object with the keys `label`, `tooltip`, `items` and `selectedItems`. Each entry of `items` has `label` and `id`. [PDI]

### 5.6.11 Record Watcher

The description says that the data resource watches records of one table that match a condition. It subscribes to an AMB channel. [PDI]

The stored inputs are `table`, `filterConditions` and `subscribe`. [SHARE]

It fires an event that the builder shows as **Message received**. The stored event name is `sn_record_watcher.RECORD_WATCHER#MESSAGE_RECEIVED`. [VID XnWAgdbmD6U 30:26] [PDI]

The record watcher always needs a condition to work. [VID XnWAgdbmD6U 30:26]

Speakers warn about the load on pages with many users. [VID XnWAgdbmD6U 32:52]

A condition of the record watcher can bind to `@context.session.user.sys_id`. In one demo the picker did not offer that binding, but the typed binding worked. [VID T4s4rCz5iVw 43:00]

One speaker advises the record watcher in place of a timer that asks the server again and again. [VID UdicyG8LdyY 51:10]

### 5.6.12 Glide Form

"Glide Form" gives the data of a record form. Pages store these input keys for it. [SHARE]

`table`, `sysId`, `view`, `query`, `forcedViewName`, `actionConfigId`, `headerConfigId`, `ribbonConfigId`, `viewRuleConfigId`, `highlightedValueConfigId`, `showActivityStreamInDetails`, `detailsContext`, `formParams`.

Bindings that one video shows. The instance ID is `glide_form_1`. [VID 7oKVhkdLDqE 20:54]

```
@data.glide_form_1.nowRecordCommonHeader.primaryValue
@data.glide_form_1.nowRecordCommonHeader.subheadingValue
@data.glide_form_1.nowRecordFormBlob.sections
@data.glide_form_1.nowRecordFormBlob.fields
```

The Sys ID input must be a binding. You cannot type `-1` as a fixed value there. [VID M7AHY6ZNamk 1:36]

One speaker says that you set a forced form view on the "Glide Form" data resource, not on the Form component. The stored input key `forcedViewName` fits that statement. [VID K9bZxSGYVDU 2:13] [SHARE] Test UIBT-129 proved it. [TEST]

- With the default view, the Glide Form of an incident had 4 sections and 29 fields.
- With `forcedViewName` = `ess` it had 1 section and 10 fields.
- With `view` = `ess` it had the same 10 fields.
- Three Glide Form data resources for one record on one page do not work together. Only the first had output. The other two had `inputs` only. [TEST]

Stored handlers call its operations by name, for example `SAVE`, `SET_MANDATORY` and `ADD_WARNING_MESSAGE`. [GH]

### 5.6.13 Data resources for data visualizations

The picker also has data resources for data visualizations. One speaker names four kinds: indicator, metric-based, table and multi. [VID D_1qP3bbP34 12:05] The instance has four such rows (read-only case UIBT-135). [PDI] The second kind is "metricbase", not "metric-based". All four are `sys_ux_data_broker_rest` rows in the scope "Data visualizations", with `private` = `false`:

| `sys_ux_data_broker.name` | sys_id |
|---|---|
| Data Visualization API for indicator data source | `86e725d4533201104096ddeeff7b123e` |
| Data Visualization API for metricbase data source | `439fdefdb7720110409691c6fe11a9af` |
| Data Visualization API for table data source | `1a44737f532201104096ddeeff7b12f5` |
| Data Visualization API for multiple data visualizations | `6a4e951543d012105fefe6432bb8f2b2` |

All rows are [PDI].

Test UIBS-07 added "Data Visualization API for table data source" from the picker. [TEST] The builder wrote `definition.type` `REST`, mode `EAGER`, and 17 inputs with real defaults. Examples: `table` "incident", `filterQuery` "active=true", `groupBy` ["assigned_to.active"], `aggregateFunction` "COUNT(DISTINCT", `aggregateField` "sys_id", `cacheExpirationTime` "86400". It is the only stock entry in our sweep with the type `REST`. The other three kinds were not added. [UNSURE]

A chart component needs no data resource of its own. It has a property `dataSources` and reads by itself. When `filterQuery` in it is bound to client state, a change of that state makes the chart read again (test PV110-T13, `tests/prompt-v1.10/results-T13-T14.md`). [TEST] Chapter 7, section 7.4.12, has the JSON.

The speaker sets these inputs on the table kind: table, condition, aggregation, trend-by, trend interval and group-by. The condition is an encoded query. The default output is a time series. [VID D_1qP3bbP34 12:05]

A table source gives live data. An indicator source gives data from the last data collection job. [VID 3mgjeiMUiCQ 1:43] [VID UbaWWaRoFz8 39:33] [VID 5KX_W8jMy2E 49:22]

One speaker says that a User presence data resource came with the User presence component. [VID UdicyG8LdyY 51:10]

Chapter 9 covers dashboards and data visualizations.

## 5.7 How a page declares a data resource

### 5.7.1 The `data` field

The field `sys_ux_macroponent.data` is a JSON array. Each entry is one data resource instance. The help text is "JSON Object, describing each data item for this Macroponent". [PDI]

| Key | Type | What it holds | Example |
|---|---|---|---|
| `elementId` | string | The ID. Bindings and scripts use it. | `"look_up_records_1"` |
| `elementLabel` | string | The label. | `"Look Up Records 1"` |
| `definition` | object | `id` is the sys_id of the data broker or controller. `type` is the type token. | `{"id":"b997a840…","type":"COMPOSITE"}` |
| `inputValues` | object | One typed value for each input. The keys are the `name` values in `props`. | see below |
| `readEvaluationMode` | string | `EAGER` or `EXPLICIT`. | `"EAGER"` |
| `eventMappings` | array | Event handlers on the events of this data resource. | `[]` |
| `dependencies` | object | Links to other instances on the page. Seen on controllers. | `{"gform":"record"}` |
| `cachePolicy` | object or null | The cache setting of this instance. | `{"active": true, "policy": "CACHE_ONLY", "ttl": 300000}` |
| `preset` | object | The controller preset. | `{"id":"c22a5b134fb2351043475c11b1ce0ba8"}` |
| `bundleLinks` | array | Links to a bundle on the page. | `[{"bundleInstanceId":"form_1","elementType":"controller"}]` |
| `def` | object | A second copy of the definition, with the key `sysId`. Seen on a controller. | `{"sysId":"029f04e0…","type":"CONTROLLER"}` |
| `headers` | object or null | Request headers for this instance. `null` on 78 of 79 entries that have the key. [PDI] The builder writes an object with one typed value per header name (test UIBS-19). [TEST] | `{"X-UIBM-T2":{"type":"JSON_LITERAL","value":"one"}}` |
| `requireExplicitEventMapping` | null | `null` on all 62 entries that have the key. [UNSURE] what a value does. [PDI] | `null` |
| `deferred` | boolean | Seen on 7 controller entries, always `false`. [UNSURE] what it does. [PDI] | `false` |

We counted the keys again on 40 pages of the test instance with 170 entries. `definition`, `elementId`, `elementLabel`, `eventMappings` and `inputValues` are on all 170. `readEvaluationMode` is on 169. The one entry with no mode has the type `SCRIPTLET`. [PDI]

The one `headers` value that we read is on the entry `sn_record_list_composite_broker` of the macroponent "List Controller". It sends one request header, and the header value is a binding. [PDI]

```json
"headers": {"type": "JSON_LITERAL", "value": {"x-request-cancelable": {"binding": {"address": ["sn_record_list_data_broker", "out", "headersRequestCancelableId"]}, "type": "DATA_OUTPUT_BINDING"}}}
```

The name `requireExplicitEventMapping` is also an input of the form controller. There it is a key inside `inputValues`, not a key of the entry. [GH] [PDI]

The values of `definition.type` are `TRANSFORM`, `GRAPHQL`, `REST`, `COMPOSITE`, `SCRIPTLET`, `CLIENT_STATE` and `CONTROLLER`. [PDI]

How often each type occurs. [PDI] [SHARE] [GH]

| `definition.type` | 65 workspace pages on the test instance | ServiceNow Share files | Community GitHub files |
|---|---|---|---|
| `TRANSFORM` | 109 | 31 | 239 |
| `GRAPHQL` | 23 | 20 | 140 |
| `CONTROLLER` | 23 | 6 | 49 |
| `COMPOSITE` | 23 | 50 | 186 |
| `REST` | 19 | 1 | 134 |
| `CLIENT_STATE` | 18 | 7 | 45 |
| `SCRIPTLET` | 1 | 0 | 1 |

The only populated `cachePolicy` value that we saw is the example in the table. Three entries on the test instance have it. They are in the macroponents "List Controller" and "Form Controller". Two have the ID `dynamic_routing_record` and one has the ID `validate_openframe_configuration_1`. It is `null` in all other files. [PDI] [SHARE]

The builder sets the cache per data resource in **Manage performance settings**, on the tab **Cache and headers**, with **Activate data policy**. [DOC]

This setting writes `cachePolicy` on the `data[]` entry (test UIBS-19). [TEST] With **Activate data policy**, Policy = Cache and TTL = 60, the builder of UI Builder 30.1.12 wrote:

```json
"cachePolicy": {"active": true, "policy": "CACHE_ONLY", "ttl": 60}
```

`ttl` holds the number typed in the field. The editor does not convert a unit. The same tab has **+ Add header** (Name, Value). It writes the key `headers` on the same entry: `{"<name>":{"type":"JSON_LITERAL","value":"<value>"}}`. [TEST]

**`ttl` is in milliseconds (test UIBT-208).** [TEST] Three look-ups had `ttl` 5000, 300000 and 1000. The entry with 5000 came from the cache 3 s and 4.2 s after its last fetch, and was fetched again after 5.7 s. The entry with 300000 came from the cache after 263 s and was fetched again after 434 s. The entry with 1000 came from the cache after 0.6 s and was fetched again after 1.5 s. So 1000 is about 1 s, 5000 about 5 s and 300000 about 300 s. The cache also survived a page reload in the same tab. `DATA_FETCH_SUCCEEDED` fires for a cache hit too. One result is odd: an entry with `ttl` 5 also came from the cache after 3 s, together with the 5000 entry. A second run with `ttl` 20 behaved as expected. Treat very small values as unreliable. [UNSURE]

**The Network form (test UIBS-41).** [TEST] Policy = Network, Delay = 45 wrote:

```json
"cachePolicy": {"active": true, "delay": 45, "policy": "NETWORK_ONLY"},
"headers": {}
```

- The Network form stores `delay`, not `ttl`. The dialog shows **Delay** and **Initial Value** in place of TTL. The default Initial Value `null` was not written.
- The dialog writes `headers` `{}` with both policies, also when no header is added.
- The look-up call started about 1.3 s after the navigation start. So Delay 45 is not seconds. Its unit and runtime effect are not known. [UNSURE]

### 5.7.2 Real entries

**A transform with no inputs.** This is the whole `data` array of one page. [SHARE]

```json
[{"definition":{"id":"039a1499db552110e527c586059619f4","type":"TRANSFORM"},"dependencies":{},"elementId":"rest_api_1",
 "elementLabel":"Rest API 1","eventMappings":[],"inputValues":{},"readEvaluationMode":"EAGER"}]
```

**A transform with inputs bound to client state.** [SHARE]

```json
{"cachePolicy":null,"definition":{"id":"b43faa5797b43110059cbfb3f153af73","type":"TRANSFORM"},"dependencies":{},"elementId":"lanes_1","elementLabel":"Lanes 1","eventMappings":[],
 "inputValues":{"id":{"type":"STATE_BINDING","binding":{"address":["id"]}},"choice":{"type":"STATE_BINDING","binding":{"address":["choice"]}}},"readEvaluationMode":"EAGER"}
```

**A complete "Look up multiple records".** [SHARE]

```json
{"definition":{"id":"b997a84053021010cbc2ddeeff7b1228","type":"COMPOSITE"},"elementId":"get_custom_apps","elementLabel":"Get Custom Apps","eventMappings":[],
 "inputValues":{"encodedQuery":{"type":"JSON_LITERAL","value":""},"limit":{"type":"JSON_LITERAL","value":"1000"},"offset":{"type":"JSON_LITERAL","value":null},
  "orderBy":{"type":"JSON_LITERAL","value":"sys_updated_on"},"queryCategory":{"type":"JSON_LITERAL","value":""},"returnFieldMetadata":{"type":"JSON_LITERAL","value":false},
  "returnFields":{"type":"JSON_LITERAL","value":"name,active,sys_created_on,logo,scope,sys_updated_on,version"},"sortType":{"type":"JSON_LITERAL","value":"desc"},"table":{"type":"JSON_LITERAL","value":"sys_app"}},
 "readEvaluationMode":"EAGER"}
```

The builder writes every input of the data broker, with `null` or the default when the user gives no value. `returnFields` is one string with commas. [SHARE]

**A transform with an input from a page property and an event handler.** [PDI]

```json
[{"definition":{"id":"69ceb6a4537031102f10ddeeff7b1249","type":"TRANSFORM"},
  "dependencies":{},
  "elementId":"impact_details_1","elementLabel":"Impact Details 1",
  "eventMappings":[{"eventMappingId":"cltsdobfftaacccmddbhhpvffughhcsgg","isConfiguration":false,"offRowStorageId":null,
     "sourceEventApiName":"sn_uxf.DATA_FETCH_SUCCEEDED","sourceEventCorrelationId":null,
     "sourceEventDefinition":{"apiName":"sn_uxf.DATA_FETCH_SUCCEEDED","id":null,"type":"UXEVENT"},"sourceEventSysId":null,
     "targets":[{"broker":null,
        "clientScript":{"payload":{"type":"JSON_LITERAL","value":{}},"sysId":"f32f820043410210aca28772d9b8f2bc"},
        "conditional":null,"declarativeAction":null,"event":null,"operation":null,
        "targetId":"cltsdobfftaacccnddbhhpuaaiddysed","type":"CLIENT_SCRIPT"}]}],
  "inputValues":{"sysId":{"binding":{"address":["sysId"],"category":"props"},"type":"CONTEXT_BINDING"}},
  "readEvaluationMode":"EAGER"}]
```

This entry runs the transform `69ceb6a4…` when the page loads. The input `sysId` gets the page property `sysId`. When the fetch succeeds, the client script `f32f8200…` runs. [PDI]

**A REST data broker with an input from the session.** [GH]

```json
{"definition":{"id":"503414d5…","type":"REST"},"elementId":"get_user_details_1","inputValues":{"sys_id":{"type":"CONTEXT_BINDING","binding":{"address":["user","sys_id"],"category":"session"}}},"readEvaluationMode":"EAGER"}
```

**A proxy data broker.** [GH]

```json
{"definition":{"id":"e56aae0873231010a0a79329faf6a768","type":"CLIENT_STATE"},"elementId":"list_navigation_information","elementLabel":"List Navigation Information",
 "inputValues":{"applicationId":{"type":"JSON_LITERAL","value":"1122345"},
                "listUrlId":{"binding":{"address":["listId"],"category":"props"},"type":"CONTEXT_BINDING"},
                "tinyUrlId":{"binding":{"address":["tinyId"],"category":"props"},"type":"CONTEXT_BINDING"}},
 "readEvaluationMode":"EAGER"}
```

The real entry also has two event mappings. We left them out here. [GH]

**A controller with a dependency.** [SHARE]

```json
{"definition":{"id":"0c3568c75bee0110d78e9e7fb681c784","type":"CONTROLLER"},"dependencies":{"gform":"record"},"elementId":"rpCtrl","elementLabel":"UI Controller Record Page", ...}
```

Our notes cut this entry after `elementLabel`. The dots stand for the other keys. [SHARE]

The value of `dependencies.gform` is the `elementId` of another entry on the same page. `gform` is the only dependency key in the ServiceNow Share files. [SHARE]

A GitHub page has another dependency key: `{"getMapDataController":"get_map_data_1"}`. The value is again the `elementId` of another entry. [GH]

All 28 controller entries on the 40 pages that we counted have `readEvaluationMode` `EAGER`. [PDI]

**The five entries of a copied List template page.** The Cafeteria application has a list page that UI Builder copied from the List template. Its `data` array has five entries. [GH]

| `elementId` | `definition.type` | `definition.id` | `readEvaluationMode` | `inputValues` |
|---|---|---|---|---|
| `dynamic_routing_list` | `COMPOSITE` | `367f89e30b102010a8b1c96237673a85` | `EAGER` | `routeConfigId`: `CONTEXT_BINDING`, address `["routeConfigId"]`, category `app` |
| `list_navigation_information` | `CLIENT_STATE` | `e56aae0873231010a0a79329faf6a768` | `EAGER` | `applicationId`: `JSON_LITERAL` `"1122345"`; `listUrlId` and `tinyUrlId`: `CONTEXT_BINDING`, category `props` |
| `getListPreferences` | `COMPOSITE` | `83114bc453231010c495ddeeff7b12d9` | `EXPLICIT` | `includeRoles`: `JSON_LITERAL` `false`; `preferences`: `STATE_BINDING`, address `["listPreferences"]` |
| `setListPreference` | `GRAPHQL` | `0b84084c536910105a20ddeeff7b124b` | `EXPLICIT` | `{}` |
| `resolve_route_parent_tables` | `TRANSFORM` | `53f70741b7a32010415d6c91de11a9c0` | `EXPLICIT` | `sysId` and `table`: `STATE_BINDING`, see below |

All rows are [GH].

The entry `getListPreferences` uses "Look Up User Preferences" (see 5.6.10). It is a read in the mode `EXPLICIT`. A client script calls `api.data.getListPreferences.refresh()` to run it. [GH]

The entry `resolve_route_parent_tables` shows a `STATE_BINDING` with a deep address. The address goes into an object that a client state parameter holds. [GH]

```json
{"definition":{"id":"53f70741b7a32010415d6c91de11a9c0","type":"TRANSFORM"},"elementId":"resolve_route_parent_tables","elementLabel":"Resolve route parent tables",
 "inputValues":{"sysId":{"binding":{"address":["navigationPayload","fields","sysId"]},"type":"STATE_BINDING"},
                "table":{"binding":{"address":["navigationPayload","fields","table"]},"type":"STATE_BINDING"}},
 "readEvaluationMode":"EXPLICIT"}
```

The real entry also has one event mapping. It maps `sn_uxf.DATA_FETCH_SUCCEEDED` to a client script. We left it out here. [GH]

**What a template copy does to the `data` array.** The source is the platform macroponent `2c08111d0fc21010036a83fa68767ef6`, the List template. Its `data` array on the test instance has the same five `elementId` values and the same five `definition.id` values. [PDI] [GH]

The fixed value `"1122345"` of `applicationId` is in the template too. The copy took it as it is. [PDI] [GH]

The copy gives each client script a new sys_id. The `clientScript.sysId` values in the event mappings of the `data` entries point at the new rows. [GH]

None of the five data brokers is in the application. A page in an application scope can use platform data brokers of other scopes by sys_id. [GH]

### 5.7.3 What a hand-written entry must get right

| Rule | Evidence |
|---|---|
| `definition.id` is the sys_id of the data broker row, or of the `sys_ux_controller` row for a controller. | [PDI] [GH] |
| `definition.type` matches the class of that row (see 5.3.1). | [PDI] |
| `elementId` is unique on the page. Bindings use it as the first address element. | [GH] |
| The keys of `inputValues` are the `name` values in the `props` of the data broker. | [PDI] [SHARE] |
| Every value in `inputValues` is a typed value (see 5.9.3). | [PDI] |
| In stored pages, Create Record and Update Record have `readEvaluationMode` `EXPLICIT`. Our file notes say `inputValues` is empty. Real Create Record entries on the instance carry three keys with empty values: `table`, `templateFields` and `useSetDisplayValue`. Test UIBT-26 wrote these three keys and the entry worked. | [GH] [SHARE] [PDI] [TEST] |
| Write every input of the data broker with its default, as the builder does. Write the five mutating resources as `EXPLICIT` and all others as `EAGER` (test UIBS-07, section 5.7.4). | [TEST] |

We found no other field of the page that lists its data brokers. `sys_ux_macroponent.macroponent_dependencies` and `component_dependencies` point at macroponents and components, not at data brokers. [PDI]

### 5.7.4 What the builder writes for each stock data resource (test UIBS-07)

Test UIBS-07 added 31 stock data resources to one page by clicks in UI Builder 30.1.12 (**Add data resource**, pick, **Add**). It then saved and read the `data[]` entries back. [TEST] The full table with every default value is in `tests/uibt/UIBS-07/result.md`.

Every entry has the same shape: `definition {id, type}`, `elementId`, `elementLabel`, `eventMappings: []`, `inputValues` and `readEvaluationMode`. [TEST]

- The builder writes EVERY input of the data broker with its default, as `{"type":"JSON_LITERAL","value":<default>}`. It never writes `inputValues` `{}` for a data broker that has inputs.
- Only Look Up Scope and Look Up Regex get `inputValues` `{}`. They have no inputs.
- `elementId` is the label in snake case plus `_1`. `elementLabel` is "<data broker name> 1".
- Create, Update, Delete, Update Multiple and Delete Multiple are `EXPLICIT`. All other resources are `EAGER`.
- There is no `cachePolicy` or `headers` key until the performance dialog is used (5.7.1).

| Label in the picker | `definition.type` | `readEvaluationMode` |
|---|---|---|
| Look up a single record | `COMPOSITE` | `EAGER` |
| Look up multiple records | `COMPOSITE` | `EAGER` |
| Aggregation Query | `GRAPHQL` | `EAGER` |
| Create Record | `GRAPHQL` | `EXPLICIT` |
| Update Record | `GRAPHQL` | `EXPLICIT` |
| Delete Record | `GRAPHQL` | `EXPLICIT` |
| Update Multiple Records | `GRAPHQL` | `EXPLICIT` |
| Delete Multiple Records | `GRAPHQL` | `EXPLICIT` |
| Record Watcher | `CLIENT_STATE` | `EAGER` |
| Service Catalog Glide Form | `CLIENT_STATE` | `EAGER` |
| AMB Watcher | `CLIENT_STATE` | `EAGER` |
| EVAM Data Resource | `COMPOSITE` | `EAGER` |
| Look Up Properties | `COMPOSITE` | `EAGER` |
| Look Up Regex | `COMPOSITE` | `EAGER` |
| Look Up User Preferences | `COMPOSITE` | `EAGER` |
| Fetch EVAM Metadata | `GRAPHQL` | `EAGER` |
| Fetch EVAM Data | `GRAPHQL` | `EAGER` |
| Multi-table data | `GRAPHQL` | `EAGER` |
| Table route map | `GRAPHQL` | `EAGER` |
| Canvas_User_Session_DB_GQL | `GRAPHQL` | `EAGER` |
| Bind data to component prop | `TRANSFORM` | `EAGER` |
| Look Up Scope | `TRANSFORM` | `EAGER` |
| Look Up Table Extensions | `TRANSFORM` | `EAGER` |
| Now DateTime | `TRANSFORM` | `EAGER` |
| DateConverter | `TRANSFORM` | `EAGER` |
| Data Driven Items | `TRANSFORM` | `EAGER` |
| Data Driven Tabs Transform | `TRANSFORM` | `EAGER` |
| Update User Preferences | `TRANSFORM` | `EAGER` |
| Build route map | `SCRIPTLET` | `EAGER` |
| Client state watcher | `SCRIPTLET` | `EAGER` |
| Data Visualization API for table data source | `REST` | `EAGER` |

Some details from the same test: [TEST]

- The EVAM Data Resource writes `pageNumber` "0" and `pageSize` "20" as strings. Fetch EVAM Data and Multi-table data write them as numbers.
- Look up multiple records writes `limit` "1000" as a string.
- Data Driven Items writes `dependentValue` as one space, " ".
- Multi-table data writes `dataSources` `[]` and `sort_order` "descend".
- Table route map and Build route map are both in the picker.
- Client Information and a Now Assist skill resource were not found in the part of the picker list that loaded. The list loads as you scroll, so this does not prove that they are absent. [UNSURE]
- Three more data resources of the app shell controller showed in the event handler dialog under "Added by controller": Look Up User Preferences 1, Save User Preference 1 and UXR App Shell Data Source 1. They are not in the page `data[]`.

Not done: an input bound to a page parameter or to client state, made by clicks. [UNSURE]

## 5.8 When a data resource runs

### 5.8.1 The two modes

The builder asks **When to evaluate this data resource**. [DOC]

| Choice in the builder | Stored `readEvaluationMode` | Meaning |
|---|---|---|
| Immediately | `EAGER` | The data resource runs when the page loads. |
| Only when invoked | `EXPLICIT` | The data resource runs only when a handler or a script calls it. |

Videos use the word "eager" for the first choice and "explicit" for the second. One video shows the first choice as "Immediately (eager)". [VID 6hPuZMy-xJE 8:14] [VID EkVXnbJxhko 28:04]

The builder picks the mode by the kind of data resource. In test UIBS-07 it wrote Create, Update, Delete, Update Multiple and Delete Multiple as `EXPLICIT`, and all 26 others as `EAGER` (section 5.7.4). [TEST]

The counts on 65 workspace pages are 125 `EAGER` and 89 `EXPLICIT`. That is 214 of 216 entries. An entry can have no `readEvaluationMode` key (see 5.7.1). [PDI]

![When a data resource runs.](../diagrams/ch05-run-flow.svg)

An eager data resource also runs again when one of its bound inputs changes. [VID 9cmCOxE2gaY 32:55]

An eager data resource runs in the editor too. Its output then shows in the binding picker. [VID h81gYV03wCE 41:05]

A data resource in explicit mode that never ran has no data. In one demo `api.data.look_up_series.results` was `undefined`. [VID hzLjmo577Ro 33:11]

Data resources load at the start of the page load. Speakers advise explicit mode for parts of the page with low priority. [VID D_1qP3bbP34 55:41]

### 5.8.2 Read or write: the `mutates_server_data` flag

A data broker should either read or write, not both. [VID cHo_uWPeoec 32:38]

`sys_ux_data_broker_simple.mutates_server_data` marks a data broker that writes. [PDI]

| Flag | In the builder | In a script |
|---|---|---|
| `false` | Inputs show in the data panel. The builder offers both modes. | `api.data.<id>.refresh()` |
| `true` | No inputs show. The builder offers only **Only when invoked**. | `api.data.<id>.execute({...})` |

The script rule is from the script reference: `execute()` works only when the flag is true, and `refresh()` only when it is false. [DOC]

The builder rule is from videos. [VID 7pirVxwtmEY 10:36] [VID _-g5xakHve4 7:21]

The reason: a change of a bound input runs the data resource again. That must not happen for a write. [VID h24e-6Db9Y8 22:04]

One speaker describes the flag this way: with the box not checked, the data resource "is going to run all the time". [VID KhySvnQ0j28 12:27]

**The platform does not enforce the flag.** One ServiceNow Share application writes to `incident` from a transform. That transform has the flag `false` and the mode `EAGER`. The page sets two client state parameters, and the transform runs again and writes. [SHARE]

In the ServiceNow Share files, 11 of 19 transform data brokers have the flag `true`. [SHARE]

### 5.8.3 The events of a data resource

Each data resource instance has its own events. The **Events** tab of the instance lists them. [DOC]

| Name in the builder | Stored event name | When |
|---|---|---|
| Data Fetch Initiated | `sn_uxf.DATA_FETCH_INITIATED` | A read starts. |
| Data Fetch Succeeded | `sn_uxf.DATA_FETCH_SUCCEEDED` | A read ends well. |
| Data Fetch Failed | `sn_uxf.DATA_FETCH_FAILED` | A read fails. |
| Operation Initiated | `sn_uxf.DATA_OP_INITIATED` | A write starts. |
| Operation Succeeded | `sn_uxf.DATA_OP_SUCCEEDED` | A write ends well. |
| Operation Failed | `sn_uxf.DATA_OP_FAILED` | A write fails. |

![The Events tab of the data resource "AIA Execution Plan lookup". It lists one mapped event, "Data Fetch Succeeded".](../images/req-ch05-04.jpg)

The names in the builder are from the official documents and videos. The stored names are from page JSON. [DOC] [GH] [PDI]

The table `sys_ux_event` holds one row for each of the six events, in scope `sn_uxf`. The stored name is the scope, a dot, and `sys_ux_event.event_name`. [PDI]

| `sys_ux_event.event_name` | `sys_ux_event.label` |
|---|---|
| `DATA_FETCH_INITIATED` | UXF Data Fetch Initiated |
| `DATA_FETCH_SUCCEEDED` | UXF Data Fetch Succeeded |
| `DATA_FETCH_FAILED` | UXF Data Fetch Failed |
| `DATA_OP_INITIATED` | UXF Data Op Initiated |
| `DATA_OP_SUCCEEDED` | UXF Data Op Succeeded |
| `DATA_OP_FAILED` | UXF Data Op Failed |

**`DATA_OP_SUCCEEDED` fires when the broker refuses too.** [TEST] In prompt v1.2 test T4 (`tests/prompt-v1.2/T4/C2/result.md`) the broker script answered an empty text with an output of `ok: false`. It did not throw. The data resource fired `DATA_OP_SUCCEEDED`, so a modal close mapped to that event ran for the refusal too. To keep the modal open on a refusal, check `ok` in a client script before you close it. A broker that throws should fire `DATA_OP_FAILED` instead. [UNSURE] That case was not tested here.

**A Global transform broker that writes data (prompt v1.2 test T4/A).** [TEST] The broker had `mutates_server_data` = true. A button called it by `DATABROKER_OP` `EXECUTE` with a `MAP_CONTAINER` payload. The payload was bound to client state. The broker got the typed text, made an incident and returned `{ok, number, sys_id, message}`. The data resource's own `sn_uxf.DATA_OP_SUCCEEDED` mapping passed the result to a client script as `event.payload.data.output`. The script showed the incident number. The detail is in `tests/prompt-v1.2/T4/A/result.md`.

These labels support the match between each builder name and each stored name. We did not see the builder write each one. [PDI] [UNSURE]

How often each event is a source on the data elements of 65 workspace pages. [PDI]

| Source event | Count |
|---|---|
| `sn_uxf.DATA_FETCH_SUCCEEDED` | 94 |
| `sn_uxf.DATA_OP_SUCCEEDED` | 22 |
| `sn_ace.ACE_CONTROLLER_DATA_FETCH_SUCCEEDED` | 8 |
| `sn_uxf.DATA_FETCH_FAILED` | 7 |
| `sn_record_watcher.RECORD_WATCHER#MESSAGE_RECEIVED` | 7 |
| `sn_now_list_common.LIST_CTRL#CREATE_NEW_RECORD` | 4 |

A proxy data broker or a controller adds its own events, as the last three rows show. [PDI]

Test UIBT-28 wrote a mapping on `sn_uxf.DATA_FETCH_SUCCEEDED` by hand in `data[].eventMappings` of a Look Up Records entry. Its `CLIENT_SCRIPT` target ran after the fetch and set a client state parameter. [TEST] The mapping wrapper has the same eight keys as a mapping on a component. UI Builder showed the handler under Events of the data resource as "Data Fetch Succeeded". [TEST]

**Which operation fires which event (test UIBT-111).** The test page counted each event with a client state counter. Two transform data brokers returned the server time, so each run gave a new text. [TEST]

| Action | Data resource | Events and result |
|---|---|---|
| Page load | Every `EAGER` resource | `DATA_FETCH_INITIATED` once and `DATA_FETCH_SUCCEEDED` once |
| Page load | A mutating transform in `EXPLICIT` mode | Nothing. It has no output. |
| `REFRESH` target, or `api.data.<id>.refresh()` | A look-up or a read transform | `DATA_FETCH_INITIATED` +1 and `DATA_FETCH_SUCCEEDED` +1. `DATA_OP_SUCCEEDED` stays 0. A read transform shows a new text. |
| `EXECUTE` target, or `api.data.<id>.execute({...})` | A mutating transform (`mutates_server_data` = true) | `DATA_OP_SUCCEEDED` +1. The fetch events stay 0. |
| `EXECUTE` | A read transform (`mutates_server_data` = false) | Nothing: no new text, no event, no error |
| `REFRESH` | A mutating transform in `EXPLICIT` mode | Nothing, and no error |
| Two `REFRESH` targets on one click | Two resources | Both ran. |

The payloads of the two success events differ. [TEST]

```json
{"dataElemId":"lk","__uxfCompositionElId":"<sys_ux_screen sys_id>","options":{}}
```

```json
{"dataElemId":"mu","operation":"EXECUTE","data":{"output":{"text":"mutate exec @1795905567529"}},"__uxfCompositionElId":"..."}
```

- `DATA_FETCH_SUCCEEDED` carries no data. Read the data from the data resource.
- `DATA_OP_SUCCEEDED` carries the result at `event.payload.data.output`.
- After `EXECUTE`, the output of a mutating transform is NOT in a `DATA_OUTPUT_BINDING`. The binding `["mu","output","text"]` stayed empty on the page. The result comes only in the event payload. [TEST]
- Several data calls of one click go out together as one `POST /api/now/v1/batch`. [TEST]
- The test used transform data brokers. Test UIBT-208 then ran Create Record. [TEST] The new sys_id is at `event.payload.data.output.data.GlideRecord_Mutation.insert_<table>.sys_id.value`. Each field is `{value, displayValue}`. With an empty payload `EXECUTE` still fired `DATA_OP_SUCCEEDED` and made nothing (5.6.4).
- A `REFRESH` fires `DATA_FETCH_SUCCEEDED` also when the entry comes from the cache and no server call is made (test UIBT-208). [TEST]

**Use the success event to read the data.** When the page is ready, a data resource has not always returned. A script on the page-ready event found an empty result. [VID qZfch57NrbY 56:33]

A success handler runs each time the data resource runs, for any reason. [VID h24e-6Db9Y8 7:49]

One speaker reports that the data is sometimes not ready in the success event. He gives no cause. [UNSURE] [VID h24e-6Db9Y8 8:37]

A common pattern has four steps. The data resource runs. Its success event fires. A handler writes the result to a client state parameter. Components bind to that client state parameter. [VID 1GkjLg4exsU 10:01]

A real event mapping that shows a loading state when a fetch starts. [SHARE]

```json
{"eventMappingId":"mDaarqeehhRjjDEhhTjjeMEusmgaaxbbeedd","isConfiguration":false,"offRowStorageId":null,"sourceEventApiName":"sn_uxf.DATA_FETCH_INITIATED","sourceEventCorrelationId":null,
 "sourceEventDefinition":{"apiName":"sn_uxf.DATA_FETCH_INITIATED","id":null,"type":"UXEVENT"},"sourceEventSysId":null,
 "targets":[{"broker":null,"clientScript":null,"conditional":null,"declarativeAction":null,
   "event":{"apiName":"sn_uxf_page.NOW_UXF_PAGE#SET_LOADING_STATE","payload":{"type":"JSON_LITERAL","value":{"action":null,"label":"Loading App Files","loading":true,"nonBlocking":false}},"sysId":"0404f68486f1baab1dc7ef2a27a3de50"},
   "operation":null,"targetId":"zinbbLPmJDkGQeeddMABeeddGvGgeeWQ","type":"EVENT"}]}
```

Chapter 6 covers event mappings and targets in full.

### 5.8.4 Calling a data resource from an event handler

The builder offers two operations of a data resource as event handlers: **Refresh** and **Execute**. [VID Y8gfGxmj-zM 98:19]

| Handler | For | Stored `operationName` |
|---|---|---|
| Refresh | A data resource that reads. It takes no inputs. | `REFRESH` |
| Execute | A data resource that writes. You give the inputs in the handler. | `EXECUTE` |

The stored target has the type `DATABROKER_OP`. [PDI] [GH]

| Key in `operation` | What it holds |
|---|---|
| `parentResourceId` | The `elementId` of the data resource instance. |
| `dataBrokerId` | The `definition.id` of that instance. |
| `operationName` | `REFRESH`, `EXECUTE`, or an operation of a proxy data broker or controller. |
| `payload` | A typed value with the inputs. For `REFRESH` it is an empty `JSON_LITERAL`. |

All rows are [GH] and [PDI].

A real `REFRESH` target. It is in `sys_ux_macroponent.internal_event_mappings`, under the page event `MACROPONENT_PROPERTY_CHANGED`. [PDI]

```json
{"MACROPONENT_PROPERTY_CHANGED":[{"broker":null,"clientScript":null,"conditional":null,"declarativeAction":null,"event":null,
   "operation":{"dataBrokerId":"b997a84053021010cbc2ddeeff7b1228","operationName":"REFRESH",
                "parentResourceId":"look_up_activity_execution_records","payload":{"type":"JSON_LITERAL","value":{}}},
   "targetId":"clewrgnxccaaddaalddbhhuixaffyhhaff","type":"DATABROKER_OP"}]}
```

A real `EXECUTE` target is in section 5.6.6.

Counts of `operationName` on the GitHub sample pages: `REFRESH` 29, `SAVE` 11, `EXECUTE` 8, `SET_MANDATORY` 6. The rest are controller operations. [GH]

A real controller operation, from the record page of the Cafeteria application. The `payload` is a `MAP_CONTAINER`, which we cut here. [GH]

```json
{"type": "DATABROKER_OP", "operation": {"dataBrokerId": "029f04e053610110ac9bddeeff7b1294", "operationName": "SRP_UI_CTRL#HANDLE_UXF_TAB_SET#TAB_SELECTED", "parentResourceId": "record", "payload": { ... }}}
```

Here `dataBrokerId` is the sys_id of the `sys_ux_controller` row "Form Controller". `parentResourceId` is the `elementId` of the controller entry, `record`. [GH]

The event mapping of that target has the ID `srp_related_list_tab_selected`. Its target has the ID `srp_related_list_tab_selected_target_id`. [GH]

So `eventMappingId` and `targetId` are free texts. They do not need the generated form of the other examples. [GH] Test UIBT-101 proved it: the short ids `m3` and `t4` worked at runtime, in the editor and through a Save. [TEST] The ids did not even need to be unique across nodes. Two buttons with the same mapping id and the same target id both worked and gave no issue. [TEST] Test UIBT-204 tested the same id two times inside one node. [TEST] Two mappings with one `eventMappingId` both ran, and two targets with one `targetId` both ran. A Save kept all of them. The Events tab showed only the first of the two mappings, but both targets. Editing one of two such handlers in the editor is not tested. [UNSURE] A generator should still write unique ids, so that the editor shows every handler.

**Inputs of an Execute handler.** The handler form shows the inputs of the data broker. For Create Record they are Table, the field values and Use display values. [VID cHo_uWPeoec 34:06]

The field values editor looks like a condition builder. [VID RcQJLoa5jLA 31:53]

On dev435256 the handler name shows as "EXECUTE" and the tick box label is "Use Display Values". [PDI] The field values editor is a separate dialog, "Edit field values". The button "Edit field values" opens it. [PDI]

![The Configure step of the handler "EXECUTE" for the data resource "Create Record 1". It shows Table = Incident, the button "Edit field values" and the tick box "Use Display Values".](../images/req-ch05-08.jpg)

The handler can also take a script. The script returns an object with the same input names. [VID p6mWrFEmpC0 48:32]

### 5.8.5 Calling a data resource from a client script

The script reference gives these members of `api.data.<data_resource_id>`. [DOC]

| Member | What it does |
|---|---|
| `.execute(Object inputValues)` | Runs a data resource of type Composite, GraphQL, REST, Scriptlet or Transform. Works only when `mutates_server_data` is true. |
| `.refresh()` | Runs a data resource of the same types again. Works only when `mutates_server_data` is false. It is asynchronous. |
| `.lifecycle.lastFetchSucceeded` | A Boolean. |
| output keys | Plain properties, such as `.results`, `.result`, `.output`. |

A scripted property value cannot call `execute()` or `refresh()`. [DOC]

The call uses the ID of the instance, not the label. [VID KaB-zywNRTo 10:00]

Client scripts in UI Builder are modern JavaScript, so template literals work. [VID E9FhNpk0Mwk 4:58]

To find where a page runs a data resource, search the scripts of the page for the ID of the data resource. [VID 7pirVxwtmEY 15:44]

The copied List template page in the Cafeteria application uses both calls. Its client scripts call `api.data.setListPreference.execute({...})` and `api.data.getListPreferences.refresh()`. Both entries have the mode `EXPLICIT` (see 5.7.2). [GH]

`execute()` also works from a timer in a client script include. In test PV110-T13 the clock of a small game reached 0, and the include called `api.data.save_score.execute({ score })`. Each game wrote one row, for the right player. [TEST] The page maps `DATA_OP_SUCCEEDED` and `DATA_OP_FAILED` of the data resource to a second script, which shows the answer. The result file does not record that text as seen. [UNSURE]

**A double click on Save.** In test PV110-T4 the script set a state `isSaving` before the call, the Save button was disabled by that state, and the script stopped when the state was already set. A double click then made one incident, on both paths. [TEST] In the second run of test PV110-T13 a column with a unique key and a save by a data broker gave exactly one row for each of 10 games. [TEST]

### 5.8.6 Refresh after a write

A write does not refresh other data resources. [VID 9pZ3WQDjwVs 10:57]

Put a Refresh handler on the **Operation Succeeded** event of the data resource that writes. [VID RcQJLoa5jLA 35:25]

Do not put the Refresh after the Execute on the same click event. Handlers on one event do not wait for each other. The refresh can run before the write ends. [VID RcQJLoa5jLA 35:25]

A standard page of the platform uses this order on one event. First it executes a write. Then it runs a client script. Then it refreshes a read. [VID O4mu-BL92Yo 23:10]

After a write, refresh every data resource that gives data to the page, and the aggregations too. [VID ldZicE9rfmg 30:52]

Test UIBT-26 confirmed the first rule. An `EXECUTE` on Create Record made one record. The count of a Look Up Records entry on the same page stayed at 0. A second button ran `REFRESH` on that entry, and the count went to 1. [TEST] The test did not put the `REFRESH` on the Operation Succeeded event.

### 5.8.7 When the automatic refresh does not happen

The sources do not agree on when an eager data resource runs again by itself.

| Statement | Evidence |
|---|---|
| A change of a bound input runs the data resource again. | [VID 9cmCOxE2gaY 32:55] |
| A change of client state that is bound inside the Conditions input does not run it again. Add a Refresh handler. | [VID NxDBVxHlNJU 39:57] |
| A whole Conditions input bound to client state did refresh by itself in one dashboard demo. | [VID D_1qP3bbP34 20:03] |
| The expected refresh did not happen in a live demo. A call to `refresh()` fixed it. | [VID tEdB-0AZzyU 20:28] |
| A new route to the same sub page with new parameters does not run eager data resources again. Refresh on the page property changed event. | [VID Y8gfGxmj-zM 259:05] |
| The product speaker has "seen some weird things happen" with a binding inside a condition property. His fix is explicit mode and a Refresh handler. | [VID jFENqplU9bE 53:26] |
| A look-up in a sub page did not run again after a change of client state. After a hard reload it worked with no Refresh handler. The speaker blames a cache. | [VID 2EV9klT590g 49:21] |

Test UIBT-111 tested the first three rows. [TEST] All three statements hold.

| Row | Case in the test | Result |
|---|---|---|
| 1 | A transform input bound to client state. A whole `encodedQuery` bound to client state. | The data resource ran again by itself in both cases. |
| 2 | Client state inside a `CONCAT` formula in `encodedQuery` | The look-up did NOT run again (2 tries). Add a Refresh handler. |
| 3 | The whole `encodedQuery` from one `STATE_BINDING` | The look-up ran again by itself: 17, then 6, then 17 rows. |

Rows 4 to 7 are not tested: a sub-page with new route parameters, the cache after a hard reload and the live demo. [UNSURE] One related fact: a `CACHE_ONLY` entry survived a normal page reload in the same tab (test UIBT-208). [TEST] A hard reload that skips the cache was not tested. [UNSURE]

The stored `REFRESH` target in 5.8.4 shows that the platform itself refreshes a look-up on `MACROPONENT_PROPERTY_CHANGED`. [PDI]

**A return to an open page does not load it again.** The app shell keeps a page alive when the user goes to another page (test OPS-1). [TEST] `MACROPONENT_READY` does not fire again (code read, chapter 6, section 6.9.2). [PDI] So `MACROPONENT_READY` and an eager data resource are no way to show new rows after a return. In test PV110-T13 the page Scores listened to the property `screen` and called `refresh()` when `isActive` changed to `true`. The new score showed with no reload. [TEST] In test PV110-T3 the same way worked for a list of incidents on both paths: new incidents and a changed short description showed after a press on the Home icon. [TEST] Chapter 4, section 4.10.1, has the event and its trap: the shell sends `screen` often with the same value.

A page can draw before the first answer of a data resource arrives. A page of OPS-1 then showed the wrong part for a moment. Give the state a first value such as "unknown", and show neither part while it holds. [TEST]

## 5.9 Data binding

### 5.9.1 The three ways to set a property

Every property of a component or a data resource has three input modes. [VID lkPvRoFqmXs 9:15]

| Mode | What you enter |
|---|---|
| Static | A fixed value. |
| Bind data | A binding or a formula. |
| Use script | A script that returns the value. |

Any property can be bound: string, boolean, choice, reference, array or object. [VID QjHOqdHRybk 52:56]

To bind, hover the property and click the icon **Bind data or use scripts**. [VID 7pirVxwtmEY 4:48]

A value that you type in static mode stays text. A binding that you type there reaches the component as the literal text. [VID sWBpJKOoWrs 39:04]

A change from script mode to static mode and back loses the script. [VID o_B8bIiOTOU 25:44]

### 5.9.2 The binding roots

The character `@` starts a binding. [DOC]

| Root | Reads | Example | Evidence |
|---|---|---|---|
| `@context.props.<name>` | Page properties and URL parameters. | `@context.props.table` | [DOC] |
| `@context.session.<path>` | The session and the user. | `@context.session.user.firstName` | [DOC] |
| `@context.app.<name>` | Page properties of the experience. | `@context.app.listConfigId` (address `["listConfigId"]`, category `app`) | [GH] |
| `@data.<id>.<path>` | The output of a data resource or controller. | `@data.lookup_record_1.result.number.displayValue` | [DOC] |
| `@state.<name>` | A client state parameter. | `@state.title` | [DOC] |
| `@elements.<component_id>.<property>` | A property of another component on the page. | `@elements.list_menu_1.selectedListId` | [DOC] |
| `@payload.<field>` | The payload of the event, inside an event handler. | `@payload.value` | [DOC] |
| `@item.value.<property>` | The current item, inside a repeater. | `@item.value.number.displayValue` | [DOC] |
| `@item.index` | The index of the current item, inside a repeater. | `@item.index` | [VID KhySvnQ0j28 30:22] [SHARE] |

When you type `@`, the builder offers `context`, `app`, `props`, `session`, `data` and `state`. Inside a repeater it also offers `item`. [VID KhySvnQ0j28 31:11]

The official documents do not list `@context.app.<name>`. One video and its application files prove the form. [VID pZD_ClasOGc 3:49] [GH]

In the video, the speaker binds the **Configuration** property of the list menu to `@context.app.listConfigId`. The page of the Cafeteria application stores that binding this way. [GH]

```json
"configurationId": {"binding": {"address": ["listConfigId"], "category": "app"}, "type": "CONTEXT_BINDING"}
```

The value comes from a `sys_ux_page_property` row of the experience with the name `listConfigId`. Chapter 3 covers that table. [GH]

A binding to `@context.app.<name>` with no such row gives no value. The same page binds `actionConfigId` this way, and the application has no `actionConfigId` row. [GH]

For a controller, the path goes from the top level to the output property. Examples are `@data.gform.table` and `@data.list_controller_1.tableLabel`. [DOC]

On a record page, the form controller has the ID `record`. A binding reads a field at `@data.record.form.fields.<field>.value`. [VID gIePb4VuGaY 10:59]

### 5.9.3 How the page stores a binding

A page does not store the `@` text. It stores a typed value. A typed value is a JSON object with a `type` key. [GH] [PDI]

| What you enter | Stored `type` | Stored shape |
|---|---|---|
| A fixed value | `JSON_LITERAL` | `{"type":"JSON_LITERAL","value":"section"}` |
| A fixed text to translate | `TRANSLATION_LITERAL` | `{"type":"TRANSLATION_LITERAL","value":{"code":null,"message":"Yes","comment":""}}` |
| `@context.props.x` | `CONTEXT_BINDING`, category `props` | `{"type":"CONTEXT_BINDING","binding":{"address":["sysId"],"category":"props"}}` |
| `@context.session.user.firstName` | `CONTEXT_BINDING`, category `session` | `{"type":"CONTEXT_BINDING","binding":{"address":["user","firstName"],"category":"session"}}` |
| a page property of the experience | `CONTEXT_BINDING`, category `app` | `{"type":"CONTEXT_BINDING","binding":{"address":["view"],"category":"app"}}` |
| `@data.record.acl` | `DATA_OUTPUT_BINDING` | `{"type":"DATA_OUTPUT_BINDING","binding":{"address":["record","acl"]}}` |
| `@state.bare` | `STATE_BINDING` | `{"binding":{"address":["bare"]},"type":"STATE_BINDING"}` |
| `@elements.list_nav.view` | `ELEMENT_BINDING` | `{"binding":{"address":["list_nav","view"]},"type":"ELEMENT_BINDING"}` |
| `@payload.id` | `EVENT_PAYLOAD_BINDING` | `{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["id"]}}` |
| `@item.value.view` | `REPEATER_ITEM_BINDING`, category `value` | `{"type":"REPEATER_ITEM_BINDING","binding":{"address":["view"],"category":"value"}}` |
| `@item.index` | `REPEATER_ITEM_BINDING`, category `index` | `{"binding":{"address":[],"category":"index"},"type":"REPEATER_ITEM_BINDING"}` |
| An object of typed values | `MAP_CONTAINER` | `{"container":{"query":{"type":"JSON_LITERAL","value":null}},"type":"MAP_CONTAINER"}` |
| An array of typed values | `LIST_CONTAINER` | `{"container":[ ... ],"type":"LIST_CONTAINER"}` |
| A formula | `CLIENT_TRANSFORM` | see 5.10.3 |
| A comparison or a calculation | `BINARY` | see 5.10.4 |
| A negation | `UNARY` | see 5.10.4 |
| A script | `CLIENT_TRANSFORM_SCRIPT` | see 5.11.3 |
| A value for each breakpoint | `CLIENT_RESPONSIVE_QUERY` | see below |

The stored shapes are real. [GH] [SHARE] [PDI]

**A value for each breakpoint.** A breakpoint is a page width at which the layout changes. A property can have one value for each breakpoint. The stored type is then `CLIENT_RESPONSIVE_QUERY`. [GH]

```json
"hideLabel": { "type": "CLIENT_RESPONSIVE_QUERY",
               "value": { "default": { "type": "JSON_LITERAL", "value": false },
                          "queries": [ { "queryId": "custom_ff_1", "value": { "type": "JSON_LITERAL", "value": false } },
                                       { "queryId": "custom_ff_2", "value": { "type": "JSON_LITERAL", "value": true } } ] } }
```

| Key in `value` | What it holds |
|---|---|
| `default` | A typed value for all widths that no entry of `queries` covers. |
| `queries[].queryId` | A key of `sys_ux_macroponent.form_factors`, here `custom_ff_1` and `custom_ff_2`. |
| `queries[].value` | A typed value for that breakpoint. |

All rows are [GH]. The example is from a GitLab application that was exported in December 2025.

Both inner values in the example are `JSON_LITERAL`. A binding inside a `CLIENT_RESPONSIVE_QUERY` works. In test UIBT-118 a `CLIENT_TRANSFORM` with a `STATE_BINDING` worked as the default value and as a query value. [TEST]

This type is not in the count table below. That count comes from older GitHub pages. Chapter 7 covers breakpoints and `form_factors`.

The left column pairs each text form with a stored type. The pairing follows from the meaning of each type in our notes. The `@` texts for `record.acl`, `bare`, `list_nav.view`, `id` and `view` are our writing of those stored addresses. [UNSURE]

The first element of a `DATA_OUTPUT_BINDING` address is the `elementId` of the data resource. The rest is the path into the output. [GH]

So `@data.lookup_record_1.result.number.displayValue` has the address `["lookup_record_1","result","number","displayValue"]`. Test UIBT-25 proved the address form for Look Up Records: `["look_up_records_1","results",0,"number","displayValue"]` read the field at runtime. [TEST] UIBT-25 The index works as the number `0` and as the string `"0"`. The test did not use the key `result` of a single-record resource.

Test UIBT-25 proved the rule for Look Up Records ("Look up multiple records"). [TEST] A field of one row has this address:

```json
["look_up_records_1","results",0,"number","displayValue"]
```

The form is `[<data resource id>,"results",<index>,"<field>","displayValue"]`. The index works as the number `0` and as the string `"0"`. The address `["look_up_records_1","results","length"]` gives the number of rows. [TEST]

Two stored addresses support that reading. One is for a GraphQL data broker (see 5.4.2). The other is for a proxy data broker (see 5.4.6). In both, each part of the path is one array element. [GH]

A `STATE_BINDING` address can also be deep. The address `["navigationPayload","fields","sysId"]` reads a key inside an object in client state (see 5.7.2). [GH]

Inside a controller preset, the address starts at the output name of the controller. No element ID comes first. [GH]

Some platform records use the `@` text as a short form inside JSON strings, for example `"@context/field"` in `sys_ux_macroponent.root_component_config`. [PDI]

How often each type occurs in the GitHub sample pages. [GH]

| `type` | Count |
|---|---|
| `JSON_LITERAL` | 6607 |
| `TRANSLATION_LITERAL` | 746 |
| `DATA_OUTPUT_BINDING` | 609 |
| `BINARY` | 598 |
| `MAP_CONTAINER` | 316 |
| `EVENT_PAYLOAD_BINDING` | 313 |
| `CONTEXT_BINDING` | 310 (`props` 251, `app` 44, `session` 22) |
| `STATE_BINDING` | 129 |
| `UNARY` | 96 |
| `REPEATER_ITEM_BINDING` | 82 |
| `CLIENT_TRANSFORM_SCRIPT` | 80 |
| `LIST_CONTAINER` | 76 |
| `CLIENT_TRANSFORM` | 47 |
| `ELEMENT_BINDING` | 1 |

`ELEMENT_BINDING` does not occur in the ServiceNow Share files. [SHARE]

The copied List template page of the Cafeteria application has one. The list reads the property `view` of the list menu component `list_nav`. [GH]

```json
"view": {"binding": {"address": ["list_nav", "view"]}, "type": "ELEMENT_BINDING"}
```

So the List template of the platform uses `ELEMENT_BINDING`. Each page that copies the template has it too. [GH]

### 5.9.4 The binding dialog: Pill view and JSON view

The binding dialog has two tabs: **Data types** and **Formulas**. [DOC]

The **Data types** tab lists page properties, data resources, client states and the repeater. [DOC]

![The dialog "Bind data to Label" with the tabs Data types and Formulas. Data types lists Page properties, Data resource and Client states.](../images/req-ch05-05.jpg)

The dialog has two modes: **Bind data using drag and drop** (Pill view) and **Use script** (JSON view). [DOC]

The low-code JSON editor works only for properties "that have a schema and whose JSON input matches said schema". [DOC]

How to place a pill. [VID OwlxigbrcMU 27:17]

1. Click through the objects to the value that you want.
2. Click the up arrow, or double-click, or drag the value to the expression area.
3. Remove the old pill with the X if there is one.
4. Click **Apply**.

The binding is not saved until you click **Apply**. [VID A1Cun1VSUAY 41:55]

After **Apply**, the pill shows its current value in parentheses. [VID OwlxigbrcMU 27:17]

The figure in section 5.2.2 shows such a pill: `userGreeting (null)`. [PDI]

The dialog marks arrays with square brackets and objects with braces. [VID OwlxigbrcMU 27:17]

Data sources show as blue pills. Formulas show as purple pills. [VID qFDvGFJDQv8 27:44]

A toggle switches to typed entry for values with no schema. [VID OwlxigbrcMU 27:17]

Speakers date this visual dialog to the Washington release. Before it, users typed bindings by hand. [VID m8g-rq7ycQs 16:53]

The output view of a data resource has the same two views, Pill view and JSON. [PDI]

**Limits of the picker that speakers met.** [VID cdXXnohwDyY 38:28] [VID foQ2zFjDTQI 43:24] [VID eUfMmTq0StU 41:21]

- The picker does not offer the outer repeater item inside a nested repeater.
- The picker did not offer the repeater item for the **Hide component** property.
- Some event payloads have no schema, so the picker offers no fields.
- The picker does not offer the data resource itself in its own success event.

The picker uses schemas. A JSON client state parameter has no schema, so the picker stops at its top level. [VID cXkMWtMmHL8 31:56]

**Problems with typed bindings that speakers met.**

- The `@` list did not open until the page was saved once. [VID U0ypBJ72syQ 32:22]
- In an older release, a choice from the list did not add the `@`. One speaker dates the fix to the Utah release. [VID cXkMWtMmHL8 24:37] [VID cHo_uWPeoec 24:22]
- `@data` left the list until the speaker loaded UI Builder again. [VID KhySvnQ0j28 53:44]
- A double-click on a pill did not always place it. A drag worked. [VID BGqsCO4YC9M 39:01]

A later store release in May 2024 gave the output view of a data resource a click-through tree and a JSON view. [VID m0IgJA-F8ew 20:57]

### 5.9.5 Rules for bindings

**A binding gives the whole value.** You cannot put text before or after a plain binding. Use a formula or a script for that. [VID O4mu-BL92Yo 43:48]

In the Quebec release, one property could not mix fixed text and a binding at all. [VID xEb6-E0Xk1w 54:27]

**A binding is one-way.** An input bound to `@state.name` shows the value. It does not write the typed text back. Add a handler that updates the client state parameter. [VID P_y1r0GncR4 27:53]

**Bind to `value` or `displayValue`, not to the field object.** A record field in a look-up output is an object. A binding to the object shows "undefined" or "[object Object]". [VID 8N9ciNzzrwc 12:13] Inside `CONCAT` the object makes the whole text empty, with no error (test OPS-1). [TEST]

Use `.value` for filters and comparisons. For a reference field, `.value` is the sys_id. [VID gIePb4VuGaY 36:45]

**Some properties want a record object.** One component property that expects a record needed an object with the display value and the sys_id. A sys_id text alone failed. [VID 06CGO3sGKBI 44:10]

**A plain value has no `.value`.** A Boolean from a transform is a plain value. `@item.value.added` worked, and `@item.value.added.value` did not. [VID Lmdcura6wz4 44:18]

**A binding can be a Boolean expression.** Examples are `!@state.titleEditable` and a comparison of two bindings. [VID KhySvnQ0j28 37:46]

**Session values need no data resource.** Bind to `@context.session.user.sys_id` to filter by the current user. [VID cdXXnohwDyY 19:44]

**Components do not care where data comes from.** The format must fit the property. [VID QjHOqdHRybk 51:19]

## 5.10 Formulas

### 5.10.1 What a formula is

A formula is a function in the binding dialog. It needs no script. [DOC]

Each formula in the **Formulas** tab shows a description, the input types, the output and an example. [VID OwlxigbrcMU 29:45]

Text in a formula must be in quotes. [VID Q4BEYCAm_7c 5:53]

The formula editor is not JavaScript. [VID iJwIVgBoi8I 18:42]

Speakers advise formulas before scripted property values, because others can find and read them more easily. [VID NxDBVxHlNJU 46:40]

One video dates the formula editor to the San Diego release. [VID qFDvGFJDQv8 24:57]

### 5.10.2 The documented functions

The official documents list these general functions. [DOC]

![The Formulas tab of the binding dialog. It shows the function groups and the detail of CONCAT.](../images/req-ch05-06.jpg)

| Function | Signature | Example | Result |
|---|---|---|---|
| `CONCAT` | `CONCAT(value)` | `CONCAT("Welcome, ",@context.session.user.firstName)` | Joins the values into one text. |
| `EMPTY` | `EMPTY(value)` | `EMPTY(@context.session.user.roles)` | True if the value is null or undefined. |
| `IF` | `IF(if, then, else)` | `IF(@context.props.bare,"bare page","not bare page")` | The second value if the first is true, else the third. |
| `LEN` | `LEN(list)` | `LEN([1,2,3])` | The number of items. For a string it returns 0 (test UIBT-29). [TEST] |
| `PICK` | `PICK(array, field)` | `PICK(@context.session.user.preferences,"name")` | A new array with that field of each item. |
| `RANGE` | `RANGE(from, to)` | `RANGE(1,10)` | An array of numbers. |
| `SUM` | `SUM(array)` | `SUM([1,2,3])` | The sum of the numbers. |
| `TRANSLATE` | `TRANSLATE(text)` | `TRANSLATE("Welcome back")` | The translated text. |

The description of `TRANSLATE` in the source document is wrong. It describes a function that replaces characters. Treat the description as not confirmed. [UNSURE]

The official documents also list operators that test arrays. There are three families with the same ten endings. [DOC]

| Family | Meaning | The ten endings |
|---|---|---|
| `ALL_` | True if all items pass the test. | `EMPTY`, `EQ`, `GT`, `GTE`, `LT`, `LTE`, `NEQ`, `NOTEMPTY`, `NOTONEOF`, `ONEOF` |
| `ANY_` | True if one or more items pass the test. | the same ten |
| `WHERE_` | "Extract records where ..." | the same ten |

So the full names are `ALL_EMPTY`, `ALL_EQ` and so on, to `WHERE_ONEOF`. That gives 30 operators. [DOC]

The documents show a condition in this form. [DOC]

```
[Impact][ALL_ONEOF][1 - High, 2 - Medium]
```

Videos name more formula kinds: logical, arithmetic, comparison and negation. They name `NOT`, an equals formula, divide and multiply. [VID qFDvGFJDQv8 24:57] [VID ZH2_iP08dk0 35:23]

One formula "returns true if the value occurs in the string or array". That speaker found no formula that filters an array. [VID OwlxigbrcMU 29:45]

In an older release, `IF` did not take an expression as its first argument. [VID cXkMWtMmHL8 39:29]

`IF` takes three arguments. [VID h24e-6Db9Y8 31:53]

In one demo, `true` and `false` had to be quoted texts for the formula to pass the check. [VID iJwIVgBoi8I 18:42]

### 5.10.3 How the page stores a formula

A formula is a typed value of type `CLIENT_TRANSFORM`. It has an `operator` and a list of `operands`. [GH] [SHARE]

A real `CONCAT`. [GH]

```json
{"transform":{"operands":{"container":[
    {"binding":{"address":["record","displayValue"]},"type":"DATA_OUTPUT_BINDING"},
    {"type":"JSON_LITERAL","value":" has been created."}],"type":"LIST_CONTAINER"},"operator":"CONCAT"},"type":"CLIENT_TRANSFORM"}
```

A real `IF`. [SHARE]

```json
{"transform":{"operands":{"container":[
    {"binding":{"address":["navHidden"]},"type":"STATE_BINDING"},
    {"type":"JSON_LITERAL","value":"panel-display-left-expand-outline"},
    {"type":"JSON_LITERAL","value":"panel-display-left-collapse-outline"}],"type":"LIST_CONTAINER"},"operator":"IF"},"type":"CLIENT_TRANSFORM"}
```

A real `EMPTY`. [SHARE]

```json
{"transform":{"operands":{"container":[{"binding":{"address":["item","table"]},"type":"EVENT_PAYLOAD_BINDING"}],"type":"LIST_CONTAINER"},"operator":"EMPTY"},"type":"CLIENT_TRANSFORM"}
```

Formulas can be nested. An operand can be another typed value of any type. [GH]
For `CONCAT`, an operand must end at a last value such as `["record","displayValue"]`. With a whole field object the text is empty, and no error shows (test OPS-1). [TEST]

The `operator` values in stored pages. [GH] [SHARE]

| `operator` | GitHub sample pages | ServiceNow Share files | In the documented list? |
|---|---|---|---|
| `IF` | 24 | 50 | yes |
| `CONCAT` | 16 | 18 | yes |
| `LEN` | 6 | 25 | yes |
| `INDEXOF` | 1 | 6 | no |
| `EMPTY` | not seen | 5 | yes |
| `INCLUDES` | 2 | not seen | no |
| `STRING` | not seen | 2 | no |
| `SLICE` | 1 | not seen | no |

So stored pages use four operators that the documented list does not have: `INDEXOF`, `INCLUDES`, `STRING` and `SLICE`. [GH] [SHARE]

We did not find `PICK`, `RANGE`, `SUM`, `TRANSLATE` or the array operators in stored pages. We could not confirm their stored names. [UNSURE]

### 5.10.4 Comparisons, calculations and negation

A comparison or a calculation is a typed value of type `BINARY`. It has `left`, `operator` and `right`. [GH]

```json
{"operation":{"left":{"binding":{"address":["hideForm"]},"type":"STATE_BINDING"},"operator":"EQUAL","right":{"type":"JSON_LITERAL","value":true}},"type":"BINARY"}
```

A `BINARY` that has a formula on the left side. It gives the length of a list minus one. [SHARE]

```json
{"operation":{"left":{"transform":{"operands":{"container":[{"binding":{"address":["settings","menu_items"]},"type":"STATE_BINDING"}],"type":"LIST_CONTAINER"},"operator":"LEN"},"type":"CLIENT_TRANSFORM"},"operator":"SUB","right":{"type":"JSON_LITERAL","value":1}},"type":"BINARY"}
```

| `BINARY` operator | GitHub sample pages | ServiceNow Share files |
|---|---|---|
| `OR` | 217 | 90 |
| `EQUAL` | 184 | 127 |
| `NOT_EQUAL` | 140 | 60 |
| `AND` | 74 | 37 |
| `>` | 1 | 7 |
| `SUB` | not seen | 2 |
| `<=` | not seen | 1 |
| `ADD` | not seen | 1 |

All rows are [GH] and [SHARE].

A negation is a typed value of type `UNARY`. It has `operand` and `operator`. [GH]

```json
{"operation":{"operand":{"binding":{"address":["phoneNumber"]},"type":"STATE_BINDING"},"operator":"NOT"},"type":"UNARY"}
```

The `UNARY` operators that we saw are `NOT` and `NEGATE`. `NEGATE` occurs once. [GH]

An event target can carry a `BINARY` in its `conditional` key. The target then runs only when the value is true. [GH]

## 5.11 Scripted property values

### 5.11.1 The function

The **Use script** mode holds one function. The function returns the value of the property. [DOC]

```js
function evaluateProperty({ api, helpers }) {
	return `Only ${api.context.props.sysId}`;
}
```

That example is from the official documents. [DOC]

The full wrapper with its comment block, from a video description. [VID 4RE0EzG6bjk 25:57]

```js
/**
 * @param {params} params
 * @param {api} params.api
 * @param {TransformApiHelpers} params.helpers
 */
function evaluateProperty({ api, helpers }) {
    var field = [{ "label": "Priority", "value": api.data.record.form.fields.priority.displayValue },
                 { "label": "Short Discription", "value": api.data.record.form.fields.short_description.displayValue }];
    return field;
}
```

The body must return the value itself. A whole second function inside the wrapper returns nothing. [VID T4s4rCz5iVw 54:35]

### 5.11.2 What the script can read and what it cannot do

| The script can read | How |
|---|---|
| Page properties | `api.context.props.<name>` |
| Session | `api.context.session.user.<key>` |
| Client state | `api.state.<name>` |
| Data resource output | `api.data.<id>.<path>` |
| The repeater item | `api.item.value.<field>` |

The first four rows are in the script reference. [DOC]

`api.item` is from videos and from stored scripts. [VID WZOMQ0tZxJ0 8:14]

The rules from the script reference. [DOC]

- The `api` object is read-only in a scripted property value.
- The script cannot be asynchronous.
- The script cannot call `api.emit()`.
- The script cannot call `api.setState()`.
- The script cannot call a method of `api.data.<id>`, such as `execute()` or `refresh()`.

The reference says that `helpers` is only for page scripts. The examples in the same documents still list `helpers` in the signature of `evaluateProperty`. [DOC]

Common uses are a text with a value in it, a list made with `.map`, and a filtered list. Another use is a Boolean for a property such as **Hide component**. [VID mEhtN5SslZ8 8:04] [VID cdXXnohwDyY 40:10]

A real inline script that returns a Boolean. [GH]

```js
function evaluateProperty({
    api
}) {
    return api.state.flagArticleContent && api.state.flagArticleContent.length > 0 ? false : true;
}
```

### 5.11.3 How the page stores a script

A scripted value is a typed value of type `CLIENT_TRANSFORM_SCRIPT`. There are two forms. [GH] [SHARE]

**Inline.** The script text is in the page JSON.

```json
{"type":"CLIENT_TRANSFORM_SCRIPT","script":{"apiVersion":"1.0.0","inlineScript":"function evaluateProperty({\n    api\n}) {\n    return api.state.flagArticleContent && api.state.flagArticleContent.length > 0 ? false : true;\n}","scriptSysId":null}}
```

**By reference.** The script is a row in `sys_ux_client_script` with `sys_ux_client_script.type` `transform`.

```json
{"script":{"apiVersion":"2.0.0","controllerElementId":null,"inlineScript":null,"scriptSysId":"9c7539a8c3a6a2100c8e9d777d0131a2","target":null},"type":"CLIENT_TRANSFORM_SCRIPT"}
```

| Key in `script` | What it holds |
|---|---|
| `apiVersion` | `1.0.0` or `2.0.0`. |
| `inlineScript` | The script text, or `null`. |
| `scriptSysId` | The sys_id of the `sys_ux_client_script` row, or `null`. |
| `controllerElementId` | `null` in our samples. Only the newer form has the key. |
| `target` | `null` in our samples. Only the newer form has the key. |

All rows are [GH] and [SHARE].

In the GitHub sample pages, 63 scripted values are by reference and 19 are inline. [GH]

On the test instance, 5403 rows of `sys_ux_client_script` have the type `transform`. [PDI]

**The name of the script row.** The builder names the row after the component and the property. We saw two patterns. [GH]

| Pattern of `sys_ux_client_script.name` | Example | Source |
|---|---|---|
| `<elementId>/<property>` | `viewport_gph/initiallyCollapsed` | The Cafeteria application, records from October 2024. |
| `<elementId>/<queryId>/<property>` | `stylized_text_1/now_default/text` | A GitLab application, records from December 2025. |

All rows are [GH].

`now_default` is the `queryId` of the default breakpoint. Both rows have `type` `transform`, `target` `macroponent` and `script_api_version` `2.0.0`. [GH]

We do not know which release changed the pattern. [UNSURE]

The name is a convention and not a key. Test UIBT-30 wrote a `sys_ux_client_script` row with `type` = `transform` and the name "UIBM T30 heading_1/label". A `CLIENT_TRANSFORM_SCRIPT` value named the row by `scriptSysId`, with `apiVersion` `2.0.0` and `inlineScript` = `null`. The property showed the script result. UI Builder opened the script. [TEST]

When UI Builder copies a page template, it copies these script rows too. The `scriptSysId` in the copy points at the new row. [GH]

The payload of an event can also be a script. The function then has the name `evaluateEvent`. [GH]

```js
function evaluateEvent({api, event}) {
	return {
    params: {
			tinyId: event.payload.tinyId,
			listId: event.payload.listId
		}
  };
}
```

Chapter 6 covers `sys_ux_client_script` field by field.

## 5.12 Bindings inside a repeater

A repeater is a component that draws its content once for each item of an array. [DOC]

You bind the **Data array** property of the repeater. Inside the repeater, you bind with `@item.value.<property>`. [DOC]

For rows of a look-up, the paths are these. [VID 9cmCOxE2gaY 32:00] [VID EkVXnbJxhko 8:18]

```
@item.value.number.displayValue
@item.value.sys_id.value
@item.value._row_data.uniqueValue
```

A binding to the item or to a field object shows "undefined". Go down to `.value` or `.displayValue`. [VID eOVuWMJaDrQ 5:05]

The order of the repeater is the order of the data resource. [VID h24e-6Db9Y8 36:04]

In a script, the current item is `api.item.value`. [VID mEhtN5SslZ8 8:04]

In a nested repeater, `api.item.value` in the script for the inner data array is the item of the outer repeater. [VID cdXXnohwDyY 40:10]

The stored form is `REPEATER_ITEM_BINDING` with the category `value` or `index` (see 5.9.3). In the ServiceNow Share files, `value` occurs 122 times and `index` 4 times. [SHARE] Test UIBT-33 wrote both categories by hand, and both work. [TEST] Chapter 7, section 7.11, has the node.

The property `css` of Stylized text takes such a binding too. In tests OPS-1, PV110-T13 and PV110-T14 each square of a repeater got its own colour from the item: [TEST]

```json
{"type":"REPEATER_ITEM_BINDING","binding":{"address":["css"],"category":"value"}}
```

Chapter 7 covers the repeater component itself.

## 5.13 Composite data: the EVAM tables

### 5.13.1 What EVAM does

EVAM takes rows from one or more tables. For each row it picks a view template and actions. The result is a list of cards of one shape. [PDI]

The platform uses EVAM for search results and for lists on landing pages. [PDI]

The tables have the prefix `sys_ux_composite_`. Their package is **Entity View Action Mapper (EVAM)**. [PDI]

Do not mix up two things with "composite" in the name. A composite data broker (`sys_ux_data_broker_composite`) joins data brokers. Composite data (`sys_ux_composite_data`) is an EVAM definition. [PDI]

![The EVAM tables. An arrow points from a reference field to the table that it names. The numbers 1 to 7 mark the seven rows of test UIBT-65. Dashed boxes are optional rows. The EVAM Data Resource gives the output `compositeDataViews` to the `data` property of the Data set.](../diagrams/ch05-evam.svg)

| Table | Label | Rows |
|---|---|---|
| `sys_ux_composite_data` | EVAM Definition | 14 |
| `sys_ux_composite_datasource` | EVAM Datasource | 12 |
| `sys_ux_composite_data_m2m_datasource` | EVAM Datasource M2M | 17 |
| `sys_ux_composite_data_filter` | EVAM Data Filter | 3 |
| `sys_ux_composite_datasource_filter` | EVAM Data Source Filter | 6 |
| `sys_ux_composite_data_template_predicate_bundle` | EVAM View Config Bundle | 20 |
| `sys_ux_composite_data_m2m_predicate_bundle` | EVAM View Config Bundle M2M | 21 |
| `sys_ux_composite_data_template_predicate` | EVAM View Config | 92 |
| `sys_ux_composite_data_template` | View Template | 114 |
| `sys_ux_predicate_m2m_action_assignment` | EVAM View Config Action Assignment M2M | 109 |
| `sys_ux_query_variable` | Composite Dataset | 0 |

All rows are [PDI]. All these tables extend `sys_metadata`. [PDI]

Test UIBT-65 made a working card list with one new row in each of seven of these tables. [TEST] The seven tables are `sys_ux_composite_data`, `sys_ux_composite_datasource`, `sys_ux_composite_data_m2m_datasource`, `sys_ux_composite_data_template_predicate_bundle`, `sys_ux_composite_data_m2m_predicate_bundle`, `sys_ux_composite_data_template` and `sys_ux_composite_data_template_predicate`. Section 5.13.11 gives the rows.

### 5.13.2 `sys_ux_composite_data` (EVAM Definition)

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_composite_data.name` | string(100), mandatory | The name. | `SOW - Announcements` |
| `sys_ux_composite_data.active` | boolean, default `true` | On or off. | `true` |
| `sys_ux_composite_data.base_filter_label` | translated_field, mandatory, default `Default` | The label of the base filter. | `Default` |
| `sys_ux_composite_data.query_parameters` | string(8000) | Help text: "JSON Object, describing parameters to be used with data source query variables". | empty in our samples |
| `sys_ux_composite_data.required_roles` | user_roles | Roles that can use the definition. | empty in our samples |
| `sys_ux_composite_data.sort_order` | choice, default `descend` | `descend` (Descending) or `ascend` (Ascending). | `descend` |

All rows are [PDI].

In the ServiceNow Share files, four definitions have only `name` and `active` filled. [SHARE] Test UIBT-65 wrote `name`, `active`, `base_filter_label` = `Default` and `sort_order` = `descend`. That definition gave cards. [TEST]

### 5.13.3 `sys_ux_composite_datasource` (EVAM Datasource)

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_composite_datasource.name` | string(100), mandatory | The name. | `SOW - Outages` |
| `sys_ux_composite_datasource.table` | table_name, mandatory | The table to read. | `cmdb_ci_outage` |
| `sys_ux_composite_datasource.condition` | conditions | Help text: "Query condition to filter data". | `active=true^requested_forDYNAMIC90d1921e5f510100a9ad2572f2b477fe^EQ` |
| `sys_ux_composite_datasource.encoded_query_script` | script | Help text: "Returns an encoded query to filter data". | empty in our samples |
| `sys_ux_composite_datasource.sort_by` | field_name | Label "Interleave Field". EVAM sorts or mixes the rows of several sources on this field. | `sys_updated_on` |
| `sys_ux_composite_datasource.active` | boolean, default `true` | On or off. | `true` |

All rows are [PDI]. The second `condition` example is from a GitHub application. [GH]

One speaker says that the data may not show when `sort_by` is empty. [VID dNVJZlYpABY 1:15] Test UIBT-65 wrote `table` = `incident`, `condition` = `active=true^priority=1^EQ` and `sort_by` = `sys_updated_on`. The cards showed only rows that fit the condition. [TEST] Test UIBT-139 then checked the order and the empty value. [TEST]

- **An empty `sort_by` gives no cards at all.** The Data set shows its empty state ("Contact your ServiceNow administrator for more information."). The console shows no error. So a generator must always fill `sys_ux_composite_datasource.sort_by`. This confirms the speaker.
- `sort_by` orders the cards, with the `sort_order` of the EVAM definition. With `sort_by` = `sys_updated_on` and `sort_order` = `descend`, the six cards were the six records updated last, newest first. A Table API read of the 17 matching incidents confirmed it.
- With `sort_by` = `number` the cards came in number order, descending.
- Only the user `admin` opened the page. An update set import and a second user were not run. [UNSURE]

A condition can call a script include. [PDI]

```
sys_idINjavascript:sn_sow.SOWBannerAnnouncements.getAnnouncementIds()^EQ
```

### 5.13.4 The link and filter tables

`sys_ux_composite_data_m2m_datasource` links a definition to a data source. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `sys_ux_composite_data_m2m_datasource.dataset` | reference to `sys_ux_composite_data` | The definition. |
| `sys_ux_composite_data_m2m_datasource.datasource` | reference to `sys_ux_composite_datasource` | The data source. |

Test UIBT-65 wrote one such row with `dataset` and `datasource` only. [TEST]

`sys_ux_composite_data_filter` is a named filter of a definition. [PDI] The filter rows are optional. Test UIBT-65 wrote no `sys_ux_composite_data_filter` row and no `sys_ux_composite_datasource_filter` row, and the cards showed. [TEST]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_composite_data_filter.dataset` | reference to `sys_ux_composite_data`, mandatory | The definition. | `20a4f1a073211010c342d5fdbdf6a7f3` (demo_evam_dataset) |
| `sys_ux_composite_data_filter.label` | translated_field, mandatory | The label. | `Assigned to me` |
| `sys_ux_composite_data_filter.order` | integer, default `100` | The order. | `100` |
| `sys_ux_composite_data_filter.active` | boolean, default `true` | On or off. | `true` |

`sys_ux_composite_datasource_filter` gives the condition of one named filter for one data source. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_composite_datasource_filter.name` | string(100), mandatory | The name. | `Tasks assigned to me` |
| `sys_ux_composite_datasource_filter.datasource` | reference to `sys_ux_composite_datasource`, mandatory | The data source. | `744b82a25b021010848b28582d81c75f` (task) |
| `sys_ux_composite_datasource_filter.datasource_table` | string(40), mandatory | The table of the data source. | `task` |
| `sys_ux_composite_datasource_filter.filter` | reference to `sys_ux_composite_data_filter`, mandatory | The named filter. | `808ed682737e10108d991e666bf6a793` (Assigned to me) |
| `sys_ux_composite_datasource_filter.condition` | conditions | Help text: "Additional filter for datasource". | `Assigned to is System Administrator` (display value) |
| `sys_ux_composite_datasource_filter.base_condition` | string(40) | No help text. | empty in our samples |
| `sys_ux_composite_datasource_filter.active` | boolean, default `true` | On or off. | `true` |

### 5.13.5 View config bundles and view configs

`sys_ux_composite_data_template_predicate_bundle` groups view configs. It has two fields of its own: `name` (string(100), mandatory) and `active` (boolean, default `true`). [PDI]

`sys_ux_composite_data_m2m_predicate_bundle` links a definition to a bundle. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_composite_data_m2m_predicate_bundle.dataset` | reference to `sys_ux_composite_data` | The definition. | `9264a1c353571010069addeeff7b121e` (ESC Portal Search) |
| `sys_ux_composite_data_m2m_predicate_bundle.predicate_bundle` | reference to `sys_ux_composite_data_template_predicate_bundle` | The bundle. | `d3120673c30320102ec1a589a840dd57` |
| `sys_ux_composite_data_m2m_predicate_bundle.order` | integer, mandatory | The order of the bundle. | `200` |

`sys_ux_composite_data_template_predicate` is one view config. It says which template to use for which rows. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_composite_data_template_predicate.name` | string(100), mandatory | The name. | `Announcements - Outages [Task]` |
| `sys_ux_composite_data_template_predicate.table` | table_name, mandatory | The table of the rows. | `cmdb_ci_outage` |
| `sys_ux_composite_data_template_predicate.condition` | conditions | The rows that this view config is for. | `task_numberISNOTEMPTY^EQ` |
| `sys_ux_composite_data_template_predicate.custom_condition` | string(500) | Help text: "Custom condition string". | empty in our samples |
| `sys_ux_composite_data_template_predicate.field_list` | field_list | Help text: "Comma-separated list of fields required for template". | `number,cmdb_ci,type,begin,end,duration,details,short_description,task_number,message` |
| `sys_ux_composite_data_template_predicate.custom_field_list` | string(1000) | Help text: "Comma-separated list of non-table fields required for template". | `ai_search_teaser_title,ai_search_teaser_text,navigation_url,document_index,child_docs` |
| `sys_ux_composite_data_template_predicate.order` | integer, mandatory | The order of the view config. | `8000` |
| `sys_ux_composite_data_template_predicate.predicate_bundle` | reference to `sys_ux_composite_data_template_predicate_bundle` | The bundle. | `ad6d992f77821110605b1aceca5a99c9` |
| `sys_ux_composite_data_template_predicate.ux_template` | reference to `sys_ux_composite_data_template` | The view template. | `e26b23af77021110605b1aceca5a99fd` |
| `sys_ux_composite_data_template_predicate.required_roles` | user_roles | Roles. | empty in our samples |
| `sys_ux_composite_data_template_predicate.active` | boolean, default `true` | On or off. | `true` |

All rows are [PDI].

Every field that the template maps must also be in the field list of the view config. [VID dNVJZlYpABY 5:00] Test UIBT-65 followed this rule, also for the dot-walked field `caller_id.name`. [TEST] The test did not try a mapped field that the field list lacks.

`sys_ux_composite_data_template_predicate.condition` can stay empty. The view config then fits every row of its table (test UIBT-65). [TEST] The test wrote the link row with `dataset`, `predicate_bundle` and `order` = `100`. It wrote the view config with `predicate_bundle`, `ux_template` and `order` = `100`. [TEST]

One speaker says that a new view config is not active by default. The dictionary default on the test instance is `true`. The two sources do not agree. [VID dNVJZlYpABY 3:15] [PDI]

In one ServiceNow Share application, `predicate_bundle` and `order` are empty on the view configs. We did not trace how those view configs reach their definition. [SHARE] [UNSURE]

### 5.13.6 `sys_ux_composite_data_template` (View Template)

| Field | Type | What it holds |
|---|---|---|
| `sys_ux_composite_data_template.name` | string(100), mandatory | The name. |
| `sys_ux_composite_data_template.active` | boolean, default `true` | On or off. |
| `sys_ux_composite_data_template.template` | json | Help text: "JSON Object, describing EVAM template which constitutes Seismic component and its properties mapping with entity-fields and Declarative actions". |

All rows are [PDI].

A real `template` from the test instance, shortened where the dots are. [PDI]

```json
{"component":"now-card-evam-record",
 "staticValues":{"highlightedHeaderIcon":{"translatable":false,"key":"fire-outline"},"highlightedHeaderBkgColor":{"translatable":false,"key":"critical"},
                 "textHeaderLabel":{"translatable":true,"key":"Outage"},"detailLabelOne":{"translatable":true,"key":"Configuration item"},"detailLabelTwo":{"translatable":true,"key":"Task"}, …},
 "mappings":{"highlightedHeaderLabel":"type","titleLabel":"short_description","subtitle":"message","detailValueOne":"cmdb_ci","detailValueTwo":"task_number"},
 "actionMappings":{"clickAction":"sow_announcement_open_record","overflowActions":["sow_announcement_open_outage_task"]}}
```

A complete real `template` from a GitHub application. [GH]

```json
{"component":"now-card-evam-record",
 "staticValues":{"highlightedHeaderIcon":{"translatable":false,"key":"clock-outline"},
                 "highlightedHeaderBkgColor":{"translatable":false,"key":"positive"},
                 "detailLabelOne":{"translatable":true,"key":"State"},
                 "detailLabelTwo":{"translatable":true,"key":"Number"}},
 "mappings":{"highlightedHeaderLabel":"due_date","titleLabel":"short_description","detailValueOne":"state","detailValueTwo":"number"},
 "actionMappings":{"clickAction":"navigation"}}
```

| Key | What it holds |
|---|---|
| `component` | The tag of the card component. Seen: `now-card-evam-record`, `sn-search-result-evam-card`. |
| `staticValues` | Fixed properties of the card. Each has `translatable` and `key`. |
| `mappings` | Card property to record field. A dot-walked field such as `caller_id.name` is allowed. |
| `actionMappings.clickAction` | The `action_name` of a declarative action assignment. |
| `actionMappings.overflowActions` | An array of `action_name` values. |

All rows are [PDI] and [GH].

A declarative action is an action that a record defines without page code. Chapter 10 covers it.

Test UIBT-65 wrote a template with the component `now-card-evam-record` and these `mappings` keys: `highlightedHeaderLabel`, `textHeaderLabel`, `titleLabel`, `subtitle`, `detailValueOne` and `detailValueTwo`. The cards showed every mapped value. The dot-walked field `caller_id.name` showed the caller name. [TEST] `actionMappings` can be `{}`. A card then has no click action. [TEST]

The insert of that template queued two session messages. They showed later as red alerts on the next workspace page. [TEST]

```text
WARNING: The View Template is missing a mapping to the 'cardLabel' field. Please add a mapping to this field or accessibilty issues may occur
WARNING: The View Template is missing a mapping to the 'buttonLabel' field. ...
```

The instance still stored the row, and the cards rendered. A generator should add `cardLabel` to `mappings`. Test UIBT-139 tested both keys. [TEST]

- `mappings.cardLabel` sets the `aria-label` of the card (`now-card`). It is the accessible name of the card. With `cardLabel` = `number` the label was "INC0007001". With no `cardLabel` the label falls back to the title text.
- `staticValues.buttonLabel` = `{translatable:true, key:"UIBM T139 Open"}` is stored. No element and no attribute shows the text on a card with no action. So `buttonLabel` matters only for a card with an action. A card with an action was not tested. [UNSURE]

### 5.13.7 `sys_ux_predicate_m2m_action_assignment`

This table links a view config to a declarative action assignment. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_predicate_m2m_action_assignment.predicate` | reference to `sys_ux_composite_data_template_predicate` | The view config. | `416a64c8ff85831006ddffffffffffb0` |
| `sys_ux_predicate_m2m_action_assignment.declarative_action_assignment` | reference to `sys_declarative_action_assignment` | The action. | `d46f400473211010c342d5fdbdf6a7cf` (navigation) |

The values in `actionMappings` of the template are the `action_name` values of these linked actions. [PDI]

The action rows are optional. Test UIBT-65 wrote no `sys_ux_predicate_m2m_action_assignment` row, and the cards showed. [TEST]

The click reaches the page through a row in `sys_ux_addon_event_mapping`. One real row has `source_da` `sow_announcement_open_banner_link` and `source_element_id` `announcements_data_set`. [PDI]

### 5.13.8 `sys_ux_query_variable`

The label is "Composite Dataset". It has two fields: `name` (string(100), mandatory) and `default_value` (string(40)). It has no rows on the test instance. [PDI] Test UIBT-65 wrote no row here, and the card list worked. [TEST]

### 5.13.9 A full EVAM chain on the test instance

The definition "SOW - Announcements" has the sys_id `bb194caac3023010965e070e9140dd50`. Its scope is `sn_sow`. Its `sort_order` is `descend`. [PDI]

| Part | Record | Key values |
|---|---|---|
| Data source 1 | SOW - Outages | `table` `cmdb_ci_outage`; `sort_by` `sys_updated_on` |
| Data source 2 | SOW - Banner Announcements | `table` `sys_ux_banner_announcement`; `sort_by` `sys_created_on` |
| Bundle | SOW - Announcements | linked with `order` `100` |
| View config | Announcements - Outages [Task] | `table` `cmdb_ci_outage`; `condition` `task_numberISNOTEMPTY^EQ`; `order` `8000` |
| View config | Announcements - Banner Announcements (No Link) | `table` `sys_ux_banner_announcement`; `order` `300` |
| Template | SOW - Announcements - Outage | the first JSON in 5.13.6 |

All rows are [PDI].

The `condition` of data source 1. [PDI]

```
beginISEMPTY^ORbegin<=javascript:gs.endOfToday()^endISEMPTY^ORend>=javascript:gs.beginningOfToday()^EQ
```

The 14 definitions on the test instance by scope. [PDI]

| Scope | Definitions |
|---|---|
| `global` | demo_evam_dataset; Service Portal Search; [NAVA] Virtual Agent Search |
| `polaris_app_shell` | Next Experience Landing Page - My Approvals Dataset; Unified Nav Landing Page - My Requests Dataset |
| `sn_sow` | SOW - Announcements; AI Search For Next Search SOW |
| `sn_sow_inc` | Service desk incident |
| `sn_sow_interaction` | Recent Interactions |
| `sn_aisearch_global` | AI Search For Next Search |
| `sn_hr_sp` | ESC Portal Search |
| `sn_km_portal` | Knowledge Portal Search |
| `sn_app_analytics_w` | AIS Platform Analytics |
| `sn_vtb` | VTB Demo DataSet |

### 5.13.10 The EVAM data resources

The official documents name four EVAM data resources. [DOC]

| Data resource | Type in the documents | Class on the test instance |
|---|---|---|
| EVAM Data Resource | Composite | `sys_ux_data_broker_composite` |
| Fetch EVAM Data | GRAPHQL | `sys_ux_data_broker_graphql` |
| Fetch EVAM Metadata | GRAPHQL | `sys_ux_data_broker_graphql` |
| Search EVAM Data Resource | Composite | `sys_ux_data_broker_composite` |

**EVAM Data Resource.** Its inputs. [PDI]

| Input `name` | `fieldType` | Mandatory | Default |
|---|---|---|---|
| `evamDefinitionId` | `reference` | yes | none |
| `pageCursor` | `string` | no | `""` |
| `pageSize` | `string` | no | `"20"` |
| `pageNumber` | `string` | no | `"0"` |
| `filterPreference` | `string` | no | `""` |

It has three drivers. [PDI]

| Driver | Inner data broker | Type | Input |
|---|---|---|---|
| `compositeQueryMeta` | Fetch EVAM Metadata (`83b97b30…`) | `GRAPHQL` | `evamDefinitionId` from the composite input |
| `compositeDataEntities` | Fetch EVAM Data (`eaafa603…`) | `GRAPHQL` | `evamMetadata` from the first driver, and the paging inputs |
| `compositeDataViews` | Bind data to component prop (`7b652701773300108d070d74c81061b8`) | `TRANSFORM` | `graphqlData` from the second driver |

Its one output is `compositeDataViews`, with the label "EVAM Data". [PDI]

Test UIBT-65 confirms the five inputs and the output. A `data[]` entry with the five inputs as literals gave six cards for `pageSize` = `"6"`. [TEST]

A page reads the cards at `compositeDataViews.items`. Each item has the properties of one card under `propValues`. [GH] That address is the form for a repeater. A Data set takes the whole output. Its `data` property binds to `compositeDataViews` with a `DATA_OUTPUT_BINDING` (test UIBT-65). [TEST]

One speaker names the parts of each item as `template`, `propValues` and a click `action`. [VID 12xlZAMrjt0 2:54]

The data resource uses only the fixed condition of each EVAM data source. [VID dNVJZlYpABY 19:29]

**Fetch EVAM Metadata** has one input: `evamDefinitionId` (`reference`, mandatory). [PDI]

**Fetch EVAM Data** has these inputs: `evamMetadata` (`object`, mandatory), `pageCursor`, `pageSize` (`Int`, default `20`), `pageNumber` (`Int`, default `0`) and `filterPreference`. [PDI]

**Search EVAM Data Resource** has 19 inputs. They include `searchEvamConfigId`, `searchContextConfigId`, `searchTerm`, `facetFilters`, `searchFilters`, `disableSpellCheck`, `paginationToken`, `locale` and `sortOptions`. [PDI]

**A chain for a filter that changes.** One video replaces the composite with four data resources in a row. [VID VoUZar4CRUk 2:27]

1. **Fetch EVAM metadata** reads the metadata of the definition.
2. A custom transform puts a new query into each data source of the metadata.
3. **Fetch EVAM data** reads the rows with that metadata.
4. **Bind data to component properties** (a transform) gives the rows the shape that the component needs.

The raw output of **Fetch EVAM data** does not fit the component. Its `template` is only a sys_id, and its properties are pairs of name and value. Step 4 changes that shape. [VID VoUZar4CRUk 16:30]

When a page property changes, the speaker refreshes steps 2, 3 and 4 in that order. [VID VoUZar4CRUk 24:35]

The help desk portal application puts the same four steps into one composite data broker. Section 5.4.5 shows its four drivers and the script of step 2. A page then needs only one data resource and no refresh order. [GH]

One speaker says that a page with EVAM must use a handled event for the navigation of a card click. [VID tEdB-0AZzyU 41:15]

The standard landing page of Service Operations Workspace uses a chain of the same kind. A change of one client state parameter runs six or seven data resources in turn. [VID NjvDtO5U8X0 38:43]

Other data brokers on the test instance that work with EVAM. [PDI]

| `api_name` | Class |
|---|---|
| `sn_sow.SOW - Announcements EVAM Transform` | transform |
| `polaris_app_shell.Data row evam broker - My Approvals` | transform |
| `polaris_app_shell.Data row evam broker - My Requests` | transform |
| `global.Fetch EVAM Configs for Search` | composite |
| `global.Resolve Genius Result EVAM Templates` | composite |
| `global.Build Search EVAM Input Data` | scriptlet, private |
| `global.Transform Search Response to EVAM Format` | scriptlet, private |

### 5.13.11 Test UIBT-65: a card list from new rows

Test UIBT-65 ran on 2026-11-28 on dev435256, with UI Builder 30.1.12. It wrote 11 rows through the Table API in Global scope. It worked at the first try. [TEST]

| Order | Table | Fields that the test set |
|---|---|---|
| 1 | `sys_ux_composite_data` | `name`, `active`, `base_filter_label` = `Default`, `sort_order` = `descend` |
| 2 | `sys_ux_composite_datasource` | `name`, `table` = `incident`, `condition`, `sort_by` = `sys_updated_on`, `active` |
| 3 | `sys_ux_composite_data_m2m_datasource` | `dataset` = row 1, `datasource` = row 2 |
| 4 | `sys_ux_composite_data_template_predicate_bundle` | `name`, `active` |
| 5 | `sys_ux_composite_data_m2m_predicate_bundle` | `dataset` = row 1, `predicate_bundle` = row 4, `order` = `100` |
| 6 | `sys_ux_composite_data_template` | `name`, `active`, `template` (JSON) |
| 7 | `sys_ux_composite_data_template_predicate` | `name`, `table` = `incident`, `field_list`, `order` = `100`, `predicate_bundle` = row 4, `ux_template` = row 6, `active`. No `condition`. |
| 8 to 11 | `sys_ux_macroponent`, `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_screen` | A page in the test workspace with a Heading and a Data set |

The page has one `data[]` entry for the stock "EVAM Data Resource". [TEST]

```json
{
  "definition": { "id": "e6af35d9dbb810106b3982c9689619e5", "type": "COMPOSITE" },
  "elementId": "evam_data_resource_1",
  "elementLabel": "EVAM Data Resource 1",
  "eventMappings": [],
  "inputValues": {
    "evamDefinitionId": { "type": "JSON_LITERAL", "value": "<sys_id of row 1>" },
    "filterPreference": { "type": "JSON_LITERAL", "value": "" },
    "pageCursor": { "type": "JSON_LITERAL", "value": "" },
    "pageNumber": { "type": "JSON_LITERAL", "value": "0" },
    "pageSize": { "type": "JSON_LITERAL", "value": "6" }
  },
  "readEvaluationMode": "EAGER"
}
```

The Data set node has the `definition.id` `dec0b89ec87f44e66126f8cc78e53891`. Its `data` property binds to the whole output. [TEST]

```json
"data": {
  "type": "DATA_OUTPUT_BINDING",
  "binding": { "address": ["evam_data_resource_1", "compositeDataViews"] }
}
```

What the test showed: [TEST]

- The page showed six cards in two rows of three. Each card had the priority label, the number, the short description, the caller name and two detail values.
- UI Builder opened the page with no repair prompt. The canvas showed the six cards. Save stayed disabled, and `sys_ux_macroponent.sys_mod_count` stayed 0.
- The instance stored all 11 rows as sent. It only added line breaks to the JSON fields.
- Filter rows, action rows and `sys_ux_query_variable` rows are optional (sections 5.13.4, 5.13.7 and 5.13.8).
- The insert of row 6 gave two warnings (section 5.13.6).

The test did not run an update set import. Only `admin` opened the page. The order of the cards was not checked. [UNSURE]

## 5.14 Multi-table data

"Multi-table data" collects rows from several tables into one array. The official documents call multi-table data configuration the alternative to EVAM inside UI Builder. [DOC] [PDI]

It is a GraphQL data broker with the type `query`. It is not a composite data broker. [PDI]

Its description is: "Collects data from multiple tables into a single array of records. You can use this with the repeater component or any other supported component to show a list of items from different tables in one view". [PDI]

| Input `name` | Label | `fieldType` | Mandatory | Default |
|---|---|---|---|---|
| `dataSources` | Data sources | `collection` | yes | `[]` |
| `sort_order` | multi_table_data_broker_sort_order | `string` | no | `"descend"` |
| `pageCursor` | Page cursor | `string` | no | `""` |
| `pageSize` | Page size | `Int` | no | `20` |
| `pageNumber` | Page number | `Int` | no | `0` |

Each item of `dataSources` has these inputs. [PDI]

| Input `name` | Label | `fieldType` | Mandatory |
|---|---|---|---|
| `table` | Table | `table_name` | yes |
| `query` | Conditions | `condition_string` | no |
| `sort_field` | Sort field | `field` | yes |
| `sys_id` | Name | `string` | yes |
| `fields` | Return fields | `field_list` | yes |

The input with the name `sys_id` has the label "Name". Its description is "Unique identifier for the data source". [PDI]

The query text. [PDI]

```graphql
query ($dataSources: [GlideMultiDatasource_Datasource],
$sort_order: String,
$pageCursor: String,
$pageSize: Int,
$pageNumber: Int
) {
        GlideMultiDatasource_Query {
        getMultiDatasourceData(
        MultiDatasourceRequest: $dataSources,
sort_order: $sort_order,
pageCursor: $pageCursor,
pageSize: $pageSize,
pageNumber: $pageNumber) {
      items {
          table
          fields {
            name
            label
            value
            displayValue
            type
          }
          sys_id
      }
      page_cursor
      page_size
      page_number
      is_last_page
    }      
  }
}
```

So each item has `table`, `sys_id` and a `fields` array. Each field has `name`, `label`, `value`, `displayValue` and `type`. [PDI]

You bind a repeater to `items`. A binding one level higher fails. [VID s9lgAOYkCvg 34:03]

One speaker dates this data resource to the first store release of Xanadu. [VID s9lgAOYkCvg 34:03]

## 5.15 How to write a transform data broker by hand

### 5.15.1 The records

A working transform data resource needs these records. [PDI] [SHARE] [GH]

| # | Table | Purpose | Needed? |
|---|---|---|---|
| 1 | `sys_ux_data_broker_transform` | The data broker. | yes |
| 2 | `sys_security_acl` | The execute ACL with the data broker sys_id as its name. | yes, in all our sources |
| 3 | `sys_security_acl_role` | One row for each role of the ACL. | when the ACL uses roles |
| 4 | `sys_ux_macroponent` | The page. One entry in `data` uses the data broker. | to use it on a page |
| 5 | `sys_ux_client_script` | A script that calls `execute()` or reads the output. | optional |

Every application in our sources ships the ACL, and videos show an error without it. [SHARE] [GH] [VID tbjxRXdhYmI 8:31] Test UIBT-27 tested a transform with no ACL. It fails for every user, also for `admin`. So row 2 is needed. [TEST]

### 5.15.2 Fields of the data broker row

| Field | Value to write | Evidence |
|---|---|---|
| `name` | The name. | [PDI] |
| `api_name` | `<scope>.<name>`. Write it yourself when business rules will not run. | [PDI] [TEST] |
| `description` | A short text for the add dialog. | [PDI] |
| `props` | A JSON array, `[]` when there are no inputs. Each `name` must be unique. | [PDI] [TEST] |
| `script` | `function transform(input) { ... }` | [PDI] |
| `mutates_server_data` | `true` for a write, `false` for a read. | [PDI] |
| `private` | `false` so that the add dialog shows it. | [PDI] |
| `output_schema` | Empty, or JSON that describes the output. It must parse as JSON. | [PDI] [SHARE] |
| `acl_failure_result` | Empty, or the JSON to return when the ACL denies. | [PDI] |
| `required_translations` | Each `label` and `description` from `props`, as `{"message","comment"}`. | [SHARE] |
| `schema_version` | `1.0.0` | [PDI] |
| `batch_exclude` | `false` | [PDI] |
| `sys_class_name` | `sys_ux_data_broker_transform` | [PDI] |
| `sys_scope`, `sys_package` | The application. For Global, both are `global`. | [SHARE] |
| `sys_update_name` | `sys_ux_data_broker_transform_<sys_id>` | [TEST] [SHARE] |

Our write test used `props` `[]`, not an empty field. One business rule parses `props` with no check for an empty value. Test UIBT-108 tested an empty field. [TEST] A form save with the Properties field left empty works, and a Table API insert with `props` = `""` works too. `props` is stored empty, and no error shows. The rule "Databroker Definition Validator" skips an empty field. [PDI]

### 5.15.3 Fields of the ACL rows

| Field | Value to write | Evidence |
|---|---|---|
| `sys_security_acl.name` | The sys_id of the data broker. | [PDI] [SHARE] [GH] |
| `sys_security_acl.type` | `6d9c40e9531210101cb3ddeeff7b12f6` (display value `ux_data_broker`) | [PDI] [SHARE] [SDK] |
| `sys_security_acl.operation` | `execute` | [PDI] [SHARE] |
| `sys_security_acl.active` | `true` | [SHARE] |
| `sys_security_acl.admin_overrides` | `true` | [SHARE] |
| `sys_security_acl.advanced` | `false`, with empty `script` and `condition` | [SHARE] |
| `sys_security_acl.decision_type` | `allow` (newer files) | [SHARE] |
| `sys_security_acl_role.sys_security_acl` | The sys_id of the ACL. | [SHARE] |
| `sys_security_acl_role.sys_user_role` | The sys_id of the role. | [SHARE] |

Roles on data broker ACLs in the ServiceNow Share files include `canvas_user` (`8536f54bc713330072b211d4d8c26080`), `itil`, `snc_internal` and `sn_customerservice_agent`. [SHARE]

### 5.15.4 The page entry

Add one object to `sys_ux_macroponent.data`. This is a real entry for a transform with no inputs. [GH]

```json
{"elementId":"get_instance_name_1","elementLabel":"Get Instance Name 1","definition":{"id":"942288404746311008d27748c26d4324","type":"TRANSFORM"},"dependencies":{},"inputValues":{},"eventMappings":[],"readEvaluationMode":"EAGER"}
```

Then bind a property to its output. For the entry above, the stored address is `["get_instance_name_1","output"]`. [GH] Test UIBT-27 proved the form. Its page read a key of the output with `["t27_a_1","output","text"]`, and the text showed at runtime. [TEST] UIBT-27

The address follows the rule in 5.9.3. A real address of the same form is `["rest_api_1","output"]`. [SHARE]

### 5.15.5 The update set XML

An update set is a file of record changes that one instance can load from another. Chapter 16 covers the format. The facts below are the parts that matter for a data broker. [SHARE]

| Part | Value for a transform data broker |
|---|---|
| `sys_update_xml.name` | `sys_ux_data_broker_transform_<sys_id>` |
| `sys_update_xml.type` | `Data Broker Server Script` |
| `sys_update_xml.target_name` | The display value of the record. |
| `sys_update_xml.action` | `INSERT_OR_UPDATE` |
| `sys_update_xml.table` | Empty for the data broker. The ACL name for the two ACL rows. |
| Payload root | `<record_update table="sys_ux_data_broker_transform">` |
| Record element | `<sys_ux_data_broker_transform action="INSERT_OR_UPDATE">` |
| After the record | `<sys_translated_text action="delete_multiple" query="documentkey=<sys_id>"/>` on all 19 transform payloads |
| `sys_domain` attribute | Not on the payload root for this table. |

All rows are [SHARE].

For a REST data broker, `sys_update_xml.type` is `REST Data Broker`. For the ACL rows it is `Access Control` and `Access Roles`. [SHARE]

Four of the 19 transform payloads carry a second child element, `<sys_es_latest_script action="INSERT_OR_UPDATE">`. [SHARE] Read-only case UIBT-130 found what decides that. [PDI]

- The child is a copy of one row of the table `sys_es_latest_script`. That table has the fields `id`, `table` and `use_es_latest`.
- The payload carries the child when such a row exists for the record.
- A form save of a script record makes the row. The row stores the ECMAScript mode switch of the script field.
- A Table API insert makes no row. So its payload has no child.

The check used 9 script records. The 3 with the child have a `sys_es_latest_script` row. The 6 without the child have none. [PDI] One of the 3 is the transform broker "UIBM T108 Form Empty Props" (`690a559683781710d6401665eeaad3a7`), the one test broker that was saved from a form. Its row was made in the same second as the save. [PDI] On dev435256, 461 `sys_es_latest_script` rows name `sys_ux_data_broker_transform`, for 1,321 transform brokers. [PDI] A sample child:

```xml
<sys_es_latest_script action="INSERT_OR_UPDATE">
  <id>811d4f48…</id>
  <table>sysevent_script_action</table>
  <use_es_latest>true</use_es_latest>
</sys_es_latest_script>
```

So a generator can leave the child out. The record then behaves like a Table API insert.

The rows of an update set file have no fixed order. In one file the role row of an ACL comes before the ACL. [SHARE]

The payload below is a pattern. We built it from the rules above and the field list. It is not a copy of a real file. Test UIBT-27 later imported three generated payloads of this shape in one update set. The preview had 0 problems, and the broker with an `execute` ACL ran on a page. [TEST] UIBT-27 The test payloads had one `props` entry and a filled `required_translations`, and no `batch_exclude` element.

```xml
<?xml version="1.0" encoding="UTF-8"?><record_update table="sys_ux_data_broker_transform"><sys_ux_data_broker_transform action="INSERT_OR_UPDATE">
<acl_failure_result/>
<api_name>SCOPE.NAME</api_name>
<batch_exclude>false</batch_exclude>
<description>DESCRIPTION</description>
<mutates_server_data>false</mutates_server_data>
<name>NAME</name>
<output_schema/>
<private>false</private>
<props>[]</props>
<required_translations/>
<schema_version>1.0.0</schema_version>
<script><![CDATA[function transform(input) {
    return gs.getProperty('instance_name');
}]]></script>
<sys_class_name>sys_ux_data_broker_transform</sys_class_name>
<sys_created_by>admin</sys_created_by>
<sys_created_on>YYYY-MM-DD HH:MM:SS</sys_created_on>
<sys_id>SYS_ID</sys_id>
<sys_mod_count>0</sys_mod_count>
<sys_name>NAME</sys_name>
<sys_package display_value="Global" source="global">global</sys_package>
<sys_policy/>
<sys_scope display_value="Global">global</sys_scope>
<sys_update_name>sys_ux_data_broker_transform_SYS_ID</sys_update_name>
<sys_updated_by>admin</sys_updated_by>
<sys_updated_on>YYYY-MM-DD HH:MM:SS</sys_updated_on>
</sys_ux_data_broker_transform><sys_translated_text action="delete_multiple" query="documentkey=SYS_ID"/></record_update>
```

The words in capital letters are places for your own values. The order of the `sys_*` elements at the end is the order that the ServiceNow Share files use. [SHARE]

A commit of an update set does not fill `api_name`. Test B1-05 committed a transform data broker with an empty `api_name`, and the field stayed empty (Chapter 18, section 18.2.1). [TEST] B1-05 Write the field yourself.

### 5.15.6 The Fluent way

Fluent has no API for data brokers. The table name `sys_ux_data_broker` occurs in the SDK only as the target of an ACL. [SDK]

The generic `Record()` API can write a data broker row. Our write test did this in two applications. [TEST]

```ts
export const uibmBroker = Record({
    $id: Now.ID['uibm_broker_transform'],
    table: 'sys_ux_data_broker_transform',
    data: {
        name: 'UIBM Probe Transform',
        description: 'Scope write test transform data broker',
        schema_version: '1.0.0',
        private: false,
        batch_exclude: false,
        mutates_server_data: false,
        props: '[]',
        script: `function transform(input) {
    return 'uibm probe: ' + gs.getCurrentScopeName();
}`,
    },
})
```

What the test proved. [TEST]

| Result | Detail |
|---|---|
| The install made the row. | One `sys_ux_data_broker_transform` row in each application. The script was stored as written. |
| It works in an `x_` scope. | Application A has the scope `x_906694_uibm_a`. Row sys_id `9fc875fe80884858b065e0748c768912`. |
| It works in a named application in global scope. | Application B has the scope string `global`. Row sys_id `391f1a6648f94c25851c9ab904704cff`. |
| `api_name` stayed empty. | The business rule "Calculate Data Broker API Name" did not run on install. |
| No ACL was made. | We wrote none, and `Workspace()` makes none. |

So a Fluent author should set `api_name` in `data`. An empty `api_name` does not stop a broker that a page binds by sys_id (test UIBT-108). [TEST] A call by API name from a script is not tested. [UNSURE]

The test did not put the data broker on a page and did not run it. [TEST]

The SDK names `sys_ux_data_broker_transform` and `sys_ux_data_broker_scriptlet` in a table set of its generic record plugin. [SDK] The set has no effect on the script text (test UIBT-133). [TEST] It only keeps `sys_name` in the row data, for the test tool NowUnit. A script from an inline template string and a script from `Now.include` both arrive on the instance with no change. Both run on a page. The instance filled only `batch_exclude` = false and `sys_name`. `api_name`, `props` and `required_translations` stay as written. [TEST] Chapter 13, section 13.10.3, has the detail.

**The ACL in Fluent.** The `Acl()` API accepts the type `ux_data_broker`. The SDK document calls it "UX data broker scripts". [SDK]

The build writes `6d9c40e9531210101cb3ddeeff7b12f6` to `sys_security_acl.type` for that type. [SDK]

An ACL of this type must have a `dataBroker` property, or `table` and `field`. It cannot have both. [SDK]

`dataBroker` is a sys_id or a `Record<'sys_ux_data_broker'>`. The build uses it as `sys_security_acl.name`. [SDK]

The SDK error texts are these. [SDK]

```
ACL of type 'ux_data_broker' must have either a 'dataBroker' property or 'table' and 'field' properties defined
'dataBroker' must be a valid GUID or a Record<'sys_ux_data_broker'>
```

Other defaults: `adminOverrides` is `true` and `decisionType` is `'allow'`. Roles go to `sys_security_acl_role`. [SDK]

Test UIBT-81 wrote a data broker ACL with Fluent. `dataBroker` does not accept a `Record()` of the child table `sys_ux_data_broker_transform`: the build fails with a type error. The sys_id string of the data broker works. [TEST] UIBT-81

### 5.15.7 Other kinds by hand

| Kind | Extra records | Evidence |
|---|---|---|
| GraphQL on your own API | `sys_graphql_schema`, `sys_graphql_resolver`, `sys_graphql_resolver_mapping` | [GH] |
| REST on your own API | A scripted REST API, or use a platform endpoint such as `/api/now/table/...` | [GH] |
| Transform that calls outside | `sys_rest_message`, `sys_rest_message_fn`, `sys_rest_message_fn_headers` | [SHARE] |
| Composite | The inner data brokers, often private | [PDI] [GH] |

One ServiceNow Share file ships the three REST message tables next to its transform data broker. [SHARE]

## 5.16 Starting points for test cases

Each row is one thing that a transpiler test can write and check. The "Check" column names the stored value.

| # | Feature | Check in the records | Evidence |
|---|---|---|---|
| 1 | Add "Look up multiple records" with table, conditions, return fields, order and limit. | `data[]` entry with `definition.id` `b997a840…`, type `COMPOSITE`, nine `inputValues` keys, `EAGER`. | [SHARE] |
| 2 | Add "Look up a single record" with the record bound to a page property. | `recordId` is a `CONTEXT_BINDING` with category `props`, as for the transform input in 5.7.2. | [SHARE] [PDI] |
| 3 | Add "Create Record" and call it from a button. | `data[]` entry with `EXPLICIT` and the three `inputValues` keys of 5.6.4; a `DATABROKER_OP` target with `EXECUTE` and a `MAP_CONTAINER` payload. Passed as test UIBT-26. | [GH] [TEST] |
| 4 | Add "Update Record" and call it from a script. | `data[]` entry as in 5.6.5; the script calls `api.data.<id>.execute({table, recordId, templateFields})`. | [GH] [PDI] |
| 5 | Add "Delete Record" on a repeater item. | The payload has `recordId` as a `REPEATER_ITEM_BINDING`. | [GH] |
| 6 | Refresh a look-up after a write. | An event mapping on `sn_uxf.DATA_OP_SUCCEEDED` with a `DATABROKER_OP` target and `REFRESH`. We read both parts, but not this exact pair in one mapping. | [VID RcQJLoa5jLA 35:25] [GH] |
| 7 | Run a client script when a fetch succeeds. | An event mapping on `sn_uxf.DATA_FETCH_SUCCEEDED` with a `CLIENT_SCRIPT` target. Passed as test UIBT-28. | [PDI] [TEST] |
| 8 | Set the mode to "Only when invoked". | `readEvaluationMode` `EXPLICIT`. | [PDI] |
| 9 | Make a transform data broker with one input and an ACL. | The rows in 5.15.1. | [SHARE] |
| 10 | Make a transform that writes. | `mutates_server_data` `true`; the page entry is `EXPLICIT`. | [SHARE] |
| 11 | Make a REST data broker with a `{{input}}` in the path. | `api_url`, `parameters`, `props`. | [GH] |
| 12 | Make a GraphQL data broker with variables. | `query` with `$name` variables; `props` with the same names. | [GH] [PDI] |
| 13 | Make a composite of a GraphQL and a scriptlet. | `data_drivers` with both internal binding types; `output_properties`. | [GH] [PDI] |
| 14 | Bind a property to each root. | One stored type for each row of 5.9.3. | [GH] [SHARE] |
| 15 | Bind with `CONCAT`, `IF`, `LEN` and `EMPTY`. | `CLIENT_TRANSFORM` with that `operator`. Test UIBT-29 passed for `CONCAT`, `IF` and `LEN` of an array. `EMPTY` was not in the test. | [GH] [SHARE] [TEST] |
| 16 | Bind with a comparison and with `NOT`. | `BINARY` and `UNARY`. Test UIBT-29 passed for `BINARY` `EQUAL` and `UNARY` `NOT`. | [GH] [TEST] |
| 17 | Bind with an inline script. | `CLIENT_TRANSFORM_SCRIPT` with `inlineScript`. | [GH] |
| 18 | Bind with a script by reference. | `CLIENT_TRANSFORM_SCRIPT` with `scriptSysId`; a `sys_ux_client_script` row of type `transform`. Passed as test UIBT-30. | [SHARE] [TEST] |
| 19 | Add a Record Watcher with a table and a condition. | `data[]` entry with type `CLIENT_STATE` and the inputs `table`, `filterConditions`, `subscribe`. | [SHARE] |
| 20 | Add an EVAM Data Resource. | `data[]` entry with `definition.id` `e6af35d9…` and the input `evamDefinitionId`. Passed as test UIBT-65 (section 5.13.11). | [SHARE] [TEST] |
| 21 | Make an EVAM definition with one data source, one bundle, one view config and one template. | The rows in 5.13. Passed as test UIBT-65 with seven rows. | [GH] [PDI] [TEST] |
| 22 | Add "Multi-table data" with two sources. | `dataSources` with two items. | [PDI] |
| 23 | Set a cache policy on a data resource. | `cachePolicy` on the `data[]` entry: `{"active":true,"policy":"CACHE_ONLY","ttl":<number typed>}` (test UIBS-19). `ttl` is in milliseconds (test UIBT-208). Network writes `{"active":true,"delay":<number>,"policy":"NETWORK_ONLY"}` (test UIBS-41). The dialog writes `headers` `{}` even with no header. | [PDI] [TEST] |
| 24 | Add an Aggregation Query for a count. | `data[]` entry with `definition.id` `546cccd2…`, type `GRAPHQL`. | [SHARE] |
| 25 | Call an operation of "Glide Form" from a handler, for example `SAVE`. | A `DATABROKER_OP` target with `operationName` `SAVE` and `dataBrokerId` `dc6e87a5…`. | [GH] [PDI] |
| 26 | Bind a condition value to `@context.session.user.sys_id`. | A `CONTEXT_BINDING` with category `session` inside the `encodedQuery` input. A hand-written form works: a `CLIENT_TRANSFORM` `CONCAT` of the literal `sys_id=` and a `CONTEXT_BINDING` with the address `user.sys_id` (test UIBT-129). What the condition builder itself stores was not read. | [VID cdXXnohwDyY 19:44] [TEST] [UNSURE] |
| 27 | Rename the ID of a data resource that has bindings. | The `elementId` changes. The first address element of the old bindings does not. | [VID cdXXnohwDyY 23:04] |
| 28 | Page through a look-up with client state. | `limit` and `offset` are `STATE_BINDING` values. | [VID FSf0qUo4qPQ 43:36] |
| 29 | Make a GraphQL data broker on your own scripted GraphQL API and bind a text to one field. | The `data[]` entry in 5.4.2; a `DATA_OUTPUT_BINDING` with the address `[<id>,"output","data",<application namespace>,<schema namespace>,<field>,...]`. | [GH] |
| 30 | Make a composite with a transform as a middle driver. | Four keys in `data_drivers`; the middle driver takes `["<first driver>","output"]` as a `BROKER_INTERNAL_STATE_BINDING` (see 5.4.5). | [GH] |
| 31 | Bind a list to the proxy data broker "List Navigation Information". | `DATA_OUTPUT_BINDING` addresses that start with `["list_navigation_information","listMenuData", ...]`, with no `output` element. | [GH] |
| 32 | Bind a property to `@context.app.listConfigId`. | `CONTEXT_BINDING` with the address `["listConfigId"]` and the category `app`; a `sys_ux_page_property` row with that name. | [VID pZD_ClasOGc 3:49] [GH] |
| 33 | Give a property one value for each breakpoint. | `CLIENT_RESPONSIVE_QUERY` with `default` and `queries[]`; each `queryId` is a key of `sys_ux_macroponent.form_factors`. Both keys stand inside `value`. A value without the key `value` makes the page white (chapter 4, section 4.3.5). | [GH] [TEST] |
| 34 | Script a property on a page that has breakpoints. | A `sys_ux_client_script` row with the name `<elementId>/<queryId>/<property>` and the type `transform`. | [GH] |
| 35 | Create a page from the List template with "Copy contents of the page". | The five `data[]` entries in 5.7.2, with the same `definition.id` values and new client script sys_ids. | [GH] |
| 36 | Bind a data resource input to a key inside a client state object. | `STATE_BINDING` with an address of more than one element. | [GH] |

## 5.17 Points that are still open

| # | Open point |
|---|---|
| 1 | Where a scriptlet data broker runs: in the browser or on the server. |
| 2 | ANSWERED [TEST] (test UIBT-27, section 5.5.4): a transform data broker with no ACL row fails for every user, also for `admin`. |
| 3 | Which check protects a GraphQL or composite data broker that has no ACL row. |
| 4 | How the builder uses `sys_ux_data_broker_rest_external`. |
| 5 | What `batch_exclude` and "early evaluation" do. |
| 6 | ANSWERED [TEST] (test UIBT-108): an empty `api_name` does not break a data broker that a page binds by sys_id. A call by API name from a script is not tested. |
| 7 | The exact cases in which an eager data resource runs again by itself. PARTLY ANSWERED [TEST]: tests UIBT-111 and PV110-T13 (5.8.7). |
| 8 | The stored names of `PICK`, `RANGE`, `SUM`, `TRANSLATE` and the array operators. |
| 9 | What the `data[]` keys `requireExplicitEventMapping` and `deferred` do. PARTLY ANSWERED [TEST]: **Manage performance settings** > **Cache and headers** writes `headers` (tests UIBS-19 and UIBS-41). |
| 10 | The full output shape of Create Record, Update Record, Delete Record and Aggregation Query. PARTLY ANSWERED [TEST] for Create Record (test UIBT-208): `data.output.data.GlideRecord_Mutation.insert_<table>.<field>` = `{value, displayValue}`. |
| 11 | ANSWERED [TEST] (test UIBT-27): a generated update set with three transform data brokers, two ACLs and their role rows loaded and committed with 0 problems. |
| 12 | Where the builder reads the inputs of a proxy data broker that has an empty `props` field. |
| 13 | Why three proxy data brokers point at a macroponent with the category `component`. |
| 14 | The exact names and inputs of the data resources for data visualizations. PARTLY ANSWERED: the four names are read (5.6.13). [PDI] The table kind is `REST` with 17 inputs (test UIBS-07). [TEST] |
| 15 | Whether `sys_security_acl.security_attribute` alone, with no role, lets a user run a data broker. |
| 16 | What adds `_2` to `_5` to `sys_ux_data_broker.api_name` when rows in one scope share a name (see 5.3.3). Still open. Test UIBT-108 ruled out the business rule, the Table API, the form and a commit. The field has a unique index. |
| 17 | ANSWERED [TEST] (test UIBT-118): a typed value inside `CLIENT_RESPONSIVE_QUERY` can be a formula with a binding. |
| 18 | Which release changed the script row name from `<elementId>/<property>` to `<elementId>/<queryId>/<property>`. |
| 19 | Whether `eventMappingId` and `targetId` must be unique on the page only, or in a wider range. |
| 20 | ANSWERED [TEST] (test UIBT-111): the "Refresh" button of the UIBT-27 page DOES send a request, `POST /api/now/v1/batch`. The older observation was wrong. The output of the broker is constant, so the page did not change. |

Three planned tests on the test instance cover some of these points. The numbers are those of the test list in `notes/critic-round1.md`, section 5.

| Planned test | Open points that it covers |
|---|---|
| Test 5: commit an update set with a transform data broker that has no `api_name`. | 6 and 11, and the note at the end of 5.15.5 |
| Test 11: set a property for one breakpoint on a test page. | 17 and 18 |
| Test 13: add a scripted property and a formula, then delete the component. | 18, and when the builder writes `inlineScript` or `scriptSysId` (see 5.11.3) |

The import tests did not run yet. The browser session on the test instance was signed out.

Later write tests on dev435256 covered part of this list (2026-11-27, UI Builder 30.1.12, rows from the Table API). [TEST] They are UIBT-22 (state binding), UIBT-24 (set client state), UIBT-25 (Look Up Records and output binding), UIBT-26 (Create Record with `EXECUTE` and `REFRESH`), UIBT-28 (fetch event), UIBT-29 (formulas), UIBT-30 (script by reference), UIBT-31 (context bindings), UIBT-33 (repeater) and UIBT-44 (controller in `data`). All passed. The sections above name each result. No test ran an update set import of these pages. Test UIBT-65 (EVAM card list) passed on 2026-11-28 in the same way (section 5.13.11). [TEST]

The late notes on the component command line tools (`snc ui-component` and `now-cli`) hold no fact about data brokers. Chapter 12 covers those tools.
