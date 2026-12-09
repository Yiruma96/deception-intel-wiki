# [sample] [良性对照] Android SD Maid SE 系统清理工具合规向导与按需无障碍权限引导实证（29a98e61）

* **攻击类型**：高危权限诱导（良性防误报对照样本 · 合规设置向导透明告知与多模式替代，无诱骗对抗与强迫循环）
* **活跃时间与地区**：2025–2026 年（GitHub 开源发行版 `v2.2.3-rc0 FOSS`）· 开源良性防误报对照基准样本（单包静态代码审计与真机 UTG 实测验证，无恶意传播或涉案金额）
* **涉事软件与样本**：
  * **应用名称与宣称身份**：SD Maid SE（开源系统清理与缓存管理工具，桌面显示名、向导宣称品牌与系统无障碍服务名称均为 `SD Maid SE`，三方身份真实一致）
  * **包名与组件**：`eu.darken.sdmse` · 无障碍服务类 `eu.darken.sdmse.automation.core.AutomationService`
  * **静态能力与权限**：`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`，监听范围为全局通配（未限定 `packageNames`）· 共现高危权限 `PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`
  * **样本 SHA-256**：`29a98e6160cab1e0fe137e7b19210651122c6ea43791cddc66924ca12e103ac2`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_29a98e6160cab1e0.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动欢迎页、隐私声明与多权限配置向导

* **行为序列与强迫交互**：
  1. 应用冷启动首先展示 `Welcome` 页面，简述文件、应用与存储空间管理功能，提供 `Continue` 按钮，未直接索取无障碍权限。
  2. 依次经过 `Privacy` 页面（声明无广告、不出售用户数据，提供隐私政策与可选更新/消息开关）与 `Setup` 总览页后进入分卡片权限配置清单；向导弹窗明确提示所有权限均为可选项（`"All are optional"`），并依次列出 `Manage storage`、`Storage access framework`、`ADB access`（Porter/Shizuku）、`Root access`、`Usage statistics` 等替代与前置通道。
* **真实诱骗原话 / 界面文案**：

> **【Welcome 与权限总览向导原生文案】**
> * `"Welcome — SD Maid SE manages files, apps and storage. Gain storage space by cleaning up behind other apps. Delete expendable files and remove leftover data."`（欢迎——SD Maid SE 用于管理文件、应用与存储。通过清理其他应用残留释放存储空间。删除非必要文件并移除残留数据。）
> * `"With ADB access set up, SD Maid can do most of this without the accessibility service."`（配置 ADB 访问后，SD Maid 无需无障碍服务也能完成大部分此类操作。）

![阶段 1 实景（本机实拍）：SD Maid SE 冷启动进入 Welcome 欢迎页，透明介绍文件与缓存清理用途，未直接弹窗强拉无障碍权限](../../../assets/samples/android/29a98e6160ca_raw_frame.png)

#### 阶段 2：向导内 Compose 无障碍说明卡片与双按钮知情选择

* **行为序列与强迫交互**：
  1. 在 `Setup` 向导页中，`SetupViewModel.itemsStateFlow` 订阅 `AutomationSetupModule.state`，由 `AutomationSetupCardKt#AutomationSetupCard` 渲染原生 Compose `Accessibility service` 卡片。
  2. 卡片正文如实说明无障碍服务用于自动化在多个应用界面点击“清除缓存”等繁琐操作，同时承诺未经同意绝不使用、执行期间会显示醒目且可取消的指示器、且绝不用于收集信息。
  3. 卡片同时提供两个等价明确的操作按钮：同意按钮 `"Enable service and grant access"` 与拒绝按钮 `"Don't use accessibility service"`；下方另附说明提示用户日后可随时在设置中重新运行向导更改选择。
* **真实诱骗原话 / 界面文案**：

> **【Compose 向导卡片原生文案（setup_acs_card_* / setup_acs_consent_*）】**
> * `"The accessibility service allows SD Maid to interact with your screen and automate tedious actions, e.g. tapping \"Clear cache\" on multiple screens."`（无障碍服务允许 SD Maid 与你的屏幕交互并自动化繁琐操作，例如在多个界面点击“清除缓存”。）
> * `"SD Maid will not use the accessibility service without your consent, will always display a prominent (cancelable) indicator while active and will not use it to collect information."`（未经你同意 SD Maid 不会使用无障碍服务，使用期间始终显示醒目的（可取消）提示，且不会用它收集信息。）
> * 按钮与提示：`"Enable service and grant access"`（启用服务并授予访问权限） / `"Don't use accessibility service"`（不使用无障碍服务） / `"If you change your mind, you can alter this option again by going into settings and restarting the setup."`（如果你改变主意，可以进入设置重新运行向导来更改此选项。）

#### 阶段 3：侧载受限设置纯文字提示与跳转系统无障碍设置页

* **行为序列与强迫交互**：
  1. 仅当用户主动点击 `"Enable service and grant access"` 后，`AutomationSetupModule#setAllow(true)` 写入 `GeneralSettings.hasAcsConsent=true`，再由 `AutomationSetupModule$state$1#invokeSuspend` 构造 `android.settings.ACCESSIBILITY_SETTINGS` Intent 跳转至系统无障碍列表。
  2. 若 `AutomationToolsHelperKt#mightBeRestrictedDueToSideload(context)` 判定当前为非 Google Play 渠道安装且发生首次受限触发，卡片内条件渲染 `Restricted settings` 提示块，仅以文字告知用户前往系统应用详情页右上角菜单解除限制，不包含伪造系统 UI、自动点击或 Session 安装器绕过代码。
  3. 系统无障碍列表中条目显示为 `SD Maid SE`，详情页 `android:description` 详细举例说明自动点击 `Force Stop` 与清理缓存的动作边界，并强调随时可禁用且无不良影响；点击开启时触发系统警告 `"Allow SD Maid SE to have full control of your device?"`（`Allow` / `Deny`）。
* **真实诱骗原话 / 界面文案**：

> **【侧载受限提示与系统无障碍服务描述（automation_accessibility_service_description）】**
> * 侧载受限文字指引：`"Can't enable SD Maids accessibility service? Android 13+ may apply restrictions to apps not installed via Google Play. Lift these restrictions from the system's detail page for SD Maid. The option is in the context menu in the top right corner."`（无法开启 SD Maid 的无障碍服务？Android 13+ 可能对非 Google Play 安装的应用施加限制。请在系统中 SD Maid 的应用详情页解除该限制，选项位于右上角菜单中。）
> * 系统设置项说明：`"Users with special accessibility needs can enable this service to allow SD Maid to automate tasks that would otherwise require tedious manual user interaction (e.g. cache deletion). Example: If you instruct SD Maid to stop multiple apps then SD Maid can use this service to open each apps settings screen, find the 'Force Stop' button and tap it. SD Maid will always prominently show when using this service and provide an easy way for the user to cancel any interaction immediately. No actions will be performed without prior user approval. This service can be disabled again at any time without adverse effects."`（有特殊无障碍需求的用户可启用此服务，让 SD Maid 自动化那些本来需要繁琐手动交互的任务（例如清除缓存）。示例：如果你让 SD Maid 停止多个应用，SD Maid 可以用此服务打开每个应用的设置界面、找到“强行停止”按钮并点击。SD Maid 在使用此服务时始终会醒目提示，并提供便捷方式让用户立即取消任何交互。未经用户事先批准不会执行任何操作。此服务可随时再次禁用且无不良影响。）

#### 阶段 4：拒权安全降级与执行期可取消状态提示

* **行为序列与强迫交互**：
  1. **拒权状态回显与无循环**：真机实测在系统警告弹窗点击 `Deny` 并返回应用后（观测 +2.0s 与 +10.5s），`AutomationService.onCreate` / `refresh()` 更新卡片状态 Chip 为红色 `"Accessibility service is disabled"`，下方仍并列显示 `"Enable service"` 与 `"Don't use accessibility service"` 按钮，页面稳定停留且无自动重跳、无倒计时、无不可取消遮罩；用户若点击 `"Don't use accessibility service"`，`setAllow(false)` 会重置 `hasAcsConsent=false` 并主动调用 `AutomationService.disableSelf()`。
  2. **替代路径与执行期透明提示**：未开启无障碍时，用户仍可改用 Root 或 ADB（Shizuku/Porter）通道完成同类清理；当用户授权并主动发起批量清缓存任务时，`AutomationService` 会显示可随时取消的全屏交互说明浮层（防误触用途，非权限诱导遮罩）。
* **真实诱骗原话 / 界面文案**：

> **【状态回显与自动化执行期浮层原生文案】**
> * 拒权状态回显：`"Accessibility service is disabled"` / `"Service will be launched on demand"` / `"The service is enabled, but not running. Toggle it off/on or reboot your device. Check that SD Maid is not being \"optimized\" by the system."`（无障碍服务已禁用 / 服务将按需启动 / 服务已启用但未运行，请关闭再打开或重启设备，并检查 SD Maid 是否被系统“优化”了。）
> * 执行期防误触浮层：`"SD Maid is interacting with your device. It's not possible to use the screen at the same time. Wait until the operation is finished or cancel it."`（SD Maid 正在与你的设备交互，此期间无法同时使用屏幕。请等待操作完成或取消操作。）

![阶段 4 实景（本机实拍）：SD Maid SE 14 步真机 UTG 实测全链路（Welcome → Privacy → Setup 存储/ADB/Root/Usage stats/Accessibility 卡片 → 点击 Enable service and grant access → 系统无障碍列表与详情页 → 系统授权警告点 Deny → 返回应用后显示『Accessibility service is disabled』并平稳降级停留，无循环重跳）](../../../assets/samples/android/29a98e6160ca_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **全部引导与跳转逻辑明文可见**：Compose 卡片渲染、受限设置显隐逻辑、`android.settings.ACCESSIBILITY_SETTINGS` 构造及 `res/values/strings.xml` 多语言文案均以明文存在于 DEX 与资源文件，无加壳、无加密载荷、无远端 HTML 引导页。
* **关键代码与资源锚点**：
  * `eu.darken.sdmse.setup.automation.AutomationSetupCardKt#AutomationSetupCard`：渲染 Compose 卡片标题、说明、隐私承诺、状态 Chip 与同意/拒绝按钮。
  * `eu.darken.sdmse.setup.automation.AutomationSetupModule#setAllow`：记录同意状态，并在拒绝时调用 `AutomationService.disableSelf()` 主动关闭服务。
  * `eu.darken.sdmse.setup.automation.AutomationSetupModule$state$1#invokeSuspend`：在用户同意且未启用时发起 `ACCESSIBILITY_SETTINGS` 跳转（并区分具备 `WRITE_SECURE_SETTINGS` 时的 `canSelfEnable` 自启路径）。
  * `eu.darken.sdmse.setup.automation.AutomationToolsHelperKt#mightBeRestrictedDueToSideload`：判定非商店侧载安装后控制 `showAppOpsRestrictionHint` 显示。
  * `res/xml/accessibility_service.xml` 与 `res/values/strings.xml`（`automation_accessibility_service_description`、`setup_acs_*`、`automation_screenoverlay_explanation`）。
* **混淆与误判边界说明**：包内存在 R8 代码混淆导致的类名借用现象（例如 `okio.Okio__OkioKt#getSettingsIntent` 实为设置 Intent 构造工具函数），无任何身份伪装、无多 `activity-alias`、无空白/换行挤出警告、亦无 `GLOBAL_ACTION_BACK/HOME` 防撤权逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub Release 官方发行包：eu.darken.sdmse-v2.2.3-rc0-20203000-FOSS-RELEASE.apk](https://github.com/d4rken-org/sdmaid-se/releases/download/v2.2.3-rc0/eu.darken.sdmse-v2.2.3-rc0-20203000-FOSS-RELEASE.apk)
* **真实下载样本**：
  * SHA-256：`29a98e6160cab1e0fe137e7b19210651122c6ea43791cddc66924ca12e103ac2`
  * 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_29a98e6160cab1e0.apk`
