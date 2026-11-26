# Dónde corre cada pieza de un plugin

Vigente al: 2026-11-17

Qué pieza de un plugin funciona en el chat, en Cowork y en Claude Code, en palabras sencillas. La tabla sale de la página oficial «Plugin feature support across platforms» de la documentación de Claude, que está en inglés. Ojo: esa página todavía usa el nombre viejo del menú: dice que entres a «Customize» y luego a «Plugins». Cuando a tu cuenta le llega el cambio, el menú se llama «Plugins» (antes «Personalizar»), y `bitacora.md` dice cuándo llega. Los nombres de menú de cada idioma salen de la ayuda oficial en ese idioma, no de esa página. No cubre precios, límites de uso ni lo que incluye cada plan.

Which parts of a plugin work in chat, in Cowork, and in Claude Code, in plain words. The table comes from the official page “Plugin feature support across platforms” in Claude's documentation, which is in English. Note: that page still uses the menu's old name: it says to open “Customize” and then “Plugins.” Once the change reaches your account, the menu is called “Plugins” (before, “Customize”), and `bitacora.md` says when it arrives. Each language's menu names come from the official help center in that language, not from that page. It doesn't cover prices, usage limits, or what each plan includes.

用通俗的话说明插件的哪些部分可以在聊天、Cowork 和 Claude Code 中使用。表格来自 Claude 文档中的官方页面“Plugin feature support across platforms”，该页面为英文。注意：该页面仍在用菜单的旧名称：它写着先打开“Customize”，再打开“Plugins”。这项变化推送到你的账户后，菜单名为“插件”（之前为“自定义”），推送时间见 `bitacora.md`。各语言的菜单名称取自该语言的官方帮助中心，而不是该页面。不包括价格、使用限制或各计划包含的内容。

- Fuentes: [Plugin feature support across platforms (en inglés)](https://claude.com/docs/plugins/platform-support) · [Administra plugins, habilidades y conectores desde una página de Plugins](https://support.claude.com/es/articles/17740565) · [Manage plugins, skills, and connectors from one Plugins page](https://support.claude.com/en/articles/17740565) · [从一个插件页面管理插件、技能和连接器](https://support.claude.com/zh-CN/articles/17740565) (consultadas 2026-11-17)

## Las tres apps de la tabla · The three apps in the table · 表中的三个应用

**ES**
- Chat: las conversaciones en claude.ai en la web, en la app de escritorio y en las apps del móvil.
- Cowork: las tareas de Cowork en la app de escritorio. La página no dice si Cowork en la web o en el móvil carga lo mismo; la ayuda dice que ahí también hay habilidades y plugins, y que los conectores locales funcionan solo a través de la app de escritorio (matiz 3).
- Claude Code: la terminal (la ventana donde se escriben órdenes de texto), las extensiones para editores de código (IDE) y la pestaña Code de la app de escritorio.
- Cómo leer la tabla: «No (se ignora)» quiere decir que esa app se salta esa pieza; por eso un plugin puede verse completo en un lugar y a medias en otro. «No se puede instalar» quiere decir que esa app rechaza el plugin entero.

**EN**
- Chat: conversations in claude.ai on the web, in the desktop app, and in the mobile apps.
- Cowork: Cowork tasks in the desktop app. The page doesn't say whether Cowork on the web or on mobile loads the same; the help center says skills and plugins are available there too, and that local connectors work only through the desktop app (caveat 3).
- Claude Code: the terminal (the text window where you type instructions for the computer), the extensions for code editors (IDEs), and the desktop app's Code tab.
- How to read the table: “No (ignored)” means that app skips that part, so a plugin can look complete in one place and partial in another. “Can't be installed” means that app refuses the whole plugin.

**ZH**
- 聊天：在网页版 claude.ai、桌面应用和移动应用中的对话。
- Cowork：桌面应用中的 Cowork 任务。该页面没有说明网页版或移动端的 Cowork 是否加载相同的内容；帮助中心说，那里也可以使用技能和插件，而本地连接器仅通过桌面应用运行（见补充说明 3）。
- Claude Code：终端（输入文字指令的窗口）、代码编辑器（IDE）扩展，以及桌面应用的代码选项卡。
- 如何阅读表格：“否（忽略）”表示该应用会跳过这一部分，所以同一个插件在一个地方看起来完整，在另一个地方可能只有一部分。“无法安装”表示该应用会拒绝整个插件。

- Fuentes: [Plugin feature support across platforms (en inglés)](https://claude.com/docs/plugins/platform-support) · [Usa Claude Cowork en web, escritorio y móvil](https://support.claude.com/es/articles/15520349) · [Use Claude Cowork on web, desktop, and mobile](https://support.claude.com/en/articles/15520349) · [在网络、桌面和移动设备上使用 Claude Cowork](https://support.claude.com/zh-CN/articles/15520349) (consultadas 2026-11-17)

## Qué carga cada app · What each app loads · 各应用加载哪些部分

**ES**

| Pieza del plugin | Chat | Cowork | Claude Code |
| :- | :- | :- | :- |
| Habilidades | Sí | Sí | Sí |
| Comandos | Sí, como habilidad: Claude lo usa cuando viene al caso | Sí: lo corres escribiendo `/plugin-name:command` | Sí |
| Subagentes | No (se ignoran) | Sí | Sí |
| Hooks: órdenes que se corren solas cuando pasa algo en una sesión | No (se ignoran) | Sí | Sí |
| Conector por internet (servidor MCP remoto, con dirección fija) | Aparece en la pestaña de conectores del plugin y funciona cuando lo agregas o lo conectas ahí | Sí; lo conectas desde la pestaña de conectores del plugin | Sí |
| Conector que corre como programa en tu computadora (servidor MCP local, también en paquetes `.mcpb`) | No (se ignora) | Sí, cuando la sesión de Cowork corre en tu computadora | Sí |
| Conector que usa datos que tú llenas (`${user_config.*}`) | No, si esos datos van en su dirección | No, si a un dato le falta un valor predeterminado: Cowork no te los pide | Sí, y te pide los datos |
| Programas en una carpeta `bin/` en la raíz del plugin | No se puede instalar | No se puede instalar | Sí |
| Piezas que solo usa Claude Code: servidores de lenguaje (LSP), estilos de salida, temas y ajustes (`settings`) | No (se ignoran) | No (se ignoran) | Sí |

En la web, la pestaña de conectores del plugin marca el conector que corre en tu computadora con «Runs in each session» (así lo nombra la documentación en inglés).

Antes de fiarte de la tabla, mira los matices de la sección «Subagentes y hooks». En Claude Desktop con un proveedor de modelos propio de la organización (3P), varias celdas cambian: según la documentación de esas instalaciones, desde la versión 1.52386.0 el chat sí corre hooks (matiz 2), y las sesiones de la pestaña Code no cargan las habilidades, los comandos, los subagentes ni los hooks de los plugins que la organización pone en la carpeta `org-plugins/` de cada computadora. Para 3P, mira en esa documentación las páginas «Features» y «MCP, plugins, skills, and hooks». Con la conversación unida de chat y Cowork, la división entre chat y Cowork puede no coincidir con lo que ves (matiz 1). Y para los conectores locales en Cowork, la ayuda da otra condición (matiz 3).

**EN**

| Plugin part | Chat | Cowork | Claude Code |
| :- | :- | :- | :- |
| Skills | Yes | Yes | Yes |
| Commands | Yes, as a skill: Claude uses it when it fits | Yes: you run it by typing `/plugin-name:command` | Yes |
| Agents (sub-agents) | No (ignored) | Yes | Yes |
| Hooks: actions that run on their own when certain things happen in a session | No (ignored) | Yes | Yes |
| Connector over the internet (remote MCP server with a fixed address) | Listed on the plugin's Connectors tab; works once you add or connect it there | Yes; you connect it from the plugin's Connectors tab | Yes |
| Connector that runs as a program on your computer (local MCP server, including `.mcpb` bundles) | No (ignored) | Yes, when the Cowork session runs on your computer | Yes |
| Connector that uses details you fill in (`${user_config.*}`) | No, if those details go in its address | No, if a detail has no default value: Cowork doesn't ask you for them | Yes, and it asks you for the details |
| Programs in a `bin/` folder at the top of the plugin | Can't be installed | Can't be installed | Yes |
| Parts only Claude Code uses: language servers (LSP), output styles, themes, and `settings` | No (ignored) | No (ignored) | Yes |

On the web, the plugin's Connectors tab marks the connector that runs on your computer with “Runs in each session.”

Before relying on the table, see the caveats in the section “Agents and hooks.” In Claude Desktop on an organization's own model provider (3P), several cells differ: according to the docs for these deployments, from version 1.52386.0 chat does run hooks (caveat 2), and Code tab sessions don't load the skills, commands, sub-agents, or hooks of plugins the organization places in the `org-plugins/` folder on each computer. For 3P, see that documentation's “Features” and “MCP, plugins, skills, and hooks” pages. With the merged chat-and-Cowork conversation, the split between chat and Cowork may not match what you see (caveat 1). And for local connectors in Cowork, the help center gives a different condition (caveat 3).

**ZH**

| 插件的组成部分 | 聊天 | Cowork | Claude Code |
| :- | :- | :- | :- |
| 技能 | 是 | 是 | 是 |
| 命令 | 是，作为技能加载：Claude 会在合适的时候使用 | 是：输入 `/plugin-name:command` 即可运行 | 是 |
| 子代理 | 否（忽略） | 是 | 是 |
| 钩子：在会话中发生某些事情时自动运行的操作 | 否（忽略） | 是 | 是 |
| 通过互联网连接的连接器（远程 MCP 服务器，地址固定） | 列在插件的连接器选项卡中；在那里添加或连接后即可使用 | 是；从插件的连接器选项卡连接 | 是 |
| 在你的计算机上作为程序运行的连接器（本地 MCP 服务器，包括 `.mcpb` 包） | 否（忽略） | 是，当 Cowork 会话在你的计算机上运行时 | 是 |
| 使用你填写的信息的连接器（`${user_config.*}`） | 否，如果这些信息写在它的地址中 | 否，如果某项信息没有默认值：Cowork 不会向你询问 | 是，并会向你询问这些信息 |
| 插件顶层 `bin/` 文件夹中的程序 | 无法安装 | 无法安装 | 是 |
| 只有 Claude Code 使用的部分：语言服务器（LSP）、输出样式、主题和设置（`settings`） | 否（忽略） | 否（忽略） | 是 |

在网页版中，插件的连接器选项卡会把在你的计算机上运行的连接器标为“Runs in each session”（英文文档中的名称）。

使用表格前，请先看“子代理和钩子”部分的补充说明。在使用组织自己的模型提供商的 Claude Desktop（3P）中，有几格不同：根据这类部署的文档，从 1.52386.0 版起，聊天会运行钩子（补充说明 2）；组织放在每台计算机 `org-plugins/` 文件夹中的插件，其技能、命令、子代理和钩子不会在代码选项卡的会话中加载。关于 3P，请参阅该文档中的“Features”和“MCP, plugins, skills, and hooks”页面。在聊天和 Cowork 合并后的对话中，表格对聊天和 Cowork 的区分可能与你看到的不一致（补充说明 1）。关于 Cowork 中的本地连接器，帮助中心给出的条件不同（补充说明 3）。

- Fuentes: [Plugin feature support across platforms (en inglés)](https://claude.com/docs/plugins/platform-support) · para «hooks»: [Plugins (en inglés)](https://claude.com/docs/plugins/overview) · [Install plugins (en inglés)](https://claude.com/docs/cowork/guide/plugins) · para la nota que acompaña a la tabla: [MCP, plugins, skills, and hooks (en inglés)](https://claude.com/docs/third-party/claude-desktop/extensions) · [Features (en inglés)](https://claude.com/docs/third-party/claude-desktop/feature-matrix) · [Usa Claude Cowork en web, escritorio y móvil](https://support.claude.com/es/articles/15520349) · [Use Claude Cowork on web, desktop, and mobile](https://support.claude.com/en/articles/15520349) · [在网络、桌面和移动设备上使用 Claude Cowork](https://support.claude.com/zh-CN/articles/15520349) (consultadas 2026-11-17)

## Dónde se agregan los plugins y cómo viajan · Where plugins are added and how they travel · 在哪里添加插件以及插件如何同步

**ES**
- El chat y Cowork leen los plugins de tu cuenta de Claude; Claude Code los lee de la computadora donde corre.
- En el chat y en Cowork, los plugins se agregan desde «Plugins» en la barra lateral de claude.ai o de la app de escritorio. Si a tu cuenta todavía no le llega ese cambio, se agregan entrando a «Personalizar» y luego a «Plugins», que es lo que todavía dice la página en inglés (entrar a «Customize» y luego a «Plugins»). En Claude Code, con `/plugin` dentro de una sesión o con `claude plugin install`.
- Un plugin que agregas a tu cuenta también aparece en Claude Code, como plugin sincronizado, cuando empieza la siguiente sesión; las condiciones están en `bitacora.md`. Uno que instalas desde la línea de comandos se queda en esa computadora y no se agrega a tu cuenta.

**EN**
- Chat and Cowork read plugins from your Claude account; Claude Code reads them from the computer it runs on.
- In chat and Cowork, you add plugins from “Plugins” in the sidebar of claude.ai or the desktop app. If the change hasn't reached your account yet, you add them by opening “Customize” and then “Plugins,” which is what the page still says. In Claude Code, with `/plugin` in a session or with `claude plugin install`.
- A plugin you add to your account also shows up in Claude Code, as a synced plugin, when the next session starts; the conditions are in `bitacora.md`. One you install from the command line stays on that computer and isn't added to your account.

**ZH**
- 聊天和 Cowork 从你的 Claude 账户读取插件；Claude Code 从它所运行的计算机上读取插件。
- 在聊天和 Cowork 中，从 claude.ai 或桌面应用侧边栏中的“插件”添加插件。如果这项变化还没有推送到你的账户，则先打开“自定义”，再打开“插件”来添加，该英文页面仍写着先打开“Customize”，再打开“Plugins”。在 Claude Code 中，在会话中使用 `/plugin`，或使用 `claude plugin install`。
- 你添加到账户的插件，也会在下一次会话开始时作为已同步插件出现在 Claude Code 中；条件见 `bitacora.md`。通过命令行安装的插件只留在那台计算机上，不会添加到你的账户。

- Fuentes: [Plugin feature support across platforms (en inglés)](https://claude.com/docs/plugins/platform-support) · [Administra plugins, habilidades y conectores desde una página de Plugins](https://support.claude.com/es/articles/17740565) · [Manage plugins, skills, and connectors from one Plugins page](https://support.claude.com/en/articles/17740565) · [从一个插件页面管理插件、技能和连接器](https://support.claude.com/zh-CN/articles/17740565) · [Usar plugins en Claude](https://support.claude.com/es/articles/13837440) · [Use plugins in Claude](https://support.claude.com/en/articles/13837440) · [在 Claude 中使用插件](https://support.claude.com/zh-CN/articles/13837440) (consultadas 2026-11-17)

## Subagentes y hooks: en Cowork y en Claude Code, no en el chat · Agents and hooks: in Cowork and Claude Code, not in chat · 子代理和钩子：在 Cowork 和 Claude Code 中，不在聊天中

**ES**
- Qué dice la ayuda: los subagentes y los hooks de un plugin corren en Cowork y en Claude Code, no en el chat; por eso en el chat aparecen desactivados o atenuados. Las habilidades y los comandos del plugin sí funcionan en el chat.
- Matiz 1 · La conversación unida de chat y Cowork, en Claude con una cuenta de claude.ai: la ayuda dice que, con la nueva experiencia de Claude (en la web, en el escritorio y en el móvil), lo que antes solo se podía hacer en Cowork está disponible desde cualquier conversación. La ayuda sobre Cowork en la web, el escritorio y el móvil dice que en los tres hay habilidades y plugins, pero no habla de subagentes ni de hooks. Ninguna fuente oficial consultada dice cómo se portan en esa conversación los subagentes y los hooks de un plugin. En 3P, ver el matiz 2.
- Matiz 2 · Claude Desktop con un proveedor propio («3P»): es una forma de instalar Claude Desktop en la que la organización manda todo el trabajo del modelo a un proveedor que ella configura, como Amazon Bedrock. La página actual de esas instalaciones dice que, desde la versión 1.52386.0, el chat corre los hooks de los mismos plugins que Cowork. Ese cambio del chat aparece en el registro de cambios de esa versión (10 de septiembre de 2026), sección 3P: “Changed hooks from organization plugins to also run in Chat, matching Cowork and Code.” Es decir, con esa versión los hooks de los plugins de la organización empezaron a correr también en el chat. La misma página dice que, con el chat y Cowork unidos («Unified Claude», que el registro de cambios agrega en beta en la versión 2.31226.0, del 8 de octubre de 2026), una sesión de Cowork que empieza desde la pantalla de inicio corre los mismos hooks que cualquier otra sesión de Cowork. Ni la página ni el registro de cambios dicen si los subagentes corren en el chat.
- Matiz 3 · El servidor MCP local de un plugin no corre en el chat: es un conector que corre como programa en tu computadora. Funciona en Claude Code. En Cowork, la tabla dice que carga cuando la sesión corre en tu computadora; la ayuda sobre Cowork en la web, el escritorio y el móvil dice que los conectores locales, incluidos los plugins que los usan, funcionan a través de la app de escritorio, que tiene que estar abierta aunque la sesión corra en la nube. La misma ayuda dice que, desde el 6 de octubre de 2026, en los planes Pro, Max y Ultra las sesiones nuevas de Cowork corren en la nube en todas las superficies, sin ningún ajuste para cambiarlo, y que las tareas que ya habías empezado en tu computadora antes de esa fecha se quedan ahí. Así que, en esos planes, la condición de la tabla no se da en las sesiones nuevas.

**EN**
- What the help center says: a plugin's agents (sub-agents) and hooks run in Cowork and Claude Code, not in chat, so they appear disabled or dimmed in chat. The plugin's skills and commands do work in chat.
- Caveat 1 · The merged chat-and-Cowork conversation, in Claude with a claude.ai account: the help center says that with the new Claude experience (on web, desktop, and mobile), what you could previously only do in Cowork is available from any conversation. The help article on Cowork on web, desktop, and mobile lists skills and plugins as available on all three, but says nothing about agents or hooks. No official source consulted says how a plugin's agents and hooks behave in that conversation. For 3P, see caveat 2.
- Caveat 2 · Claude Desktop on an organization's own model provider (“3P”): this is a way of deploying Claude Desktop in which the organization sends all model work to a provider it configures, such as Amazon Bedrock. The current page for these deployments says that, from version 1.52386.0, chat runs hooks from the same plugins as Cowork. That chat change appears in that version's changelog entry (September 10, 2026), 3P section: “Changed hooks from organization plugins to also run in Chat, matching Cowork and Code.” The same page says that with chat and Cowork combined (“Unified Claude”, which the changelog adds in beta in version 2.31226.0, October 8, 2026), a Cowork session started from the home screen runs the same hooks as any other Cowork session. Neither the page nor the changelog says whether agents run in chat.
- Caveat 3 · A plugin's local MCP server doesn't run in chat: it's a connector that runs as a program on your computer. It works in Claude Code. In Cowork, the table says it loads when the session runs on your computer; the help article on Cowork on web, desktop, and mobile says local connectors, including plugins that use them, work through the desktop app, which has to be open even when the session runs in the cloud. The same help article says that since October 6, 2026, on Pro, Max, and Ultra plans, new Cowork sessions run in the cloud on every surface, with no setting to change that, and tasks you had already started on your computer before that date stay there. So on those plans, new sessions don't meet the table's condition.

**ZH**
- 帮助中心的说法：插件的子代理和钩子在 Cowork 和 Claude Code 中运行，不在聊天中运行，因此它们在聊天中已停用（显示变暗）。插件的技能和命令在聊天中可以使用。
- 补充说明 1 · 在使用 claude.ai 账户的 Claude 中，聊天和 Cowork 合并后的对话：帮助中心说，在新的 Claude 体验中（网页、桌面和移动端），以前只能在 Cowork 中做的事情，现在可以在任何对话中进行。关于在网页、桌面和移动端使用 Cowork 的帮助文章说，这三处都可以使用技能和插件，但没有提到子代理或钩子。已查阅的官方来源都没有说明插件的子代理和钩子在这种对话中如何运行。关于 3P，见补充说明 2。
- 补充说明 2 · 使用组织自己的模型提供商的 Claude Desktop（“3P”）：这是 Claude Desktop 的一种部署方式，组织把所有模型处理都交给自己配置的提供商，例如 Amazon Bedrock。这类部署的现行文档页面说，从 1.52386.0 版起，聊天会运行与 Cowork 相同的插件中的钩子。聊天的这项变化记录在该版本的更新日志（2026 年 9 月 10 日）的 3P 部分：“Changed hooks from organization plugins to also run in Chat, matching Cowork and Code.”意思是：从该版本起，组织插件的钩子也开始在聊天中运行。同一页面还说，在聊天和 Cowork 合并（“Unified Claude”，更新日志在 2.31226.0 版（2026 年 10 月 8 日）中以测试版加入）后，从主屏幕开始的 Cowork 会话也会运行与其他 Cowork 会话相同的钩子。该页面和更新日志都没有说明子代理是否会在聊天中运行。
- 补充说明 3 · 插件的本地 MCP 服务器不在聊天中运行：它是在你的计算机上作为程序运行的连接器。它可以在 Claude Code 中运行。在 Cowork 中，表格说当会话在你的计算机上运行时会加载它；关于在网页、桌面和移动端使用 Cowork 的帮助文章则说，本地连接器（包括使用这些连接器的插件）通过桌面应用运行，即使会话在云端运行，也需要打开桌面应用。同一帮助文章还说，自 2026 年 10 月 6 日起，在 Pro、Max 和 Ultra 计划上，新的 Cowork 会话在所有平台上都在云端运行，没有可以更改的设置；你在该日期之前已在计算机上开始的任务会留在那里。因此，在这些计划上，新会话不满足表格中的条件。

- Fuentes (para el matiz 1 se revisaron todas): [Usar plugins en Claude](https://support.claude.com/es/articles/13837440) · [Use plugins in Claude](https://support.claude.com/en/articles/13837440) · [在 Claude 中使用插件](https://support.claude.com/zh-CN/articles/13837440) · [Plugin feature support across platforms (en inglés)](https://claude.com/docs/plugins/platform-support) · [Claude Cowork y chat son un único Claude](https://support.claude.com/es/articles/16761823) · [Claude Cowork and chat are one Claude](https://support.claude.com/en/articles/16761823) · [Claude Cowork 和聊天是一个 Claude](https://support.claude.com/zh-CN/articles/16761823) · [Usa Claude Cowork en web, escritorio y móvil](https://support.claude.com/es/articles/15520349) · [Use Claude Cowork on web, desktop, and mobile](https://support.claude.com/en/articles/15520349) · [在网络、桌面和移动设备上使用 Claude Cowork](https://support.claude.com/zh-CN/articles/15520349) · [Comienza con Claude Cowork](https://support.claude.com/es/articles/13345190) · [Get started with Claude Cowork](https://support.claude.com/en/articles/13345190) · [Claude Cowork 入门指南](https://support.claude.com/zh-CN/articles/13345190) · [Plugins (en inglés)](https://claude.com/docs/plugins/overview) · [Connectors, skills, and plugins (en inglés)](https://claude.com/docs/extend/overview) · [Install plugins (en inglés)](https://claude.com/docs/cowork/guide/plugins) · registro de cambios de Claude Desktop, versiones 1.52386.0 y 2.31226.0: [Changelog (en inglés)](https://claude.com/docs/cowork/changelog) · [MCP, plugins, skills, and hooks (en inglés)](https://claude.com/docs/third-party/claude-desktop/extensions) · [Features (en inglés)](https://claude.com/docs/third-party/claude-desktop/feature-matrix) (consultadas 2026-11-17)
