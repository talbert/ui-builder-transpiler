# Appendix D. Source register

This appendix lists every outside source that the research found, apart from the videos.
It covers GitHub, GitLab, ServiceNow Share, other code hosts, the official documentation, community pages, npm packages and the Fluent SDK.
It also says where each local copy is and how the chapters used each source.
We made this register on 2026-11-28 from the project files. The script that makes it opens no link. Two web searches of 2026-11-28 added the pages of the last part of section D.6. One of them was checked again in a browser tab on the same day.
All downloaded sources are untrusted data. We read them as text. We ran none of them and imported none of them.

## How to read the columns

| Column or word | What it means |
|---|---|
| Found | The search showed the source as a candidate. |
| Held | A local copy is in the project folder `sources/`. |
| Named in chapters | A chapter names the source in its text. The number in brackets counts the mentions. |
| Read; in the notes | A research note covers the source, but no chapter names it. Its facts may still be in a chapter behind a tag with no name. |
| Dismissed | The notes say that the source has no useful content. The reason follows. |
| Last commit | The date of the newest commit in our local copy. The copies are from 2026-11-26 and 2026-11-27. |

Most evidence tags in the chapters carry no source name. For example, a sentence ends with [GH] and does not say which repository. So "Named in chapters" is a lower limit. The tag counts in the summary table are exact counts of tags.

## Summary

| Source group | Found | Held or read | Named in a chapter | Tags in the chapters | Local copy and notes |
|---|---|---|---|---|---|
| GitHub, repositories of ServiceNow and ServiceNowDevProgram | 12 chosen from the two organisations (381 repositories listed) | 12 cloned | 9 of 12 | [GH]: 2592 for GitHub and GitLab together | `sources/github/`; `notes/github/uib-app-anatomy.md`, `notes/github/custom-components-and-theming.md`, `notes/sdk/` |
| GitHub, community repositories | 109 candidates scanned | 26 cloned | 16 of 26 | Counted in the row above | `sources/github/community/`; `notes/github/community-repos.md`, `notes/github/cafeteria-app.md` |
| GitLab | 385 projects that look like ServiceNow work; 11 candidates | 7 cloned | 4 of 7 | Counted in the row above | `sources/github/community/gitlab__*`; `notes/github/community-repos-other-hosts.md` |
| ServiceNow Share | 126 projects seen in the search | 27 update sets downloaded | 18 of 27 | [SHARE]: 1881 | `sources/share/files/`, `sources/share/INVENTORY.md`; `notes/share/` |
| Official documentation | 3 documentation areas with 356 files, pages of a fourth area, and single pages | 61 pages have a URL in the notes | Not counted by page | [DOC]: 1262 | No local copy; `notes/web/official-docs-uib.md`, `notes/web/naming-and-history.md` |
| ServiceNow Community and developer blog, first research | 19 pages read | 19 pages have a URL in the notes | Not counted by page | Cited with [DOC], [COMM] or by name | No local copy; `notes/web/` |
| Web searches of 2026-11-28: Horizon, Store, developer site, documentation, Community, Stack Overflow, blogs, gists | 102 pages with a URL in the notes or in a chapter | 102 listed in D.6; 47 read again in a browser before the fold | 72 of 102 have their link in a chapter | [COMM]: 196 in 13 chapter files. The Horizon, Store and documentation pages carry [DOC]. | No local copy; `notes/web/unsearched-community-2026-11-28.md`, `notes/web/unsearched-official-2026-11-28.md`, `notes/web/recheck-official-2026-11-28.md`, `notes/web/README-new-sources.md` |
| npm packages | 15 packages of `@servicenow` read | 1 unpacked copy kept (`@servicenow/sdk`) | 18 chapter files; most tags are in chapter 12 | [NPM]: 532 | `sources/sdk/npm/`; `notes/web/snc-vs-now-cli.md`, `notes/web/cli-package-facts.md` |
| Fluent SDK | 1 package, version 4.14.3 | 1 unpacked copy | 15 chapter files; most tags are in chapter 13 | [SDK]: 751 | `sources/sdk/npm/package/`; `notes/sdk/` |
| Videos | 562 | 544 transcripts | 442 of 562 | See Appendix B | `sources/youtube/`; `notes/transcripts/` |

The tags for our own work are not sources, but they show the weight of each kind of evidence: [TEST] 5289, [PDI] 6171, [UNSURE] 1218. The tag [COMM] marks a post in the ServiceNow Community, a forum or a blog: a report, not our test. Chapter 0 defines all tags.

The front chapter counts 12 and 33 repositories. The 33 are the 26 community clones from GitHub and the 7 clones from GitLab.

## D.1 GitHub: repositories of ServiceNow and ServiceNowDevProgram

The research listed the repositories of two GitHub organisations: ServiceNowDevProgram (89 repositories) and ServiceNow (292 repositories). It cloned these 12. Each clone is a shallow copy in `sources/github/<owner>__<repository>`.

| Repository | Owner | What it holds | Last commit | How the monograph used it | Notes file |
|---|---|---|---|---|---|
| [UI-Builder-Conference-Notes-App](https://github.com/ServiceNowDevProgram/UI-Builder-Conference-Notes-App) | ServiceNowDevProgram | Exported scoped app. One configurable workspace, 15 routes, 14 pages. | 2024-11-01 | Named in chapters 2, 3, 4, 9, 14, 15, 16, 17a, 17b, 18 (30 mentions) | `notes/github/uib-app-anatomy.md` |
| [911-Dispatcher-Workspace](https://github.com/ServiceNowDevProgram/911-Dispatcher-Workspace) | ServiceNowDevProgram | Exported scoped app. Two workspaces, 15 pages, mobile and playbook records. | 2023-10-31 | Named in chapters 4, 16, 17b (5 mentions) | `notes/github/uib-app-anatomy.md` |
| [Menu-Generating-Operations-Program-Widget-Experience-Page](https://github.com/ServiceNowDevProgram/Menu-Generating-Operations-Program-Widget-Experience-Page) | ServiceNowDevProgram | Exported scoped app. One portal experience, 28 pages, GraphQL data brokers, a theme. | 2023-10-20 | Named in chapter 18 (1 mention) | `notes/github/uib-app-anatomy.md` |
| [Menu-Generating-Operations-Program-Widget-Custom-Component](https://github.com/ServiceNowDevProgram/Menu-Generating-Operations-Program-Widget-Custom-Component) | ServiceNowDevProgram | Source of one custom component, "Menu Builder". The README shows a deploy with `snc ui-component`. | 2023-10-31 | Named in chapter 12 (2 mentions) | `notes/github/custom-components-and-theming.md` |
| [now-experience-component-examples](https://github.com/ServiceNowDevProgram/now-experience-component-examples) | ServiceNowDevProgram | Six sample custom components from 2020. | 2020-07-13 | Named in chapters 1, 12 (3 mentions) | `notes/github/custom-components-and-theming.md` |
| [uib-component-events-blog](https://github.com/ServiceNowDevProgram/uib-component-events-blog) | ServiceNowDevProgram | One small component that sends one event to UI Builder. | 2021-03-24 | Named in chapter 12 (2 mentions) | `notes/github/custom-components-and-theming.md` |
| [theme-tools](https://github.com/ServiceNowDevProgram/theme-tools) | ServiceNowDevProgram | A web site with the theme hook catalogue, release differences and a theme JSON validator. | 2023-02-17 | Named in chapter 11 (8 mentions) | `notes/github/custom-components-and-theming.md` |
| [sdk](https://github.com/ServiceNow/sdk) | ServiceNow | The public home of the Fluent SDK: a README and an agent skill. It holds no SDK source code. | 2026-11-25 | Named in chapter 13 (2 mentions) | `notes/sdk/uipage-and-examples.md` |
| [sdk-examples](https://github.com/ServiceNow/sdk-examples) | ServiceNow | Example Fluent applications. They are pinned to SDK 4.12.0. | 2026-09-14 | Named in chapter 13 (4 mentions) | `notes/sdk/uipage-and-examples.md` |
| [ServiceNow-SDK-CC-Starter](https://github.com/ServiceNowDevProgram/ServiceNow-SDK-CC-Starter) | ServiceNowDevProgram | A template of Claude Code skills for SDK work. It holds no application code. | 2026-05-29 | Read; in the notes. No chapter names it. | `notes/sdk/uipage-and-examples.md` |
| [ExperienceHub](https://github.com/ServiceNow/ExperienceHub) | ServiceNow | A web site of design guides. It holds no ServiceNow records. Two guides are relevant: canvas choice and theming. | 2023-03-28 | Read; in the notes. No chapter names it. | `notes/github/uib-app-anatomy.md` |
| [a-day-in-the-life-of-a-ux-engineer](https://github.com/ServiceNow/a-day-in-the-life-of-a-ux-engineer) | ServiceNow | A React sample application for job candidates. It holds no ServiceNow records. | 2018-12-03 | Dismissed: the notes found no UX content in it. | `notes/github/uib-app-anatomy.md` |

Two more repositories of ServiceNow were read on GitHub and not cloned.

| Repository | What it holds | How the monograph used it |
|---|---|---|
| [ServiceNowDocs](https://github.com/ServiceNow/ServiceNowDocs) | The official documentation as Markdown files, one branch for each release. | It is the main source of the [DOC] facts. See section D.6. |
| [servicenow-cli](https://github.com/ServiceNow/servicenow-cli) | The README and the releases 1.1.0, 1.1.2 and 1.1.3 of the `snc` tool. | Chapter 12, through `notes/web/snc-vs-now-cli.md`. |

## D.2 GitHub: community repositories that we cloned

The search ran on 2026-11-26. It used the repository links in the video descriptions, the GitHub repository search, the GitHub code search (15 queries) and the repository lists of 13 authors. It scanned 109 candidates and cloned 25 of them. The cap was 25 clones. One more repository came later: the Cafeteria repository looked empty at first, because its files are on a branch. So 26 clones are in `sources/github/community/`. The notes are in `notes/github/community-repos.md`.

| Repository | Owner | What it holds | Last commit | How the monograph used it |
|---|---|---|---|---|
| [UIB-Examples](https://github.com/MarcMouries/UIB-Examples) | MarcMouries | One experience with dozens of small example pages. The best source of worked page JSON. | 2025-01-17 | Named in chapters 4, 16, 17b (3 mentions) |
| [declarative-actions-demo](https://github.com/dylanlindgren/declarative-actions-demo) | dylanlindgren | One declarative action for each surface: form, field, list, related list, card and more. | 2024-01-04 | Named in chapters 10, 16 (3 mentions) |
| [nextform](https://github.com/dylanlindgren/nextform) | dylanlindgren | "NextForm": wizard forms that a custom controller drives. The only controller and preset that an author built. | 2026-04-01 | Named in chapters 4, 5, 6, 8, 16 (27 mentions) |
| [QuizNow-Component](https://github.com/ServiceNowNextExperience/QuizNow-Component) | ServiceNowNextExperience | A quiz custom component, with its source and its deployed records in one place. | 2024-02-23 | Named in chapter 12 (3 mentions) |
| [QuizNow-Application](https://github.com/ServiceNowNextExperience/QuizNow-Application) | ServiceNowNextExperience | The application around the quiz: a workspace, a player experience and GraphQL data brokers. | 2024-02-23 | Named in chapter 12 (19 mentions) |
| [flt-mgmt](https://github.com/ServiceNowNextExperience/flt-mgmt) | ServiceNowNextExperience | A fleet management workspace from the Next Experience team. | 2022-08-31 | Named in chapter 18 (1 mention) |
| [hacktoberfest22-recipes](https://github.com/ServiceNowNextExperience/hacktoberfest22-recipes) | ServiceNowNextExperience | A recipe portal on the Portal App Shell, built by many people. | 2022-10-31 | Named in chapter 4 (6 mentions) |
| [freelance-platform](https://github.com/JoaPul/freelance-platform) | JoaPul | A marketplace with a portal, a workspace and four themes. It has the most data brokers. | 2023-01-09 | Named in chapters 4, 16, 18 (11 mentions) |
| [Grant-Award-Program-Management](https://github.com/ServiceNow/Grant-Award-Program-Management) | ServiceNow | A public sector application from ServiceNow: a workspace and a portal. | 2024-11-22 | Read; in the notes. No chapter names it. |
| [CDIO_Dashboard](https://github.com/UKHomeOffice/CDIO_Dashboard) | UKHomeOffice | Dashboard pages for managers, fed by REST data brokers. | 2025-03-04 | Named in chapters 16, 18 (3 mentions) |
| [next-cool-themes](https://github.com/dalestubblefield/next-cool-themes) | dalestubblefield | A Next Experience theme with more than ten colour variants. | 2024-02-19 | Named in chapters 11, 17b (2 mentions) |
| [loop91-ui-components](https://github.com/kunalkhatri/loop91-ui-components) | kunalkhatri | Six custom components in the newer deploy format. | 2026-01-09 | Named in chapters 12, 16 (5 mentions) |
| [photobooth](https://github.com/ServiceNowNextExperience/photobooth) | ServiceNowNextExperience | A kiosk application built in UI Builder, with many pages. | 2024-08-14 | Named in chapters 4, 12, 17b (8 mentions) |
| [photobooth-core](https://github.com/ServiceNowNextExperience/photobooth-core) | ServiceNowNextExperience | The tables, flows and admin workspace for photobooth. | 2024-08-14 | Read; in the notes. No chapter names it. |
| [photobooth-uic-camera](https://github.com/ServiceNowNextExperience/photobooth-uic-camera) | ServiceNowNextExperience | A camera custom component, with source and records. | 2024-08-14 | Named in chapters 12, 16 (2 mentions) |
| [servicenow-helper](https://github.com/DanielMadsenDK/servicenow-helper) | DanielMadsenDK | A helper application with a small workspace, exported in 2025. | 2026-02-13 | Read; in the notes. No chapter names it. |
| [syncrona](https://github.com/IvanBBaev/syncrona) | IvanBBaev | A sync tool. Its test files pair Fluent source with built XML. | 2026-10-22 | Read; in the notes. No chapter names it. |
| [workspace-test](https://github.com/bdamage/workspace-test) | bdamage | A very small Fluent workspace of five source files. | 2026-05-19 | Read; in the notes. No chapter names it. |
| [SN_UIB_Helper](https://github.com/sacha4hcas/SN_UIB_Helper) | sacha4hcas | UI Builder components written as Fluent `Record()` calls. | 2026-05-31 | Read; in the notes. No chapter names it. |
| [sn-hr-erp](https://github.com/Pedr0Leite/sn-hr-erp) | Pedr0Leite | A Fluent application with a UI page. It has no workspace and no UI Builder record. | 2026-08-25 | Read; low value. No chapter names it. |
| [ui-framework-react-wrapper](https://github.com/janmoser87/ui-framework-react-wrapper) | janmoser87 | A template for React inside a custom component. | 2025-12-01 | Named in chapters 12, 13 (12 mentions) |
| [next-ui-mcp](https://github.com/dylanlindgren/next-ui-mcp) | dylanlindgren | A tool server with written guidance on the UI Framework. | 2026-11-09 | Read; in the notes. No chapter names it. |
| [record-watcher-demo](https://github.com/ServiceNowNextExperience/record-watcher-demo) | ServiceNowNextExperience | One page that reacts when a record changes. | 2024-01-16 | Named in chapter 7 (1 mention) |
| [uic-event-fixer](https://github.com/ServiceNowNextExperience/uic-event-fixer) | ServiceNowNextExperience | A README only. It records an old bug of `now-cli` that removed event mappings on a new deploy. | 2024-05-29 | Read; in the notes. No chapter names it. |
| [simple-todo](https://github.com/bradtiltonnow/simple-todo) | bradtiltonnow | A legacy Agent Workspace application from 2020, for contrast. | 2020-10-06 | Read; in the notes. No chapter names it. |
| [Cafeteria-Management-Servicenow](https://github.com/ServiceNowTechnologyNikhil/Cafeteria-Management-Servicenow) | ServiceNowTechnologyNikhil | A small workspace application. Videos show almost every step that made its records. Notes: `notes/github/cafeteria-app.md`. | 2024-10-29 | Named in chapters 2, 3, 4, 5, 8, 9, 10, 14, 16, 17a, 17b, 18 (100 mentions) |

## D.3 GitHub: candidates that we scanned and did not clone

These 83 repositories were in the scan of 109. The research listed their file names and cloned none of them. The reason comes from the notes. Where the notes give no reason, the general reasons apply: the cap of 25 clones, a duplicate, the size, or no UI Builder record content.
By kind: 25 custom component source, 23 tool or other, 22 exported application XML, 13 fluent SDK application.

| Repository | Kind, from the file names | Last push | Reason in the notes |
|---|---|---|---|
| [adel-3/HMS-ServicNow-Project](https://github.com/adel-3/HMS-ServicNow-Project) | Exported application XML | 2026-01-13 | A student project with template workspaces. The cap of 25 clones. |
| [arnoudkooi/sn-expense](https://github.com/arnoudkooi/sn-expense) | Exported application XML | 2019-12-17 | No reason in the notes |
| [bajkacper/Service-Request-Management-Application](https://github.com/bajkacper/Service-Request-Management-Application) | Exported application XML | 2024-07-29 | Template output of App Engine Studio (5 portal templates). The cap of 25 clones. |
| [csharpie/sn-apartment-work-orders](https://github.com/csharpie/sn-apartment-work-orders) | Exported application XML | 2025-09-23 | No reason in the notes |
| [Danmax/Hot-Tracks](https://github.com/Danmax/Hot-Tracks) | Exported application XML | 2025-06-27 | No reason in the notes |
| [dylanlindgren/nextform-demo](https://github.com/dylanlindgren/nextform-demo) | Exported application XML | 2026-04-01 | A small demo of `nextform`, which we cloned. |
| [EdQuinJr/Safety](https://github.com/EdQuinJr/Safety) | Exported application XML | 2025-10-28 | No reason in the notes |
| [iamkalai/SNPersonalExpenseManager](https://github.com/iamkalai/SNPersonalExpenseManager) | Exported application XML | 2026-07-17 | No reason in the notes |
| [JStuempert/TrainingView](https://github.com/JStuempert/TrainingView) | Exported application XML | 2024-01-05 | Template output of App Engine Studio. The cap of 25 clones. |
| [Koredotcom/koreai-Servicenow](https://github.com/Koredotcom/koreai-Servicenow) | Exported application XML | 2024-09-17 | No reason in the notes |
| [MarcMouries/covid19_api_app](https://github.com/MarcMouries/covid19_api_app) | Exported application XML | 2024-06-14 | Mostly template pages of a workspace and a portal. The cap of 25 clones. |
| [MarcMouries/NIEM-Justice](https://github.com/MarcMouries/NIEM-Justice) | Exported application XML | 2022-10-20 | No reason in the notes |
| [ServiceNow/Creator-Innovation-Gallery](https://github.com/ServiceNow/Creator-Innovation-Gallery) | Exported application XML | 2024-07-01 | An older, nearly equal copy of `MarcMouries/UIB-Examples`, which we cloned. |
| [ServiceNowDevProgram/departmental-request-app](https://github.com/ServiceNowDevProgram/departmental-request-app) | Exported application XML | 2021-10-07 | No reason in the notes |
| [ServiceNowDevProgram/Plants](https://github.com/ServiceNowDevProgram/Plants) | Exported application XML | 2024-11-03 | Too large (138 MB) for only 3 UI Builder pages. |
| [ServiceNowNextExperience/graphql-tutorial](https://github.com/ServiceNowNextExperience/graphql-tutorial) | Exported application XML | 2025-11-24 | No reason in the notes |
| [ServiceNowNextExperience/hacktober22-swag-portal](https://github.com/ServiceNowNextExperience/hacktober22-swag-portal) | Exported application XML | 2022-09-27 | A portal application with the same author and pattern as `hacktoberfest22-recipes`. The cap of 25 clones. |
| [ServiceNowNextExperience/hacktoberfest22-flt-mgmt](https://github.com/ServiceNowNextExperience/hacktoberfest22-flt-mgmt) | Exported application XML | 2022-11-18 | An older fork of `flt-mgmt`, which we cloned. |
| [ServiceNowNextExperience/Killer-notes](https://github.com/ServiceNowNextExperience/Killer-notes) | Exported application XML | 2024-04-02 | No reason in the notes |
| [ServiceNowNextExperience/uib-xor-lists](https://github.com/ServiceNowNextExperience/uib-xor-lists) | Exported application XML | 2022-11-21 | No reason in the notes |
| [TechnologistTim/Creative-Dreams](https://github.com/TechnologistTim/Creative-Dreams) | Exported application XML | 2024-11-01 | No reason in the notes |
| [Yeasmin1/coursehub](https://github.com/Yeasmin1/coursehub) | Exported application XML | 2024-10-30 | No reason in the notes |
| [ayleeandersen/uib-custom-components](https://github.com/ayleeandersen/uib-custom-components) | Custom component source | 2023-12-11 | No reason in the notes |
| [benglo/dynamic-labels](https://github.com/benglo/dynamic-labels) | Custom component source | 2024-01-02 | No reason in the notes |
| [benglo/uib-sidepanel](https://github.com/benglo/uib-sidepanel) | Custom component source | 2026-07-23 | No reason in the notes |
| [brentmiller1973/atop-workspace-servicenow](https://github.com/brentmiller1973/atop-workspace-servicenow) | Custom component source | 2025-06-24 | No reason in the notes |
| [dylanlindgren/next-ui-storybook](https://github.com/dylanlindgren/next-ui-storybook) | Custom component source | 2026-10-14 | No reason in the notes |
| [dylanlindgren/sn-component-runtime-dependency-example](https://github.com/dylanlindgren/sn-component-runtime-dependency-example) | Custom component source | 2024-08-16 | No reason in the notes |
| [ean-grieve/sn-google-map-component](https://github.com/ean-grieve/sn-google-map-component) | Custom component source | 2024-06-20 | No reason in the notes |
| [esolutionsone/component-template](https://github.com/esolutionsone/component-template) | Custom component source | 2023-07-19 | No reason in the notes |
| [esolutionsone/customCardComponent](https://github.com/esolutionsone/customCardComponent) | Custom component source | 2022-07-29 | No reason in the notes |
| [esolutionsone/REST-API-Explorer-Example](https://github.com/esolutionsone/REST-API-Explorer-Example) | Custom component source | 2023-07-20 | No reason in the notes |
| [esolutionsone/timesheet-app](https://github.com/esolutionsone/timesheet-app) | Custom component source | 2022-10-14 | No reason in the notes |
| [ikochetkov/nxu-searchable-dropdown](https://github.com/ikochetkov/nxu-searchable-dropdown) | Custom component source | 2020-12-02 | No reason in the notes |
| [kunalkhatri/sn-google-maps-ui-component](https://github.com/kunalkhatri/sn-google-maps-ui-component) | Custom component source | 2025-04-09 | No reason in the notes |
| [MarcMouries/Milestone-Component](https://github.com/MarcMouries/Milestone-Component) | Custom component source | 2025-02-03 | No reason in the notes |
| [MarcMouries/sn-linkanalysis-component](https://github.com/MarcMouries/sn-linkanalysis-component) | Custom component source | 2024-03-15 | No reason in the notes |
| [MarcMouries/sn-Related-Records-component](https://github.com/MarcMouries/sn-Related-Records-component) | Custom component source | 2023-01-03 | No reason in the notes |
| [MarcMouries/sn-uib-component-template](https://github.com/MarcMouries/sn-uib-component-template) | Custom component source | 2023-07-26 | No reason in the notes |
| [NowComponents/ne-tinymce](https://github.com/NowComponents/ne-tinymce) | Custom component source | 2020-10-21 | No reason in the notes |
| [NowComponents/tag-field](https://github.com/NowComponents/tag-field) | Custom component source | 2020-10-14 | No reason in the notes |
| [Quixomatic/example-react-component](https://github.com/Quixomatic/example-react-component) | Custom component source | 2023-01-15 | No reason in the notes |
| [ServiceNowDevProgram/am-quick-add](https://github.com/ServiceNowDevProgram/am-quick-add) | Custom component source | 2020-10-10 | No reason in the notes |
| [ServiceNowDevProgram/covid-dash-component](https://github.com/ServiceNowDevProgram/covid-dash-component) | Custom component source | 2026-02-04 | No reason in the notes |
| [ServiceNowNextExperience/uic-cors-request](https://github.com/ServiceNowNextExperience/uic-cors-request) | Custom component source | 2022-12-01 | No reason in the notes |
| [willCosta000/ui-framework-servicenow-example](https://github.com/willCosta000/ui-framework-servicenow-example) | Custom component source | 2026-01-23 | No reason in the notes |
| [wybren1986/servicenow-attachment-viewer](https://github.com/wybren1986/servicenow-attachment-viewer) | Custom component source | 2026-04-14 | No reason in the notes |
| [Artur-data-DEV/Training-Operations-Command-Center](https://github.com/Artur-data-DEV/Training-Operations-Command-Center) | Fluent SDK application | 2026-05-20 | No reason in the notes |
| [benglo/servicenow-theme-loader](https://github.com/benglo/servicenow-theme-loader) | Tool or other | 2025-11-11 | No reason in the notes |
| [c2pig/now-erp-overlay-app](https://github.com/c2pig/now-erp-overlay-app) | Tool or other | 2026-11-20 | No reason in the notes |
| [csuiter/ai-use-case-tracker](https://github.com/csuiter/ai-use-case-tracker) | Tool or other | 2026-02-26 | No reason in the notes |
| [cuneytbozok/sn-maf](https://github.com/cuneytbozok/sn-maf) | Fluent SDK application | 2026-04-16 | No reason in the notes |
| [DanielMadsenDK/NowDev-AI-Toolbox](https://github.com/DanielMadsenDK/NowDev-AI-Toolbox) | Fluent SDK application | 2026-10-20 | No reason in the notes |
| [drew-mason/pln-poker](https://github.com/drew-mason/pln-poker) | Fluent SDK application | 2025-12-17 | No reason in the notes |
| [drew-mason/servicenow-planning-poker](https://github.com/drew-mason/servicenow-planning-poker) | Tool or other | 2025-12-11 | No reason in the notes |
| [dylanlindgren/servicenow-reactor](https://github.com/dylanlindgren/servicenow-reactor) | Tool or other | 2025-02-07 | No reason in the notes |
| [elinsoftware/servicenow-react-app](https://github.com/elinsoftware/servicenow-react-app) | Tool or other | 2025-04-20 | No reason in the notes |
| [hookland1-hub/nowsdk-pm](https://github.com/hookland1-hub/nowsdk-pm) | Tool or other | 2026-07-06 | No reason in the notes |
| [id-unibe-ch/ch-unibe-sn-case-layout](https://github.com/id-unibe-ch/ch-unibe-sn-case-layout) | Tool or other | 2026-10-08 | No reason in the notes |
| [IvanBBaev/servicenow-mcp-ai](https://github.com/IvanBBaev/servicenow-mcp-ai) | Tool or other | 2026-11-13 | No reason in the notes |
| [j4sp3rr/ServiceNow-PA-dashboard-in-configurable-workspaces](https://github.com/j4sp3rr/ServiceNow-PA-dashboard-in-configurable-workspaces) | Tool or other | 2024-07-10 | No reason in the notes |
| [janmoser87/ui-builder-dock-for-servicenow](https://github.com/janmoser87/ui-builder-dock-for-servicenow) | Tool or other | 2026-04-16 | No reason in the notes |
| [janmoser87/ui-framework-react-wrapper-tool](https://github.com/janmoser87/ui-framework-react-wrapper-tool) | Tool or other | 2026-03-10 | Chapter 12 names it. |
| [jjnaga/servicenow-ai-rig](https://github.com/jjnaga/servicenow-ai-rig) | Fluent SDK application | 2026-08-27 | No reason in the notes |
| [kunalkhatri/snow_screensaver](https://github.com/kunalkhatri/snow_screensaver) | Tool or other | 2024-08-26 | No reason in the notes |
| [MarsLandingMedia/Lumen](https://github.com/MarsLandingMedia/Lumen) | Tool or other | 2026-07-28 | No reason in the notes |
| [modesty/fluent-mcp](https://github.com/modesty/fluent-mcp) | Tool or other | 2026-11-24 | No reason in the notes |
| [omarhuertasllc-ops/TravelExpenseSN](https://github.com/omarhuertasllc-ops/TravelExpenseSN) | Fluent SDK application | 2026-11-01 | No reason in the notes |
| [Pedr0Leite/sn-erp-crm-360](https://github.com/Pedr0Leite/sn-erp-crm-360) | Fluent SDK application | 2026-08-12 | No reason in the notes |
| [Quixomatic/ui-renderer-react-simple](https://github.com/Quixomatic/ui-renderer-react-simple) | Tool or other | 2026-11-18 | No reason in the notes |
| [Reecepoulsen/uib-component-cli](https://github.com/Reecepoulsen/uib-component-cli) | Tool or other | 2025-05-21 | No reason in the notes |
| [sacha4hcas/ServiceWorkout](https://github.com/sacha4hcas/ServiceWorkout) | Fluent SDK application | 2026-10-21 | No reason in the notes |
| [sachinbhasin11/meeting_notes_app_v1](https://github.com/sachinbhasin11/meeting_notes_app_v1) | Fluent SDK application | 2026-05-11 | No reason in the notes |
| [serac-labs/serac](https://github.com/serac-labs/serac) | Tool or other | 2026-10-20 | Too large (452 MB). It holds a tool, not records. |
| [ServiceNowNextExperience/graphiql](https://github.com/ServiceNowNextExperience/graphiql) | Tool or other | 2023-11-01 | No reason in the notes |
| [ServiceNowNextExperience/killer-experience-lab-22](https://github.com/ServiceNowNextExperience/killer-experience-lab-22) | Tool or other | 2022-08-06 | The file list came back empty. |
| [ServiceNowNextExperience/photobooth-public-portal](https://github.com/ServiceNowNextExperience/photobooth-public-portal) | Tool or other | 2024-08-06 | No reason in the notes |
| [ServiceNowNextExperience/youiblive-qanda-app](https://github.com/ServiceNowNextExperience/youiblive-qanda-app) | Tool or other | 2023-07-30 | The file list came back empty. |
| [siddhardhan/now-sdk-claude-tictactoe](https://github.com/siddhardhan/now-sdk-claude-tictactoe) | Fluent SDK application | 2026-06-17 | No reason in the notes |
| [tehubersheezy/sn-weekend-change-manager](https://github.com/tehubersheezy/sn-weekend-change-manager) | Fluent SDK application | 2026-07-20 | No reason in the notes |
| [vsasanka/YT-UI-Builder](https://github.com/vsasanka/YT-UI-Builder) | Tool or other | 2025-05-31 | No reason in the notes |
| [yvain13/Market_research_app](https://github.com/yvain13/Market_research_app) | Fluent SDK application | 2026-05-18 | No reason in the notes |
| [yvain13/sn-cyber-app](https://github.com/yvain13/sn-cyber-app) | Fluent SDK application | 2025-11-27 | No reason in the notes |

The notes also name three groups that the code search showed and the research did not scan: tool servers and skill packs that only name the tables, about 20 more repositories with a single custom component, and about 30 student applications that hold only the standard template pages. The notes do not list them one by one.

## D.4 GitLab

The search ran on 2026-11-26 and 2026-11-27. GitLab lets a visitor search project names, paths and descriptions only. The search of file contents needs a login, and the research did not log in. So a project is invisible here when its name does not say "ServiceNow". The research ran more than 20 search terms and kept 385 projects that look like ServiceNow work. It listed the file names of each one.

| Result, by file names | Projects |
|---|---|
| UX record XML (`sys_ux_*`, `sys_uib_*` or declarative action tables) | 7, of which one is a copy of another |
| Custom component source (`now-ui.json`) | 1 |
| Fluent SDK source (`.now.ts`) | 3, none with a workspace |
| Exported application with no UX record | 70 |
| Empty repository | 31 |
| Clone refused | 1 |
| Other: pipelines, API clients, portal widgets, scripts | 272 |

The 7 clones are in `sources/github/community/` with the prefix `gitlab__`. The 70 applications with no UX record are listed in section 6 of `notes/github/community-repos-other-hosts.md`.

| Repository | Owner | What it holds | Last commit | How the monograph used it |
|---|---|---|---|---|
| [incatech-help-desk-portal](https://gitlab.com/michael-haddad1/incatech-help-desk-portal) | michael-haddad1 | A help desk application from 2022 with two experiences. It is the largest set on GitLab. It holds the table `sys_ux_route_permission`. | 2022-06-09 | Named in chapters 3, 4, 9 (6 mentions) |
| [stock-servicenow-app](https://gitlab.com/anxelD/stock-servicenow-app) | anxelD | A standard template workspace from 2022 over a stocks table. | 2022-10-25 | Read; low value. No chapter names it. |
| [servicenow-graphql-tutorial](https://gitlab.com/jon.lind/servicenow-graphql-tutorial) | jon.lind | A template workspace with one GraphQL data broker. | 2022-07-07 | Named in chapter 5 (5 mentions) |
| [servicenow-custome-workspace](https://gitlab.com/savithamanigandan10/servicenow-custome-workspace) | savithamanigandan10 | A workspace built by hand in a recent UI Builder (December 2025). The most useful of the seven. | 2025-12-05 | Named in chapters 14, 16, 17c (11 mentions) |
| [configuration-verification](https://gitlab.com/lukasz.bojara/configuration-verification) | lukasz.bojara | A legacy Agent Workspace application from 2019, for contrast. | 2019-10-12 | Read; for contrast only. No chapter names it. |
| [servicenow_accenture](https://gitlab.com/dinu08642/servicenow_accenture) | dinu08642 | An application with three UI pages. It has no UI Builder page. | 2026-09-08 | Read; not a UI Builder source. No chapter names it. |
| [servicenow-test-task](https://gitlab.com/vlodis44/servicenow-test-task) | vlodis44 | Five custom components from a 2020 exercise. | 2020-08-23 | Named in chapter 12 (1 mention) |

Four more candidates are in the notes. We did not clone them.

| Repository | Last activity | Reason |
|---|---|---|
| [Raj040404/stock-servicenow-app](https://gitlab.com/Raj040404/stock-servicenow-app) | 2025-04-24 | A copy of `anxelD/stock-servicenow-app`, which we cloned. |
| [eSchreurs/servicenow-gitlab-oauth](https://gitlab.com/eSchreurs/servicenow-gitlab-oauth) | 2026-03-27 | A Fluent application with a UI page. It has no UI Builder content. |
| [chriss94/servicenow-platform-debugger](https://gitlab.com/chriss94/servicenow-platform-debugger) | 2026-10-14 | A Fluent application. No file name points to a workspace. We did not read the file contents. |
| [chriss94/blast-radius-analyzer](https://gitlab.com/chriss94/blast-radius-analyzer) | 2026-09-16 | A Fluent application. No file name points to a workspace. |

The GitLab clones arrived after most chapter writers ran. A later revision round added their new facts. These are the tables `sys_ux_route_permission` and `sys_ux_diagnostic_rule_dismiss`, the field `sys_ux_macroponent.form_factors` and the value type `CLIENT_RESPONSIVE_QUERY`.

## D.5 ServiceNow Share

The search ran in a browser on 2026-11-26. `STATE.md` and the shortlist say that it used 10 keywords. The saved raw file `sources/share/search_raw.json` holds 9 keywords: UI Builder, workspace, Next Experience, UIB, declarative action, custom component, Now Experience, Polaris, macroponent. The search showed 126 different projects. We put 27 on a shortlist and downloaded all 27 as update set XML files. We read the XML and imported none.

Each link below joins two parts from the project files. The path comes from the file `share_meta.json` of the project. The site address `https://developer.servicenow.com` comes from one full Share link in a video description. The column "Version" is the version in that path. We did not open the links for this register.

| Project | Author | Version | Created | Last update by the owner | What it holds | How the monograph used it |
|---|---|---|---|---|---|---|
| [Dashboards & Reports Manager](https://developer.servicenow.com/connect.do#!/share/contents/7295176_dashboards_reports_manager_a_custom_workspace_built_via_ui_builder?v=2.01&t=PRODUCT_DETAILS) | Jagjeet Singh | 2.01 | Jul 07, 2023 | 2024-01-25 | A full workspace and a set of portal pages: 37 pages, 125 client scripts, themes, declarative actions. | Named in chapters 3, 4, 6, 14, 17b, 18 (10 mentions) |
| [CodeNow](https://developer.servicenow.com/connect.do#!/share/contents/9885360_codenow?v=0.4&t=PRODUCT_DETAILS) | Markenson Gilles | 0.4 | Aug 20, 2024 | 2024-09-17 | A code playground. It is a named application in the Global scope. | Named in chapters 6, 14, 15, 16, 18 (19 mentions) |
| [Forge IDE](https://developer.servicenow.com/connect.do#!/share/contents/1208055_forge_ide?v=1.4&t=PRODUCT_DETAILS) | Reece Poulsen | 1.4 | Jul 14, 2025 | 2026-05-11 | An editor for scoped applications. One very large page with 53 client scripts. | Named in chapters 5, 14, 16 (11 mentions) |
| [Dev Base](https://developer.servicenow.com/connect.do#!/share/contents/1208055_dev_base?v=1&t=PRODUCT_DETAILS) | Reece Poulsen | 1 | Nov 18, 2024 | 2024-11-18 | A workspace with two pages. | Named in chapters 4, 14, 18 (3 mentions) |
| [UI Builder REST API Integration](https://developer.servicenow.com/connect.do#!/share/contents/8972467_ui_builder_rest_api_integration?v=1&t=PRODUCT_DETAILS) | Amit Gujarathi | 1 | Feb 28, 2023 | 2023-02-28 | The smallest complete experience in the set. One page calls a REST message. | Named in chapter 16 (1 mention) |
| [Agent Scratchpad](https://developer.servicenow.com/connect.do#!/share/contents/9074784_agent_scratchpad?v=1.01&t=PRODUCT_DETAILS) | Parag Mone | 1.01 | Jun 14, 2022 | 2023-04-10 | Its own experience, and the same page as a sidebar tab in another workspace. | Named in chapters 2, 14, 15, 16, 17a, 18 (11 mentions) |
| [Mindful Workspace](https://developer.servicenow.com/connect.do#!/share/contents/9074784_mindful_workspace1?v=1.1&t=PRODUCT_DETAILS) | Parag Mone | 1.1 | Jun 28, 2022 | 2023-03-17 | One page added to an existing workspace, with a change to its toolbar. | Named in chapter 14 (1 mention) |
| [Copy UIB Page](https://developer.servicenow.com/connect.do#!/share/contents/2135156_copy_uib_page?v=1&t=PRODUCT_DETAILS) | Nick Olmstead | 1 | Mar 12, 2026 | 2026-03-12 | One UI action that copies a page and its variants. | Named in chapter 16 (1 mention) |
| [Configure Kanban UI component with dynamic cards and lanes](https://developer.servicenow.com/connect.do#!/share/contents/4047086_configure_kanban_ui_component_with_dynamic_cards_and_lanes?v=2&t=PRODUCT_DETAILS) | sasikanth reddy vayalpati | 2 | Aug 27, 2023 | 2024-07-29 | One page with the Kanban Board component and two transform data brokers. | Named in chapters 0, 3, 4, 6, 17b (8 mentions) |
| [Domain hierarchy view in Workspace](https://developer.servicenow.com/connect.do#!/share/contents/1577509_domain_hierarchy_view_in_workspace?v=1&t=PRODUCT_DETAILS) | Diego Chavez | 1 | Apr 08, 2026 | 2026-04-08 | One page added to Service Operations Workspace. The newest page in the set. | Named in chapter 15 (1 mention) |
| [Esignature Approvals for Workspaces](https://developer.servicenow.com/connect.do#!/share/contents/2421893_esignature_approvals_for_workspaces?v=1&t=PRODUCT_DETAILS) | Raghav Sharma | 1 | Nov 06, 2025 | 2025-11-06 | Approve and Reject buttons for the approval form in a workspace. Action records only. | Read; in the notes. No chapter names it. |
| [Next Experience - Drawer Component](https://developer.servicenow.com/connect.do#!/share/contents/3451236_next_experience_drawer_component?v=0.2&t=PRODUCT_DETAILS) | Ben Glock | 0.2 | Oct 22, 2025 | 2026-01-13 | A custom component. A tool wrote the file; it is not an export. | Named in chapters 0, 12, 14, 16 (38 mentions) |
| [Clickable Wrapper Component for UI Builder](https://developer.servicenow.com/connect.do#!/share/contents/5976514_clickable_wrapper_component_for_ui_builder?v=1.1&t=PRODUCT_DETAILS) | Aylee Andersen | 1.1 | Dec 07, 2023 | 2024-04-26 | A custom component that makes any component respond to a click. | Named in chapters 0, 12 (20 mentions) |
| [TUI Image Editor Custom Component](https://developer.servicenow.com/connect.do#!/share/contents/1906731_tui_image_editor_custom_component?v=1&t=PRODUCT_DETAILS) | Andrew Grant | 1 | Apr 03, 2023 | 2025-06-27 | A custom component that wraps an image editor. | Named in chapter 12 (14 mentions) |
| [Servicenow Next Experience themes - Green, Rose, Black and White, Blue](https://developer.servicenow.com/connect.do#!/share/contents/9845223_servicenow_next_experience_ui_themes?v=1&t=PRODUCT_DETAILS) | Avinash Devadass | 1 | Jan 30, 2023 | 2025-04-28 | One theme with colour styles: 8 styles and 15 theme links. | Named in chapter 11 (1 mention) |
| [Polaris/Next Experience Theme Generator](https://developer.servicenow.com/connect.do#!/share/contents/2483566_polarisnext_experience_theme_generator1?v=1&t=PRODUCT_DETAILS) | Michael Rassi | 1 | Dec 19, 2022 | 2023-04-05 | A script that builds a theme variant from system properties. | Read; in the notes. No chapter names it. |
| [Next Experience UI (Polaris) Theme Pack](https://developer.servicenow.com/connect.do#!/share/contents/4142867_next_experience_ui_polaris_theme_pack?v=1&t=PRODUCT_DETAILS) | Russ Tarbox | 1 | Apr 06, 2023 | 2024-09-09 | One theme with 8 styles. | Named in chapter 11 (2 mentions) |
| [UI16 Classics Remastered: The Retro Collection!](https://developer.servicenow.com/connect.do#!/share/contents/6592535_ui22_themes1?v=4&t=PRODUCT_DETAILS) | Eric Riemer | 4 | Oct 12, 2023 | 2025-05-05 | One theme with 16 styles that copy old UI16 colours. | Read; in the notes. No chapter names it. |
| [Next Experience / Polaris - Red Dark Mode](https://developer.servicenow.com/connect.do#!/share/contents/5121264_next_experience_polaris_red_dark_mode?v=1&t=PRODUCT_DETAILS) | Andrew Parkes | 1 | Nov 14, 2022 | 2022-12-12 | One dark colour variant. | Named in chapter 11 (2 mentions) |
| [NextExperience Theme Quick Switch](https://developer.servicenow.com/connect.do#!/share/contents/6290615_nextexperience_theme_quick_switch?v=1&t=PRODUCT_DETAILS) | Adam Celli | 1 | Feb 07, 2024 | 2024-02-07 | One UI action that changes the theme. | Read; in the notes. No chapter names it. |
| [Rollout Next Experience](https://developer.servicenow.com/connect.do#!/share/contents/2262252_rollout_next_experience?v=1&t=PRODUCT_DETAILS) | Roshan Rao | 1 | Mar 04, 2022 | 2022-11-22 | A tool that turns Next Experience on for chosen users. | Named in chapter 11 (1 mention) |
| [Mention Notifications in Next Experience](https://developer.servicenow.com/connect.do#!/share/contents/4543964_mention_notifications_in_next_experience?v=1.1&t=PRODUCT_DETAILS) | Astrid Sapphire | 1.1 | Sep 17, 2023 | 2024-07-06 | A notification for mentions, with a flow. | Read; in the notes. No chapter names it. |
| [Switch to Service Operation Workspace from Incident](https://developer.servicenow.com/connect.do#!/share/contents/3044252_switch_to_service_operation_workspace_from_incident?v=1&t=PRODUCT_DETAILS) | Ahmed Drar | 1 | May 25, 2023 | 2025-02-23 | One UI action that opens a record in Service Operations Workspace. | Read. It holds no UI Builder record. The notes use it for the form of a workspace URL. |
| [Turn Dashboard into Platform Analytics board](https://developer.servicenow.com/connect.do#!/share/contents/5348398_turn_dashboard_into_platform_analytics_board?v=1&t=PRODUCT_DETAILS) | Muralidharan B S | 1 | Dec 22, 2023 | 2023-12-28 | One UI action and one script include that convert a dashboard. | Named in chapter 9 (1 mention) |
| [Moment.js for Configruable Workspaces (WEP)](https://developer.servicenow.com/connect.do#!/share/contents/5672333_momentjs_for_configruable_workspaces_wep?v=1&t=PRODUCT_DETAILS) | Paul Morris | 1 | Aug 23, 2023 | 2023-08-30 | One UI script that holds a date library. | Dismissed: it holds no UI Builder record. |
| [Open Variable Editor](https://developer.servicenow.com/connect.do#!/share/contents/1285939_record_produced_variable_editor?v=2.1&t=PRODUCT_DETAILS) | Richard Schmidt | 2.1 | Oct 06, 2026 | 2026-10-10 | A variable editor for the classic UI. | Dismissed: it holds classic UI records only. |
| [Projects for Industrial Workspace](https://developer.servicenow.com/connect.do#!/share/contents/9815116_projects_for_industrial_workspace?v=1&t=PRODUCT_DETAILS) | Ben Barker | 1 | Jan 04, 2026 | 2026-01-04 | One related list row for a workspace view. | Dismissed: it holds one related list row and no UI Builder record. |

The chapters use short names for some of these files. CLICK is the Clickable Wrapper, TUI is the TUI Image Editor, DRAWER is the Drawer Component and DRM is the Dashboards & Reports Manager.

### Share projects that the search showed and we did not download

These 99 projects were in the search result and not on the shortlist. The project files give no reason for each one. The shortlist kept the projects that are built with UI Builder, are for a workspace, are a custom component, or change the Next Experience shell or its themes. The files hold no link and no author for these projects. The last column names the search keywords that showed the project.

| Project | Created | Category | Keywords |
|---|---|---|---|
| Accelerator for Web Apps | Jul 28, 2014 | Custom Apps | custom component |
| Activating/adding Table Cleaners | Jul 31, 2023 | Utilities | Now Experience |
| Agentic Use Case Case Evaluator - Know Before You Build | May 18, 2026 | Service Portal Widgets | Now Experience |
| Angular Web application with ServiceNow | May 03, 2019 | Custom Apps | custom component |
| Application Schema Map | Oct 20, 2024 | Utilities | Now Experience |
| Arctic | Jun 01, 2022 | Themes | Next Experience, Now Experience |
| Aria Support Ticket System Spoke | Nov 06, 2023 | IntegrationHub Spoke | custom component |
| Attestation Grouping Native view. | Jun 08, 2025 | Utilities | workspace |
| Automatically @Mention All Users in a Group | Feb 29, 2024 | Process Automation | Next Experience, Now Experience |
| Capture Custom Navigation Tools for ServiceNow | Dec 19, 2023 | Utilities | Now Experience |
| Catalog Item Explorer | Oct 08, 2023 | Service Portal Widgets | custom component |
| Cherry Berry (Red) | Jul 07, 2022 | Themes | Polaris |
| Cloud Provisioning - Launch Amazon workspace from ServiceNow cloud user catalog item | Dec 23, 2020 | Cloud Management Recipes | workspace |
| Cluster Treemap Analyzer | Aug 20, 2026 | Utilities | Now Experience |
| Company Holiday Calendar | Dec 12, 2019 | Employee Experience Packs | Next Experience |
| Company Holiday Calendar on Now Mobile | May 28, 2020 | Employee Experience Packs | Now Experience |
| Copy Update Set | Apr 18, 2023 | Utilities | Next Experience, Now Experience |
| Custom Application Design Document Generator | Jul 29, 2019 | Custom Apps | custom component |
| Custom theme - Midnight City | Jan 18, 2023 | Themes | Now Experience |
| CZ - Polaris UI User Select | Apr 29, 2022 | Designs | Next Experience, Now Experience, Polaris |
| CZ - Record Package | Apr 10, 2019 | Scripts | workspace |
| Deploy Bulk Update sets from/to any insatnces | Jul 05, 2023 | Utilities | Next Experience |
| Document Composer | Jun 23, 2024 | Custom Apps | custom component |
| Dynamic Bulk Approval Widget for Portal | Jan 19, 2026 | Service Portal Widgets | custom component, Now Experience |
| Dynamic Integration Set | Aug 17, 2021 | Integrations | Now Experience |
| Dynamic PDF Generation Framework | Nov 24, 2025 | Scripts | custom component |
| Dynamic SVGs in Service Portal by Intellective | Sep 17, 2020 | Service Portal Widgets | Now Experience |
| Email+ | Nov 15, 2021 | Custom Apps | custom component |
| Embedded Content Application | Aug 16, 2019 | Custom Apps | custom component |
| Employee Center - Payroll Calendar - Utility | Jun 22, 2026 | Service Portal Widgets | custom component |
| Enhance the approval experience on Service portal | Jul 13, 2025 | Designs | Next Experience |
| ESLint configuration for ServiceNow | Aug 03, 2025 | Scripts | Now Experience |
| Export Table Records to PDF – Utility | Nov 03, 2025 | Utilities | Now Experience |
| Export Updateset With Name | Oct 09, 2018 | App Extensions | custom component |
| Featured Announcements Suite: Floating Carousel & Dedicated Feed Page | Sep 14, 2026 | Service Portal Widgets | custom component |
| FeudNow | Aug 04, 2021 | Custom Apps | Now Experience |
| Field Help | Jul 11, 2022 | Utilities | Next Experience |
| Find attachments in ServiceNow without opening records | May 29, 2023 | Utilities | Now Experience |
| Flow Finder [a.k.a., flowFinder] | Apr 13, 2026 | Custom Apps | custom component |
| Gemini AI for ServiceNow | May 03, 2025 | Integrations | custom component, Now Experience |
| Global search by sys_id | Sep 30, 2019 | Utilities | Now Experience |
| Google ReCaptcha for Service Portal by Intellective | Sep 15, 2020 | Utilities | custom component, Now Experience |
| Instance backup | Jul 11, 2026 | Utilities | Now Experience |
| Instance Change Control | Feb 24, 2026 | Custom Apps | workspace |
| Integration hub spoke to read secret from AWS secrets Manager | Apr 24, 2023 | IntegrationHub Spoke | Polaris |
| Keyboard shortcuts for the scope selector menu | Jun 28, 2022 | Utilities | Next Experience, Now Experience |
| LCHH - Overriding the Next UI Theme - Featuring Blimey | Jun 27, 2022 | Themes | UI Builder, Polaris |
| Location Hierarchy | Aug 06, 2025 | Custom Apps | workspace |
| Machine Ledger: 52-Week Asset Maintenance & Work Order Dashboard | Jul 08, 2026 | Dashboards | custom component |
| MAD (Meaningful Adjacency Datafactory) | Nov 01, 2015 | Custom Apps | custom component |
| MAN (Meaningful Adjacency Navigator) | Nov 01, 2015 | Custom Apps | custom component, Now Experience |
| Michigan Rivalry Themes | Jul 25, 2022 | Themes | Polaris |
| Navigate to List View from any Record Form | Oct 21, 2024 | Utilities | Now Experience |
| Next Experience / Polaris - Minty Fresh | Dec 12, 2022 | Themes | Next Experience, Now Experience, Polaris |
| Next Experience NFL Themes | Dec 16, 2022 | Themes | Next Experience, Now Experience, Polaris |
| Next Experience Theme - Green | May 30, 2022 | Themes | Next Experience, Now Experience, Polaris |
| Next UI Theme Adjuster | Jan 31, 2023 | Service Portal Widgets | UI Builder, Next Experience, Now Experience |
| Next UI Toggle | Feb 03, 2022 | Themes | Next Experience, Polaris |
| Now Mobile - QR Scan | May 27, 2020 | Employee Experience Packs | Now Experience |
| Objectify | Mar 04, 2016 | Utilities | Now Experience |
| Open in Workspace | Oct 13, 2020 | Utilities | workspace |
| OpenAPI Integration Framework | Jan 14, 2026 | Integrations | custom component |
| Performance Analytics Dashboard Factory | Oct 17, 2014 | App Extensions | custom component |
| Platform Analytics Experience in the Portal | Oct 24, 2024 | Dashboards | Now Experience |
| Prep4Test | Sep 04, 2022 | Custom Apps | Now Experience |
| Preview Draft Articles in Service Portal | Feb 23, 2023 | Service Portal Widgets | Now Experience |
| Project Management Application | Oct 29, 2026 | Custom Apps | workspace, Now Experience |
| PURP | May 24, 2022 | Themes | Next Experience |
| Quantum Search | Apr 15, 2026 | Utilities | workspace, Next Experience, Now Experience, Polaris |
| Raycast Extension – ACLs for Non-Admin Users | Nov 22, 2024 | App Extensions | Now Experience |
| Raycast Extension – Default OAuth Client | May 18, 2026 | App Extensions | Now Experience |
| Reopen Doc Task - Utility - HR Configurable Workspace | Feb 11, 2025 | Utilities | workspace |
| ReOpen Security Incident Response Incident | Jun 25, 2025 | Process Automation | workspace |
| Resty - The Integration Framework | Aug 21, 2026 | Custom Apps | UI Builder |
| Review Update Set: Find and Move Delete and Cross-Scope Captures | Nov 05, 2026 | Utilities | custom component |
| SA Incident Integration API | Feb 28, 2023 | Integrations | custom component |
| Sacré Bleu (Blue Oh My) | May 31, 2022 | Themes | Next Experience |
| Service Portal - Dark Mode Widget | Dec 23, 2025 | Service Portal Widgets | workspace, Next Experience, custom component, Now Experience |
| Service Portal Pagination | Feb 10, 2019 | Service Portal Widgets | Next Experience, custom component, Now Experience |
| ServiceNow Integrations automated Health Check | Nov 22, 2019 | Integrations | custom component |
| Share Article Widget v2 | Oct 23, 2020 | Service Portal Widgets | custom component |
| Sidebar Chat Generator | Feb 25, 2023 | App Extensions | Next Experience, Now Experience, Polaris |
| Simple Group Membership Logger | Jan 07, 2026 | Custom Apps | custom component |
| Slushbucket interface for List Collector fields in Portal and Workspace | Jun 12, 2026 | Service Portal Widgets | UI Builder, workspace |
| SmartAjax - Write GlideAjax Data Lookups in 1 L.O.C. | Jun 19, 2018 | Scripts | workspace |
| SNICH (VSCode Extension) | May 08, 2019 | Utilities | workspace |
| Subscription Center | Apr 11, 2016 | App Extensions | UI Builder |
| Switch to CSM Workspace from Case | Feb 23, 2025 | Scripts | workspace |
| Sync Time Cards to task "Time Worked" Timer | Apr 27, 2020 | Scripts | workspace |
| Tabbed Table Widget | Nov 14, 2019 | Service Portal Widgets | custom component |
| Table Footprint Generator | Dec 16, 2023 | Utilities | Now Experience |
| Table Saw | Aug 28, 2015 | Custom Apps | Now Experience |
| Telegram Messenger | Jul 30, 2020 | Integrations | Now Experience |
| The speaking Portal | Jun 05, 2022 | Service Portal Widgets | custom component |
| Toggle UI Shell | Oct 21, 2024 | Utilities | Now Experience |
| Virtual Agent Auto-routing to Live Agent After Unsuccessful Requests | May 13, 2021 | Virtual Agent | Now Experience |
| Virtual Agent Topic: Weather | Apr 07, 2021 | Virtual Agent | Now Experience |
| Voice Search Button for the Employee Center | Dec 26, 2024 | Service Portal Widgets | Next Experience, Now Experience |
| Workstation Vulnerabilties Remediation - Service Portal Widget | Mar 09, 2026 | Service Portal Widgets | workspace |

## D.6 Official documentation and web pages

The main source is the GitHub repository [ServiceNowDocs](https://github.com/ServiceNow/ServiceNowDocs). It holds the official documentation as Markdown files. The research read the branch `brazil` at the commit of 2026-11-19, and the branches `xanadu`, `yokohama`, `zurich`, `australia` and `store` for the history of the names. A file path in the repository maps to a page under `https://www.servicenow.com/docs/r/`.

| Documentation area read | Files |
|---|---|
| `application-development/ui-builder/` | 335, of which about 190 are setup pages for single components |
| `application-development/workspace-builder/` | 18 |
| `api-reference/ui-builder-api-reference/` | 3 |
| `platform-user-interface/`, top level | Declarative actions, theming, Unified Navigation and Configurable Workspace pages. The notes give no file count. |
| Single pages | `platform-security/access-control/acl-rule-types.md` and `application-development/servicenow-sdk/acl-api-now-ts.md` |

The table below lists the pages that have a URL in the notes. The chapters cite the documentation with the tag [DOC] and do not name the page, so we cannot count the citations for each page.

| Product area | Page | URL |
|---|---|---|
| App Engine Studio, ServiceNow Studio and Creator Studio | App Engine Studio | [link 1](https://www.servicenow.com/docs/r/zurich/application-development/app-engine-studio/aes-overview.html), [link 2](https://www.servicenow.com/docs/r/zurich/application-development/app-engine-studio/app-engine-vs-aes.html), [link 3](https://www.servicenow.com/docs/r/zurich/application-development/app-engine-studio/add-experience.html) |
| App Engine Studio, ServiceNow Studio and Creator Studio | ServiceNow Studio | [link](https://www.servicenow.com/docs/r/zurich/application-development/servicenow-studio-classic/exploring-servicenow-studio.html) |
| App Engine Studio, ServiceNow Studio and Creator Studio | Legacy Studio release notes (Zurich) | [link](https://www.servicenow.com/docs/r/zurich/release-notes/legacy-servicenow-studio-rn.html) |
| App Engine Studio, ServiceNow Studio and Creator Studio | Creator Studio | [link](https://www.servicenow.com/docs/r/zurich/application-development/creator-studio/crs-choosing-your-experience.html) |
| Application development, general | `extend-existing-servicenow-experiences.html` | [link](https://www.servicenow.com/docs/r/application-development/extend-existing-servicenow-experiences.html) |
| Configurable Workspace and Workspace Builder | "Exploring Configurable Workspace" (file still named `learn-about-agent-workspace`) | [link](https://www.servicenow.com/docs/r/zurich/platform-user-interface/learn-about-agent-workspace.html) |
| Configurable Workspace and Workspace Builder | Configurable Workspace glossary | [link](https://www.servicenow.com/docs/r/zurich/platform-user-interface/configurable-workspace-glossary.html) |
| Configurable Workspace and Workspace Builder | "Understand the ServiceNow UI experiences" | [link](https://www.servicenow.com/docs/r/zurich/application-development/understand-different-ui-experiences.html) |
| Configurable Workspace and Workspace Builder | "Add a workspace to the Unified Navigation Workspaces menu" | [link](https://www.servicenow.com/docs/r/zurich/platform-user-interface/add-workspace-unified-navigation.html) |
| Configurable Workspace and Workspace Builder | Workspace Builder | [link 1](https://www.servicenow.com/docs/r/zurich/application-development/workspace-builder/exploring-workspace-builder.html), [link 2](https://www.servicenow.com/docs/r/zurich/application-development/workspace-builder/accessing-workspace-builder-aes-crs.html), [link 3](https://www.servicenow.com/docs/r/store-release-notes/store-rn-plat-app-engine-aes-workspace-builder.html) |
| Configurable Workspace and Workspace Builder | `workspace-builder-add-workspace.html` | [link](https://www.servicenow.com/docs/r/application-development/workspace-builder/workspace-builder-add-workspace.html) |
| Declarative actions | `configure-da-ui-interactions.html` | [link](https://www.servicenow.com/docs/r/platform-user-interface/configure-da-ui-interactions.html) |
| Declarative actions | `declarative-actions-landing.html` | [link](https://www.servicenow.com/docs/r/platform-user-interface/declarative-actions-landing.html) |
| Fluent SDK (official documentation) | `acl-api-now-ts.html` | [link](https://www.servicenow.com/docs/r/application-development/servicenow-sdk/acl-api-now-ts.html) |
| Fluent SDK (official documentation) | UI development with React (named in `notes/sdk/uipage-and-examples.md`) | [link](https://www.servicenow.com/docs/r/application-development/ui-development-react.html) |
| Lux | Lux (Brazil) | [link 1](https://www.servicenow.com/docs/r/application-development/exploring-lux.html), [link 2](https://www.servicenow.com/docs/r/application-development/lux-architecture.html), [link 3](https://www.servicenow.com/docs/r/application-development/exploring-lux-lab.html), [link 4](https://www.servicenow.com/docs/r/application-development/exploring-servicenow-ai-experience-lab-for-vs-code.html) |
| Next Experience, Core UI and theming | "Working in the Next Experience UI" | [link](https://www.servicenow.com/docs/r/zurich/platform-user-interface/next-experience-ui.html) |
| Next Experience, Core UI and theming | "Considerations for activating Next Experience" / "Enable Next Experience" | [link](https://www.servicenow.com/docs/r/zurich/platform-user-interface/next-experience-adoption-paths.html) |
| Next Experience, Core UI and theming | "Core UI" page (file still named `c_UI16`) | [link 1](https://www.servicenow.com/docs/r/zurich/platform-user-interface/c_UI16.html), [link 2](https://www.servicenow.com/docs/r/zurich/platform-user-interface/t_ActivateUI16.html) |
| Next Experience, Core UI and theming | "Working in the classic environment" | [link](https://www.servicenow.com/docs/r/zurich/platform-user-interface/working-in-classic-lists-and-forms.html) |
| Next Experience, Core UI and theming | "Working with themes in Next Experience" | [link 1](https://www.servicenow.com/docs/r/zurich/platform-user-interface/next-experience-theming.html), [link 2](https://www.servicenow.com/docs/r/zurich/platform-user-interface/difference-themes-variants.html) |
| Next Experience, Core UI and theming | PolarisUI - Scoped API | [link](https://www.servicenow.com/docs/r/zurich/api-reference/server-api-reference/PolarisUIScopedAPI.html) |
| Next Experience, Core UI and theming | Next Experience client-side scripting globals | [link](https://www.servicenow.com/docs/r/zurich/platform-user-interface/next-exp-client-script-globals.html) |
| Next Experience, Core UI and theming | Next Experience debugging preferences (Seismic Developer Tool) | [link](https://www.servicenow.com/docs/r/zurich/platform-user-interface/next-experience-debugging-preferences.html) |
| Next Experience, Core UI and theming | Next Experience release notes (Brazil) | [link 1](https://www.servicenow.com/docs/r/release-notes/next-experience-rn.html), [link 2](https://www.servicenow.com/docs/r/release-notes/component-rn.html), [link 3](https://www.servicenow.com/docs/r/release-notes/now-platform-ui-rn-landing.html) |
| Next Experience, Core UI and theming | `PolarisUIScopedAPI.html` | [link](https://www.servicenow.com/docs/r/api-reference/server-api-reference/PolarisUIScopedAPI.html) |
| Next Experience, Core UI and theming | `tb-create-theme.html` | [link](https://www.servicenow.com/docs/r/platform-user-interface/tb-create-theme.html) |
| Platform glossary | Platform glossary | No URL in the notes (read in the documentation repository) |
| Security and ACL types | `acl-rule-types.html` | [link](https://www.servicenow.com/docs/r/platform-security/access-control/acl-rule-types.html) |
| Security and ACL types | `sc-data-broker-rest-api-authorization.html` | [link](https://www.servicenow.com/docs/r/platform-security/instance-security-hardening-settings/sc-data-broker-rest-api-authorization.html) |
| ServiceNow CLI and custom components | `sn-cli-commands.html` | [link](https://www.servicenow.com/docs/r/zurich/application-development/servicenow-cli/sn-cli-commands.html) |
| ServiceNow CLI and custom components | `find-extensions.html` | [link](https://www.servicenow.com/docs/r/zurich/application-development/servicenow-cli/find-extensions.html) |
| ServiceNow CLI and custom components | `custom-components.html` | [link](https://www.servicenow.com/docs/r/zurich/application-development/custom-components.html) |
| ServiceNow CLI and custom components | `yokohama-washingtondc-uicomponentcliextension-release-notes.html` | [link](https://www.servicenow.com/docs/r/yokohama/delta-washingtondc-yokohama/yokohama-washingtondc-uicomponentcliextension-release-notes.html) |
| UI Builder | UI Builder overview (Zurich) | [link](https://www.servicenow.com/docs/r/zurich/application-development/ui-builder/ui-builder-overview.html) |
| UI Builder | UI Builder glossary (Zurich; unchanged in Brazil) | [link](https://www.servicenow.com/docs/r/zurich/application-development/ui-builder/ui-builder-glossary.html) |
| UI Builder | App shells (Zurich; unchanged in Brazil) | [link](https://www.servicenow.com/docs/r/zurich/application-development/ui-builder/app-shells-uibuilder.html) |
| UI Builder | "Configure how users interact with your applications in UI Builder" (experience definition) | [link](https://www.servicenow.com/docs/r/zurich/application-development/ui-builder/work-experiences.html) |
| UI Builder | Create an experience | [link](https://www.servicenow.com/docs/r/zurich/application-development/ui-builder/create-experience.html) |
| UI Builder | `controllers.html` | [link](https://www.servicenow.com/docs/r/application-development/ui-builder/controllers.html) |
| UI Builder | `define-client-scripts.html` | [link](https://www.servicenow.com/docs/r/application-development/ui-builder/define-client-scripts.html) |
| UI Builder | `enable-user-criteria-property.html` | [link](https://www.servicenow.com/docs/r/application-development/ui-builder/enable-user-criteria-property.html) |
| UI Builder | `record-page-configuration.html` | [link](https://www.servicenow.com/docs/r/application-development/ui-builder/record-page-configuration.html) |
| UI Builder | `security-roles.html` | [link](https://www.servicenow.com/docs/r/application-development/ui-builder/security-roles.html) |
| UI Builder | `ui-builder-overview.html` | [link](https://www.servicenow.com/docs/r/application-development/ui-builder/ui-builder-overview.html) |
| UI Builder | `uib-setup-information.html` | [link](https://www.servicenow.com/docs/r/application-development/ui-builder/uib-setup-information.html) |
| UI Builder client script API | `apiAPI.html` | [link](https://www.servicenow.com/docs/r/api-reference/ui-builder-api-reference/apiAPI.html) |
| UI Builder release notes and Store history | UI Builder release notes, Zurich | [link](https://www.servicenow.com/docs/r/zurich/release-notes/ui-builder-rn.html) |
| UI Builder release notes and Store history | UI Builder release notes, Australia | No URL in the notes (read in the documentation repository) |
| UI Builder release notes and Store history | Combined UI Builder release notes Washington DC to Yokohama | [link](https://www.servicenow.com/docs/r/yokohama/delta-washingtondc-yokohama/yokohama-washingtondc-uibuilder-release-notes.html) |
| UI Builder release notes and Store history | Combined UI Builder release notes Xanadu to Brazil | [link](https://www.servicenow.com/docs/r/delta-xanadu-brazil/brazil-xanadu-uibuilder-release-notes.html) (the notes say that this URL is inferred from other pages) |
| UI Builder release notes and Store history | UI Builder Store version history | [link](https://www.servicenow.com/docs/r/store-release-notes/store-platcap-rn-ui-builder.html) |

### ServiceNow Community and developer blog pages

These pages are not official documentation. Most are by ServiceNow employees. The research found them by web search and by links. There is no record of a full search of the Community site.

| Kind | Page | Used for |
|---|---|---|
| Community | [Next Experience UI Overview](https://www.servicenow.com/community/next-experience-articles/next-experience-ui-overview/ta-p/2332080) | Names and history, the notes for chapter 1 |
| Community | [Next Experience Architecture and Terminology](https://www.servicenow.com/community/next-experience-articles/next-experience-architecture-and-terminology/ta-p/2331947) | Names and history, the notes for chapter 1 |
| Community | [Getting started with Next Experience UI FAQs](https://www.servicenow.com/community/next-experience-articles/getting-started-with-next-experience-ui-faqs/ta-p/2331902) | Names and history, the notes for chapter 1 |
| Community | [Workspace Getting Started FAQs](https://www.servicenow.com/community/next-experience-articles/workspace-getting-started-faqs/ta-p/2331982) | Names and history, the notes for chapter 1 |
| Community | [UI Builder FAQ](https://www.servicenow.com/community/next-experience-articles/ui-builder-faq/ta-p/2331977) | Names and history, the notes for chapter 1 |
| Community | [Learn about the differences between Agent Workspace (Legacy) and Configurable Workspaces](https://www.servicenow.com/community/next-experience-articles/learn-about-the-differences-between-agent-workspace-legacy-and/ta-p/2332026) | Names and history, the notes for chapter 1 |
| Community | [Everything you need to know to get started with Next Experience, UI Builder, and Workspaces](https://www.servicenow.com/community/next-experience-articles/everything-you-need-to-know-to-get-started-with-next-experience/ta-p/2905482) | Names and history, the notes for chapter 1 |
| Community | [UI Builder 101](https://www.servicenow.com/community/next-experience-articles/ui-builder-101/ta-p/3110335) | Names and history, the notes for chapter 1 |
| Developer blog | [What New with Now Experience in Paris](https://www.servicenow.com/community/developer-blog/what-new-with-now-experience-in-paris/ba-p/2280833) | Names and history, the notes for chapter 1 |
| Developer blog | [UI Builder - New in Quebec](https://www.servicenow.com/community/developer-blog/ui-builder-new-in-quebec/ba-p/2289925) | Names and history, the notes for chapter 1 |
| Community forum | [Now Experience / Next Experience terminology](https://www.servicenow.com/community/now-platform-forum/now-experience-next-experience-terminology/m-p/1104040) | Names and history, the notes for chapter 1 |
| Community article | [Future of ServiceNow UI: Seismic and the Now Design System](https://www.servicenow.com/community/developer-articles/future-of-servicenow-ui-seismic-and-the-now-design-system/ta-p/2323669) | Names and history, the notes for chapter 1 |
| Community blog | [Platform Academy 10/21: Workspaces Through the Ages...](https://www.servicenow.com/community/servicenow-ai-platform-blog/platform-academy-10-21-workspaces-through-the-ages-and-why-now/ba-p/3419376) | Names and history, the notes for chapter 1 |
| Community article | [Now Experience Framework features and tools (App Engine, UI Builder...)](https://www.servicenow.com/community/now-platform-articles/now-experience-framework-features-and-tools-app-engine-ui/ta-p/2328459) | Names and history, the notes for chapter 1 |
| Community forum | [Legacy agent workspace EOS date](https://www.servicenow.com/community/itsm-forum/legacy-agent-workspace-eos-date/m-p/2588108) | Names and history, the notes for chapter 1 |
| Community | [cli-configuration-error-quot-snc-is-not-found-please-install-snc](https://www.servicenow.com/community/developer-forum/cli-configuration-error-quot-snc-is-not-found-please-install-snc/m-p/3101629) | `snc ui-component` and `now-cli` (chapter 12) |
| Community | [setting-up-command-line-interface-cli-for-custom-component-dev](https://www.servicenow.com/community/next-experience-articles/setting-up-command-line-interface-cli-for-custom-component-dev/ta-p/2361588) | `snc ui-component` and `now-cli` (chapter 12) |
| Community | [troubleshooting-servicenow-cli-errors](https://www.servicenow.com/community/next-experience-articles/troubleshooting-servicenow-cli-errors/ta-p/2464448) | `snc ui-component` and `now-cli` (chapter 12) |
| Community, not official | [how-to-fix-the-quot-acl-failed-for-databroker-quot-error-in-uib](https://www.servicenow.com/community/next-experience-articles/how-to-fix-the-quot-acl-failed-for-databroker-quot-error-in-uib/ta-p/2391976) | The data broker ACL (chapters 5 and 15) |

One more web link is in a chapter. Chapter 11 gives the Chrome Web Store address of a browser extension for Next Experience developers.

### Web sources of 2026-11-28

Two searches on 2026-11-28 covered the places that the first research left out. Search 1 read the ServiceNow Community, the official documentation, the ServiceNow Store and the developer site. Search 2 read the Horizon Design System site, Stack Overflow, blogs, gists and more Community threads. The notes are in `notes/web/unsearched-official-2026-11-28.md` and `notes/web/unsearched-community-2026-11-28.md`.

How to read the tables:

- **Who** gives the kind of writer. "ServiceNow employee" stands only where the page shows that badge. Names of forum users are not repeated here.
- **What it holds** is the text of the notes. It is a report from the page, not a tested fact.
- **Read again** says if we opened the page a second time in a browser tab before a fact went into a chapter. Search 1 came through a tool that returns a summary, so its key pages were read again. The result of that check is in `notes/web/recheck-official-2026-11-28.md`.
- **Cited** is computed. "Yes" means that a chapter holds the link of the page. A fact can also stand in a chapter with a tag and no link.
- Horizon, the Store, the developer site and the documentation carry the tag [DOC] in the chapters. Community posts, Stack Overflow, blogs and gists carry [COMM].

| Group | Tag in the chapters | Pages | Pages with their link in a chapter |
|---|---|---|---|
| Horizon Design System site | [DOC] | 7 | 7 |
| Official documentation | [DOC] | 17 | 15 |
| ServiceNow Store | [DOC] | 5 | 3 |
| ServiceNow developer site | [DOC] | 7 | 2 |
| ServiceNow Community | [COMM] | 49 | 35 |
| Stack Overflow | [COMM] | 6 | 5 |
| Blogs and other sites | [COMM] | 10 | 5 |
| GitHub gists | [COMM] | 1 | 0 |
| Total | | 102 | 72 |

#### Horizon Design System site ([DOC])

| Page | Date or release in the notes | Who | What it holds | Read again | Cited |
|---|---|---|---|---|---|
| [components](https://horizon.servicenow.com/workspace/components) | release "Brazil" | ServiceNow | 192 component pages with tag names in the URL; notes on components that are code-only, Store-delivered, or in maintenance | no; search 2 read it in a browser | Yes: chapters 7, 16 |
| [record-list](https://horizon.servicenow.com/workspace/components/record-list?release=brazil) | Brazil | ServiceNow | Preset and upgrade statements for the record list bundle | no; search 2 read it in a browser | Yes: chapters 8, 16 |
| [now-record-list-connected](https://horizon.servicenow.com/workspace/components/now-record-list-connected) | Brazil | ServiceNow | Old list is "maint only" since Zurich | no; search 2 read it in a browser | Yes: chapters 7, 16 |
| [app-shells](https://horizon.servicenow.com/workspace/app-shells) | Brazil | ServiceNow | Only three app shells are documented | no; search 2 read it in a browser | Yes: chapters 3, 9 |
| [page-templates](https://horizon.servicenow.com/workspace/page-templates) | Brazil | ServiceNow | 17 page templates with slugs and plugin notes | no; search 2 read it in a browser | Yes: chapter 8 |
| [modals](https://horizon.servicenow.com/workspace/modals) | Brazil | ServiceNow | 6 modal types | no; search 2 read it in a browser | Yes: chapter 7 |
| [record](https://horizon.servicenow.com/workspace/page-templates/record?release=brazil) | Brazil | ServiceNow | Record page template anatomy; Tabs replaced Record Tabs in Tokyo | no; search 2 read it in a browser | Yes: chapters 8, 16 |

#### Official documentation ([DOC])

| Page | Date or release in the notes | Who | What it holds | Read again | Cited |
|---|---|---|---|---|---|
| [Revert record page templates to the pre-17.x version](https://www.servicenow.com/docs/r/DDKNGuzcS_gt6P_P4KM3Dg/YkvMuX1we1SR0xmEeI2ttA) | Zurich, Governance, Risk and Compliance (2025-07-31) | ServiceNow | An official case of "the update adds a new variant; order decides which one runs". | yes | Yes: chapter 16 |
| [Default skipped rules](https://www.servicenow.com/docs/r/VbEA8DxUy61CFZ25mbYrcQ/sskyMsOh0mYORoR5l2T37A) | Yokohama | ServiceNow | The tables with shipped auto-retain rules. No `sys_ux_*` table is on the list. | yes | Yes: chapter 16 |
| [Next Experience Components release notes](https://www.servicenow.com/docs/r/release-notes/component-rn.html) | Brazil | ServiceNow | No removal, no deprecation. Time Series moves to another chart library with no change for existing charts. | yes | Yes: chapter 16 |
| [Combined UI Builder release notes, Australia to Brazil](https://www.servicenow.com/docs/r/delta-australia-brazil/brazil-australia-uibuilder-release-notes.html) | Brazil (2026-11-19) | ServiceNow | Section by section: Removed and Deprecations are empty for both families. | yes | Yes: chapter 16 |
| [Deprecation information for all Zurich features and products](https://www.servicenow.com/docs/r/u1slaAtcFiiXFQcd9RcR_A/jx_RJDfExtODMj9NAs7alA) (also at [this address](https://www.servicenow.com/docs/r/zurich/release-notes/rn-summary-deprecated-info.html), which the chapters use) | Zurich | ServiceNow | No UI Builder, Agent Workspace or Core UI entry. Lists the role removal in the AES portal template plugin, Legacy Studio, Legacy Application Manager. | yes | Yes: chapters 1, 16 |
| [Removed features and products in Zurich](https://www.servicenow.com/docs/r/u1slaAtcFiiXFQcd9RcR_A/dsX1aLjXpI1IQmCKfr9MNA) | Zurich | ServiceNow | A list of product names with removals; "Configurable Workspace" is one of the names. The fetch gave no detail. | no | No; in the notes only |
| [Customizing Service Operations Workspace for ITSM to align with your requirements](https://www.servicenow.com/docs/r/MlbQAgTiiiMOLOw9T36wJg/6jqrPteg6Tmu5i5fMbYtaw) | Zurich (2025-07-31) | ServiceNow | The official sentence that upgrades skip customized objects, on a UI Builder workspace page. | yes | Yes: chapter 16 |
| [Process the skipped records list](https://www.servicenow.com/docs/r/platform-administration/upgrade-center/uc-process-skipped-records.html) | Brazil (2026-09-10) | ServiceNow | The resolution choices and what each one sets. | yes | Yes: chapter 16 |
| [Resolve a missing page definition in UI Builder](https://www.servicenow.com/docs/r/ja-JP/application-development/ui-builder/resolve-missing-page-definition.html) | Brazil (2026-09-10) | ServiceNow | Already in chapter 17a (feature F-VAR-031). New here: the three causes the page lists. | no | No; in the notes only |
| [Customize a Workforce Optimization for ITSM page using the Next Experience UI Builder](https://www.servicenow.com/docs/r/MlbQAgTiiiMOLOw9T36wJg/NVBZu6hdeXQUAMXg3g6yhQ) (also at [this address](https://www.servicenow.com/docs/r/zurich/it-service-management/workforce-optimization-for-it-service-management/customize-wfo-itsm-page.html), which the chapters use) | Zurich (2025-07-31) | ServiceNow | An official sentence that a duplicated variant does not get later automatic updates. | yes | Yes: chapter 16 |
| [Combined Next Experience Components release notes, Washington DC to Zurich](https://www.servicenow.com/docs/r/zurich/delta-washingtondc-zurich/zurich-washingtondc-nextexperiencecomponents-release-notes.html) | Zurich | ServiceNow | The "Changed" lists for Xanadu and Yokohama: behaviour changes of shipped components. | yes | Yes: chapter 16 |
| [Deprecation information for all Australia features and products](https://www.servicenow.com/docs/r/8_SIK58xmFJIEc2bL5YTYg/YdCcOcW_CVaxjYsC633wbQ) (also at [this address](https://www.servicenow.com/docs/r/australia/release-notes/rn-summary-deprecated-info.html), which the chapters use) | Australia (served in German) | ServiceNow | UI11 and UI15 deprecated from Australia. "Dashboard Overview" template moved to legacy templates. | yes | Yes: chapters 1, 16 |
| [Combined UI Builder release notes, Washington DC to Zurich](https://www.servicenow.com/docs/r/zurich/delta-washingtondc-zurich/zurich-washingtondc-uibuilder-release-notes.html) | Zurich | ServiceNow | Section by section for Xanadu, Yokohama, Zurich. "Important upgrade information" is empty in all three. | yes | Yes: chapter 16 |
| [Configure Standard Record Page in Service Operations Workspace](https://www.servicenow.com/docs/r/Recj91eIo1YnsOabQjgskg/EFpmj67gLlgq6Hs6ajEY4Q) | Xanadu (2024-08-01) | ServiceNow | "Record SNC" is the route before version 4.0; no support for record page customization of the Incident page; a duplicate keeps a reference to the original controller. | yes | Yes: chapter 16 |
| [Review skipped records using related lists](https://www.servicenow.com/docs/r/yokohama/platform-administration/upgrade-center/uc-access-rl.html) | Yokohama | ServiceNow | All related lists, all 11 disposition values, the 5 priorities. | yes | Yes: chapter 16 |
| [Restore Recommended Actions on record page variants after upgrade](https://www.servicenow.com/docs/r/5M2H7PAkXUuakbtz~5Kfeg/WLur6tGpdJWZo7MTgg5BuQ) | Zurich, updated 2026-01-20 | ServiceNow | New static tabs do not reach customized variants | no | Yes: chapter 16 |
| [Resolve a missing page definition in UI Builder](https://www.servicenow.com/docs/r/zUlSbxoxKPAWFDGUdAoSCw/coV8qyhYGkYXhY_mdWHRdw) | Australia, updated 2026-03-12 | ServiceNow | Repair steps for an empty `sys_ux_screen.macroponent` | no | Yes: chapter 16 |

#### ServiceNow Store ([DOC])

| Page | Date or release in the notes | Who | What it holds | Read again | Cited |
|---|---|---|---|---|---|
| [Store listing "UI Builder"](https://store.servicenow.com/store/app/a7f8ef2e1be06a50a85b16db234bcba3) | 30.1.12; 2026-11-05 | ServiceNow | Scope, compatibility, 73 dependencies, release notes of the newest version. | yes | Yes: chapters 1, 16 |
| [Store listing "sn-uxf-formula-parser"](https://store.servicenow.com/store/app/5409236e1be06a50a85b16db234bcbd7) | 29.1.0 | ServiceNow | An internal dependency of UI Builder with its own public listing. | yes | Yes: chapter 16 |
| [Store listing "App Shell Utils"](https://store.servicenow.com/store/app/b115c0de87a7b254e95f40c5cebb35e4) | 29.2.0; 2026-09-10 | ServiceNow | A shared base for the app shells. | yes | No; in the notes only |
| [Store listing "Workspace App Shell"](https://store.servicenow.com/store/app/584baf2a1b246a50a85b16db234bcb43) | 29.2.0; 2026-06-16 | ServiceNow | Version, compatibility and one fix. | yes | No; in the notes only |
| [Store search for "App Shell"](https://store.servicenow.com/store/apps?q=App%20Shell) | no date in the notes | ServiceNow | Linked from a chapter. The page was read in a browser on 2026-11-28; it has no row in a notes table. | yes | Yes: chapter 1 |

#### ServiceNow developer site ([DOC])

| Page | Date or release in the notes | Who | What it holds | Read again | Cited |
|---|---|---|---|---|---|
| [Next Experience reference, navigation tree](https://developer.servicenow.com/dev.do#!/reference/next-experience/brazil/ui-framework/getting-started/introduction) | Brazil | ServiceNow | The reference has 82 pages in three parts: "UI Component Extension" (`cli/...`), "ui framework", and Next Experience Developer Tools. | no | No; in the notes only |
| [Frequently Asked Questions](https://developer.servicenow.com/dev.do#!/reference/next-experience/brazil/cli/faqs) | Brazil | ServiceNow | 19 questions on the `snc ui-component` tool. | no | No; in the notes only |
| [Next Experience Dev Tools Compatibility Matrix](https://developer.servicenow.com/dev.do#!/reference/next-experience/brazil/developer-tools/compatibility-matrix) | Brazil | ServiceNow | The oldest family that supports each feature of the developer tools. | yes | Yes: chapter 16 |
| [Configuring your component for UI Builder](https://developer.servicenow.com/dev.do#!/reference/next-experience/brazil/cli/ui-builder) | Brazil | ServiceNow | The `uiBuilder` block of `now-ui.json`. | yes | Yes: chapter 12 |
| [Guides index](https://developer.servicenow.com/dev.do#!/guides) | Brazil | ServiceNow | 20 guides. One is about our subject. | no | No; in the notes only |
| [Getting Started with Now Experience](https://developer.servicenow.com/dev.do#!/guides/brazil/now-platform/next-experience-guide/next-experience-guide-intro) | Brazil | ServiceNow | A three-page guide: introduction, CSS, HTML. | no | No; in the notes only |
| [Getting Started with Now Experience: CSS](https://developer.servicenow.com/dev.do#!/guides/brazil/now-platform/next-experience-guide/next-experience-css) | Brazil | ServiceNow | CSS naming rules for component authors. | no | No; in the notes only |

#### ServiceNow Community ([COMM])

| Page | Date or release in the notes | Who | What it holds | Read again | Cited |
|---|---|---|---|---|---|
| [Workspace change during upgrade](https://www.servicenow.com/community/next-experience-forum/workspace-change-during-upgrade/m-p/2950520) | 2024-06-02/03; none | Users, with a reply of a ServiceNow employee | The clearest employee statement on how upgrades treat a changed page. | yes | Yes: chapter 16 |
| [Missing resolve conflict for a sys_ux_macroponent skipped record](https://www.servicenow.com/community/upgrades-and-patching-forum/missing-resolve-conflict-for-a-sys-ux-macroponent-skipped-record/m-p/313937) | 2022-05-16; none | Forum users | A skipped `sys_ux_macroponent` record had no "Resolve Conflicts" option. No cause given. | no | Yes: chapter 16 |
| [After Zurich upgrade my UI builder page is not working](https://www.servicenow.com/community/app-engine-forum/after-zurich-upgrade-my-ui-builder-page-is-not-working-error-is/m-p/3455264) | 2025-12-23; Zurich | Forum users | Error after upgrade: macroponent refers to a `sys_ux_event` record "that no longer exists", though the row exists. No fix. | yes | Yes: chapters 4, 16 |
| [Migrating to New List Templates in UI Builder](https://www.servicenow.com/community/next-experience-blog/migrating-to-new-list-templates-in-ui-builder-access-the-latest/ba-p/3472306) | 2026-01-23; Zurich, UI Builder 28.2.73 | ServiceNow employee | How to move a workspace list page to the new List page template by adding a variant. | yes | Yes: chapter 16 |
| [Any impacts in upgrading UI Builder while in development?](https://www.servicenow.com/community/next-experience-forum/any-impacts-in-upgrading-ui-builder-while-in-development/m-p/3120918) | 2024-12-05 to 12-09; Washington DC named | Users, with a reply of a ServiceNow employee | Risk of a Store update during development. | yes | Yes: chapter 16 |
| [How are we supposed to work with configuration in Service Operation Workspace?](https://www.servicenow.com/community/service-operations-workspace/how-are-we-supposed-to-work-with-configuration-in-service/m-p/3281182) | 2025-06-04/05; none | Forum users | The cost of variants over time, from a customer. | no | Yes: chapter 16 |
| [What's new in Zurich: UI Builder](https://www.servicenow.com/community/servicenow-ai-platform-blog/what-s-new-in-zurich-ui-builder/ba-p/3413633) | 2025-10-27; Zurich | ServiceNow employee | Topic list only. No version detail. | no | No; in the notes only |
| [Best Practices for Migrating to Workspaces](https://www.servicenow.com/community/servicenow-ai-platform-blog/best-practices-for-migrating-to-workspaces/ba-p/3428991) | 2025-11-18; none | ServiceNow employee | Counts, cadence, migration phases. | no | No; in the notes only |
| [CMDB Workspace FAQ: How to Restore Missing Menu Bar or Icons](https://www.servicenow.com/community/cmdb-articles/cmdb-workspace-faq-how-to-restore-missing-menu-bar-or-icons/ta-p/3361492) | 2025-08-28; none | ServiceNow employee | Fix path after a workspace Store update. | yes | Yes: chapter 16 |
| [Common Issues seen in CMDB Workspace](https://www.servicenow.com/community/cmdb-articles/common-issues-found-in-cmdb-workspace/ta-p/3361481) | 2025-08-28; none | ServiceNow employee | The exact list filter for records skipped by a workspace Store update. | yes | Yes: chapter 16 |
| [What's New in Xanadu for UI Builder Store Release 2](https://www.servicenow.com/community/next-experience-articles/what-s-new-in-xanadu-for-ui-builder-store-release-2/ta-p/3123454) | 2024-12-09; Xanadu, 26.2.70 | ServiceNow employee | Version numbers and the "three versions per family" rule. | yes | Yes: chapters 1, 16 |
| [UI actions in workspace disappeared after upgrade from Washington DC to Yokohama](https://www.servicenow.com/community/csm-forum/ui-actions-in-workspace-disappeared-after-upgrade-from/m-p/3256363) | 2025-05-06 to 2026-06-22; WDC to Yokohama | Forum users | A new `sys_ux_form_action_layout` row hid custom actions. | yes | Yes: chapters 10, 16 |
| [Component json is missing in macroponent definition](https://www.servicenow.com/community/app-engine-forum/configurable-workspace-component-json-is-missing-in-macroponent/m-p/3388918) | 2025-09-23; none | Forum users | Low value. A modal that works in preview and not at run time. | no | No; in the notes only |
| [Platform Academy: UI Builder Ask the Experts](https://www.servicenow.com/community/servicenow-ai-platform-blog/platform-academy-ui-builder-ask-the-experts-your-top-questions/ba-p/3518577) | 2026-04-01; Zurich named | ServiceNow employee | Twelve questions and answers. The best employee text on variants and updates. | yes | Yes: chapters 1, 16 |
| [UI Builder Essentials: Troubleshooting Guide](https://www.servicenow.com/community/next-experience-blog/ui-builder-essentials-troubleshooting-guide/ba-p/3191130) | 2025-03-04; Xanadu, UI Builder 26.2.59 as reported | ServiceNow employee | Causes of "invalid or missing" event mappings; cache step; data broker ACL. | yes | No; in the notes only |
| [Processing Skipped records and capturing Upgrade Details in Update Sets](https://www.servicenow.com/community/upgrades-and-patching-articles/processing-skipped-records-and-capturing-upgrade-details-in/ta-p/3403302) | 2025-10-12 | Practitioner | How a skip decision travels in an update set. | no | No; in the notes only |
| [UX Add-on Mappings Duplicating into "Incorrect" Scope](https://www.servicenow.com/community/next-experience-forum/ux-add-on-mappings-duplicating-into-incorrect-scope-broken-new/m-p/2721695) | 2023-11-02; Tokyo P10, Utah P7a, Vancouver P2 | Forum users | A defect of "duplicate page" before Vancouver, with a manual fix. | yes | Yes: chapter 16 |
| [Data Resource Not Persisting After Save on Original Page Variant](https://www.servicenow.com/community/developer-forum/ui-builder-data-resource-not-persisting-after-save-and-refresh/m-p/3544001) | 2026-05-15; Zurich | Forum users | A new data resource does not stay on the shipped variant, and stays on a duplicate. No cause. | yes | Yes: chapter 16 |
| [UI Experience blank pages after UI Builder update](https://www.servicenow.com/community/next-experience-forum/ui-experience-blank-pages-after-ui-builder-update/m-p/3220698) | 2025-03-27; none | Forum users | After a UI Builder Store update, every experience showed "No URL and/or Screen". No fix. | yes | Yes: chapter 16 |
| ["Welcome Settings" page no longer visible in UI Builder after Yokohama](https://www.servicenow.com/community/service-operations-workspace/issue-after-upgrading-to-yokohama-quot-welcome-settings-quot/m-p/3405793) | 2025-10-15; Yokohama | Forum users | A page vanished from the UI Builder list after upgrade. No cause. | yes | Yes: chapter 16 |
| [UI builder not opening any workspaces after upgrade to Xanadu Patch 1](https://www.servicenow.com/community/app-engine-forum/ui-builder-not-opening-any-workspaces-after-upgrade-to-xenandu/m-p/3070413) | 2024-10-10 to 11-05; Xanadu Patch 1 | Forum users | Fix named: repair one toolkit app. | yes | Yes: chapter 16 |
| [UI Builder not working after upgrade](https://www.servicenow.com/community/developer-forum/ui-builder-not-working-after-upgrade/m-p/3267007) | 2025-05-18; Xanadu | Forum users | Editor hangs. Points to KB1588230 (not read; Now Support). | no | No; in the notes only |
| [UI Actions for one custom workspace have disappeared after upgrade to Xanadu](https://www.servicenow.com/community/developer-forum/ui-actions-for-one-custom-workspace-have-disappeared-after/m-p/3201718) | 2025-03-10 to 2026-01-22; WDC to Xanadu | Forum users | Same family of problem as C12. | yes | Yes: chapters 10, 16 |
| [SOW Change Record Overview Tab Loads Blank](https://www.servicenow.com/community/developer-forum/sow-change-record-overview-tab-loads-blank/m-p/3554740) | 2026-05-27 to 06-05; none | Forum users | "SNC record" variant no longer supported; "SRP Record" recommended. | yes | Yes: chapter 16 |
| [How to Preserve Customizations During Store App Upgrades](https://www.servicenow.com/community/servicenow-studio-forum/how-to-preserve-customizations-during-store-app-upgrades/m-p/3364441) | 2025-08-28; Yokohama docs linked | Forum users | Store app updates also make skipped records. | no | No; in the notes only |
| [Upgrading Service Operations Workspace](https://www.servicenow.com/community/service-operations-workspace/upgrading-service-operations-workspace/m-p/2999183) | 2024-07-25; none | Forum users | Advice only: list changes before the update, test after. | no | No; in the notes only |
| [What's new in Tokyo for UI Builder](https://www.servicenow.com/community/next-experience-articles/what-s-new-in-tokyo-for-ui-builder/ta-p/2331953) | 2022-08-08, updated 2022-12-08; Tokyo | ServiceNow employee | Layout colour marks; presets and controllers; preset event mappings. | yes | Yes: chapter 16 |
| [What's new for Next Experience in San Diego](https://www.servicenow.com/community/next-experience-articles/what-s-new-for-next-experience-in-san-diego/ta-p/2331933) | 2022-02-08, updated 2022-10-14; San Diego | ServiceNow employee | The release of the new layout system. | yes | Yes: chapter 16 |
| [New UI Builder features in Vancouver](https://www.servicenow.com/community/developer-blog/new-ui-builder-features-in-vancouver-make-it-easier-to-build-web/ba-p/2770852) | 2024-01-11; Vancouver | ServiceNow employee | Feature list. Nothing on upgrades. | yes | No; in the notes only |
| [Best approach to implement an OOB Workspace?](https://www.servicenow.com/community/next-experience-forum/best-approach-to-implement-an-oob-workspace/m-p/3256257) | 2025-05-06 to 05-09; none | Users, with a reply of a ServiceNow employee | Why a duplicate is called safe, and its one cost. | yes | Yes: chapter 16 |
| [I have four out of the box landing pages for SOW, why?](https://www.servicenow.com/community/next-experience-forum/i-have-four-out-of-the-box-landing-pages-for-sow-why/m-p/3265011) | 2025-04-17 to 05-15; Xanadu, Yokohama PDI | Forum users | Shipped landing variants and their order values. | yes | Yes: chapter 16 |
| [UI16 Deprecation and Service Operations Workspace Mandate](https://www.servicenow.com/community/developer-forum/ui16-deprecation-and-service-operations-workspace-mandate/m-p/3568701) | 2026-07-05; Australia, Brazil | Forum users | Leads to the UI11 and UI15 deprecation (confirmed in D12). | no | No; in the notes only |
| [Exploring Upgrade Center Skipped Record Rules](https://www.servicenow.com/community/upgrades-and-patching-articles/exploring-upgrade-center-skipped-record-rules/ta-p/2864060) | 2024-03-15, updated 2024-08-13; Vancouver, WDC | Practitioner | Rule tables and the four actions. | yes | Yes: chapter 16 |
| [Stop Reviewing Every Skipped Record Manually](https://www.servicenow.com/community/servicenow-ai-platform-blog/stop-reviewing-every-skipped-record-manually-how-automated-skip/ba-p/3525135) | 2026-04-14; Vancouver, Xanadu | ServiceNow employee | Automated Skip Resolution; limits of the actions. | yes | Yes: chapter 16 |
| [Created variants and pages disappear in UI builder](https://www.servicenow.com/community/incident-management-sow-forum/created-variants-and-pages-disappear-in-ui-builder/m-p/2889034) | 2024-04-05; none | Forum users | A URL pattern to open a variant by sys_id. | no | No; in the notes only |
| [Unable to display content CSM workspace](https://www.servicenow.com/community/csm-forum/unable-to-display-content-csm-workspace/m-p/3608714) | 2026-10-08; Australia | Forum users | A four-step check after an Australia upgrade, naming the UX tables to filter. | yes | Yes: chapter 16 |
| [What's new in Washington D.C. for UI Builder & Workspaces?](https://www.servicenow.com/community/next-experience-articles/what-s-new-in-washington-d-c-for-ui-builder-amp-workspaces/ta-p/2888211) | 2024-04-04; Washington DC | ServiceNow employee | Feature list; behaviour changes for workspace users. | yes | No; in the notes only |
| [What's New in Xanadu for UI Builder and Workspaces](https://www.servicenow.com/community/next-experience-articles/what-s-new-in-xanadu-for-ui-builder-and-workspaces/ta-p/3017665) | 2024-08-15; Xanadu | ServiceNow employee | Versions 25.2.6, 26.0.35, 26.1.66; responsive authoring is for new pages. | yes | Yes: chapters 1, 16 |
| [SDK 4.0.0](https://www.servicenow.com/community/servicenow-ide-sdk-and-fluent/sdk-4-0-0/ta-p/3371854) | 2025-09-05 | ServiceNow employee | Points to the GitHub release notes. Nothing on UX records. | no | No; in the notes only |
| [duplicate-variant-record-snc](https://www.servicenow.com/community/service-operations-workspace/duplicate-variant-record-snc/td-p/3036579) | 2024-09-05 | Thread with a post of a ServiceNow employee | "Record SNC" versus "SRP Record"; a variant of the record page is outside support scope | no | Yes: chapter 16 |
| [service-operations-workspace-showing-related-lists-as-separate](https://www.servicenow.com/community/next-experience-blog/service-operations-workspace-showing-related-lists-as-separate/ba-p/2879382) | 2024-03-27 | ServiceNow employee | Service Operations Workspace 4.0 replaced the record page; extension point for tabs | no | Yes: chapter 16 |
| [created-a-variant-of-a-sub-page-in-ui-builder-workspace-still](https://www.servicenow.com/community/developer-forum/created-a-variant-of-a-sub-page-in-ui-builder-workspace-still/m-p/3148357) | 2025-01-13 | Thread with a post of a ServiceNow employee | Same-named sub-pages under two record pages; easy to edit the wrong one | no | Yes: chapter 16 |
| [ui-builder-defect-notification](https://www.servicenow.com/community/developer-articles/ui-builder-defect-notification/ta-p/2742155) | 2023-11-23 | Practitioner | Vancouver: HTTP 500 in UI Builder from one system property; KB1541877 | no | Yes: chapter 16 |
| [ui-builder-component-error-quot-your-macroponent-is-referencing](https://www.servicenow.com/community/developer-forum/ui-builder-component-error-quot-your-macroponent-is-referencing/m-p/3431240) | 2025-11-19 | Forum users | Left-over `sys_ux_event` references after deleting events in the component builder | no | Yes: chapter 4 |
| [getting-blank-page-or-page-defination-fails-to-load-in-ui](https://www.servicenow.com/community/developer-forum/getting-blank-page-or-page-defination-fails-to-load-in-ui/td-p/2831470) | 2024-04-09 | Forum users | PRB1625935: portal shell needs a parent app; blank page about 2 loads in 10 | no | Yes: chapters 3, 16 |
| [ui-builder-page-corrupted-please-help-me-recover-it](https://www.servicenow.com/community/developer-forum/ui-builder-page-corrupted-please-help-me-recover-it/m-p/1863875) | 2022-03-10 to 2023-04-20 | Thread with a post of a ServiceNow employee | Recover a page from versions; emoji breaks the editor (KB0967338) | no | Yes: chapters 7, 16 |
| [ui-builder-page-disappears-after-adding-parent-macroponent](https://www.servicenow.com/community/developer-forum/ui-builder-page-disappears-after-adding-parent-macroponent/td-p/2941234) | 2024-05-23 to 2025-09-09 | Forum users | A route with a composition element id hides the page in UI Builder; two-route fix | no | Yes: chapter 3 |
| [custom-component-cli-deployment-failing-to-create-properties-in](https://www.servicenow.com/community/developer-forum/custom-component-cli-deployment-failing-to-create-properties-in/m-p/3535103) | 2026-04-30 | Forum users | Deploy "succeeds" but writes no `sys_ux_lib_component_prop` rows (cross-scope refusal) | no | Yes: chapter 12 |
| [dude-where-s-my-ui-builder-stuff](https://www.servicenow.com/community/next-experience-articles/dude-where-s-my-ui-builder-stuff/ta-p/2424730) | 2022-12-22 | ServiceNow employee | Concept-to-table map; comment: JSON fields are not searchable | no | No; in the notes only |

#### Stack Overflow ([COMM])

| Page | Date or release in the notes | Who | What it holds | Read again | Cited |
|---|---|---|---|---|---|
| [71658191](https://stackoverflow.com/questions/71658191) | 2022-03-29 | Forum users | `snc extension add --name ui-component`; plugin `sn_cli_metadata` | no; search 2 read it through the public site API | Yes: chapter 12 |
| [60667115](https://stackoverflow.com/questions/60667115) | 2020-03-13 | Forum users | A numeric vendor prefix gives an invalid custom element name | no; search 2 read it through the public site API | Yes: chapter 12 |
| [73289456](https://stackoverflow.com/questions/73289456) | 2022-08-09 | Forum users | Data visualization config held in state; mutation does not refresh | no; search 2 read it through the public site API | Yes: chapter 6 |
| [80003099](https://stackoverflow.com/questions/80003099) | 2026-09-14 | Forum users | Runtime DOM chain of a workspace list page | no; search 2 read it through the public site API | Yes: chapter 2 |
| [77053260](https://stackoverflow.com/questions/77053260) | 2023-09-06 | Forum users | Workspace client script: GlideAjax to a scoped script include failed | no; search 2 read it through the public site API | Yes: chapter 10 |
| [71690057](https://stackoverflow.com/questions/71690057) | 2022-03-31 | Forum users | `snc ui-component deploy`: "Could not find an active connection" | no; search 2 read it through the public site API | No; in the notes only |

#### Blogs and other sites ([COMM])

| Page | Date or release in the notes | Who | What it holds | Read again | Cited |
|---|---|---|---|---|---|
| [ui-builder-dock-for-servicenow-v1-0-17](https://myuibcorner.com/2026/02/12/ui-builder-dock-for-servicenow-v1-0-17/) | 2026-02-12 | Practitioner | `sys_cb_metadata` wrapper for builder components went away | no | Yes: chapters 4, 8, 12, 16 |
| [issue-modeless-dialog-container-is-disrupting-the-record-page-layout](https://myuibcorner.com/2026/04/30/issue-modeless-dialog-container-is-disrupting-the-record-page-layout/) | 2026-04-30 | Practitioner | Modeless dialog placeholder at page root breaks record page layout | no | Yes: chapter 7 |
| [controllers](https://myuibcorner.com/2026/04/23/controllers/) | 2026-04-23 | Practitioner | A custom controller built in UI Builder, part by part | no | No; in the notes only |
| [workspace-inspector](https://myuibcorner.com/2026/01/06/workspace-inspector/) | 2026-01-06 | Practitioner | Browser extension that reads experience records; source is public (not cloned) | no | No; in the notes only |
| [ui-builder-dock-for-servicenow](https://github.com/janmoser87/ui-builder-dock-for-servicenow) | 2026-01-06 | Practitioner | Browser extension that reads experience records; source is public (not cloned) | no | No; in the notes only |
| [the-tables-behind-ui-builder](https://reecepoulsen.hashnode.dev/the-tables-behind-ui-builder) | 2024-08-21 | Practitioner | List of 117 `sys_ux_*` tables "as of Washington DC" | no | Yes: chapter 3 |
| [how-to-create-a-custom-data-resource](https://reecepoulsen.hashnode.dev/how-to-create-a-custom-data-resource) | 2024-12-03 | Practitioner | Transform data broker fields, property JSON shape, ACL steps | no | No; in the notes only |
| [managing-objects-in-state](https://reecepoulsen.hashnode.dev/managing-objects-in-state) | 2024-09-05 | Practitioner | State objects must be copied, not mutated | no | Yes: chapter 6 |
| [2023-03-24-opening-modal-from-a-record-in-configurable-workspaces](https://jessems.com/posts/2023-03-24-opening-modal-from-a-record-in-configurable-workspaces/) | 2023-03-24 | Practitioner | Modal route recipe and two editor bugs | no | Yes: chapter 3 |
| [create-a-new-tab-on-your-workspace-record-page-4dil](https://dev.to/23thom/create-a-new-tab-on-your-workspace-record-page-4dil) | 2021-12-27 | Practitioner | Record page tab by a `sys_ux_app_route` row | no | No; in the notes only |

#### GitHub gists ([COMM])

| Page | Date or release in the notes | Who | What it holds | Read again | Cited |
|---|---|---|---|---|---|
| [0b79587929a77d1a6582b9b9785b75ab](https://gist.github.com/kunalkhatri/0b79587929a77d1a6582b9b9785b75ab) | not read in full | Forum users | Kanban board (`sn-vtb`) events through a `daActionMapping` property | no | No; in the notes only |

#### Now Support knowledge base articles (not read)

The pages of the Now Support knowledge base need a sign-in. We did not sign in and did not read them. The web notes hold their numbers, and for some a title or a search snippet. A chapter that names one of them says so.

| Article | Named in a chapter |
|---|---|
| KB0867184 | No; in the notes only |
| KB0967338 | Named in chapter 7 (1 mention) |
| KB1541877 | Named in chapter 16 (1 mention) |
| KB1588230 | Named in chapter 16 (1 mention) |
| KB2081518 | No; in the notes only |
| KB2092314 | No; in the notes only |
| KB2095471 | Named in chapter 16 (1 mention) |
| KB2723036 | Named in chapter 16 (1 mention) |

The developer site has more pages that we did not read: 78 of the 82 pages of the Next Experience reference, and the courses of the Learn section, which need a sign-in.

## D.7 npm packages and the Fluent SDK

The research fetched the packages from the npm registry with `npm pack --ignore-scripts`. One package came from a local cache, as the table says. It unpacked each one in its own empty folder and read it as text. It ran and installed nothing from these copies. Only the Fluent SDK copy is still in the project, in `sources/sdk/npm/`.

| Package | Version | What it was used for |
|---|---|---|
| `@servicenow/sdk` (Fluent SDK, tool name `now-sdk`) | 4.14.3 | The source of every [SDK] fact: the shipped documents and the bundled build code. Chapter 13 covers it. |
| `@servicenow/sdk-core` | 4.13.3 | A copy from a local cache. It was used only to check TypeScript types. It is one version behind. |
| `@servicenow/cli` (tool name `now-cli`) | 30.2.0, 24.0.1, 23.0.0 | The command set, the deploy step and the login change. Chapter 12 covers it. |
| `@servicenow/cli-glide` | 24.0.1, 23.0.0 | The REST client of the deploy: Table API, attachment API and application creator. |
| `@servicenow/generator-ui`, `@servicenow/generator-ui-component` | 24.0.1 | The project templates. |
| `@servicenow/cli-archetype`, `@servicenow/cli-component-archetype`, `@servicenow/cli-archetype-dev`, `@servicenow/cli-component-archetype-dev` | 24.0.1 | The build scripts and the webpack settings. |
| `@servicenow/webpack-glide-deploy-plugin`, `@servicenow/webpack-plugins-shared` | 24.0.1 | The deploy step of version 24. |
| `@servicenow/cli-metadata-transform` | 24.0.1 | It turns `now-ui.json` and the build output into table records. It holds the schema of `now-ui.json`. |
| `@servicenow/cli-utils`, `@servicenow/cli-uxframework-plugin` | 24.0.1 | Helper code of the tool. |
| `@servicenow/ui-core` | 24.1.1 | Registry facts only: the newest version and its date. The research did not unpack it. |

The examples repository `sdk-examples` uses SDK 4.12.0, so its examples are older than the SDK documents. The packages `@servicenow/sdk-cli`, `@servicenow/sdk-api`, `@servicenow/isomorphic-rollup` and `@servicenow/react-components` were not read. The package `@servicenow/sdk-core` 4.14.3 was not downloaded.

The `snc` tool itself is not an npm package. Version 1.1.3 was installed for the deploy tests of chapter 12. That was a test tool on our side, not a source that we read.

## D.8 Other hosts: what we searched and what we found

| Host | What we searched | Result |
|---|---|---|
| GitHub | Video links, repository search, code search (15 queries), two organisations, 13 authors | 12 + 26 clones. See D.1 to D.3. |
| GitLab | Project names and descriptions, more than 20 terms. No search of file contents. | 7 clones. See D.4. |
| ServiceNow Share | Keyword search in a browser | 27 downloads. See D.5. |
| npm registry | Packages named by the tools and the documents | 15 packages read. See D.7. |
| Bitbucket | The public repository search with 13 terms, 24 guessed workspace names, and web searches | Nothing relevant found. The public search answered "not found" for every call. One public repository appeared, a test tool by its name; we did not clone it. This does not prove that no repository exists. |
| SourceForge | The directory search for `servicenow` | 8 projects. By name they are database mirrors, test tools and a browser helper. None is a UI Builder or component project. None was cloned. |
| Codeberg | The repository search | Not searched. The site refused every search call. |
| Gitee | The repository search with 9 terms | Treat as not searched. Every call gave an empty list, also for a control term. |
| ServiceNow Store | 2026-11-28: two search pages and 4 listings, read in a browser with no sign-in. The Store needs JavaScript. | 5 pages. See D.6. The first research did not fetch the two Store links of one video description. |
| ServiceNow developer site (`developer.servicenow.com`), guides and component reference | 2026-11-28: the Guides index and the Next Experience reference, in a browser | 7 pages read. See D.6. The site is a single-page application, so a fetch tool cannot read it. The courses of the Learn section need a sign-in and were not read. |
| Horizon Design System site (`horizon.servicenow.com`) | 2026-11-28: the component, page template, modal and app shell pages for the release Brazil | Reachable in a browser with no sign-in. Only the fetch tool gets HTTP 403. 7 pages are in D.6; the search read 192 component pages by their list. |
| ServiceNow Community | First research: web search and links for single questions. 2026-11-28: two searches on upgrades, variants, Store updates and faults. | 49 more pages. See D.6. Still not a full search of the site. |
| Stack Overflow | 2026-11-28: 18 searches through the public Stack Exchange API. The site search page showed a CAPTCHA, which we did not solve. | 172 questions; 6 are about UI Builder or components. 6 are in D.6. The site has no tag for UI Builder. |
| Personal blogs | 2026-11-28: web search | 10 pages of five blogs. See D.6. |
| GitHub gists | 2026-11-28: one search limited to the gist site and one general search | 1 relevant gist. No gist with page JSON. |
| Reddit | 2026-11-28: tried | Could not be searched. The search tool refuses the site, and the browser tool blocks it. |
| Now Support knowledge base (`support.servicenow.com`) | Not searched | The article pages need a sign-in. Not read. Article numbers from other pages are in D.6. |

## D.9 Searched with no useful result

- **Bitbucket.** Searched as far as the site allows without a login. Nothing relevant found.
- **SourceForge.** Searched. 8 projects by name, none relevant.
- **Codeberg and Gitee.** The search did not work. Count them as not searched.
- **GitLab search terms with no hit.** `sys_ux`, `macroponent`, `now-experience`, `nowexperience` and `polaris servicenow` gave 0 projects. `now-cli`, `now-sdk`, `now-ui` and `ui-builder` gave projects of other products only.
- **Web search limited to one site.** The searches for GitLab and Bitbucket pages gave no page from those sites.
- **Wayback Machine.** It has no copy of the Cafeteria repository page.
- **Update sets linked from videos.** 40 transcripts say "update set". None gives a download link.
- **Share downloads with no UI Builder record.** Five of the 27 files: see the last rows of the table in D.5.
- **Two repositories with no ServiceNow records.** `ExperienceHub` holds guides only. `a-day-in-the-life-of-a-ux-engineer` is a sample for job candidates.

- **Reddit.** It could not be searched: the tools refuse the site.
- **Now Support articles and the courses of the developer site.** They need a sign-in. We did not sign in, so we did not read them.
- **Web searches of 2026-11-28 with no result.** No page names `sys_ux_lib_source_script` with a deprecation. No official page covers skipped records for `sys_ux_*` tables. No official end date for Agent Workspace was found. The notes list all such queries.

## D.10 Videos

[Appendix B](#appendix-b-video-index) lists all 562 videos with links. Its column "Cited" shows how often the chapters cite each video. The chapters cite 442 of the 562 videos.
