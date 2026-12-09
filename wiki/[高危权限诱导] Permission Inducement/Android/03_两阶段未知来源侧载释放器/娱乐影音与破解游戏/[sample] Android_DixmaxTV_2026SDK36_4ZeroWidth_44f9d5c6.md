# [sample] Android 16 通用壳模板伪装「Dixmax Tv」仿 Google Play 更新页诱导开启 VPN 与允许安装未知应用案

* **攻击类型**：高危权限诱导 · Android 16（`targetSdk=36`）通用可升级投放外壳（无直接无障碍声明）、零宽字符名称混淆、仿冒 Google Play 更新页诱导 VPN 及未知来源安装拆盾
* **活跃时间与地区**：2026 年归档（`MalwareBazaar_2022_2026` 样本池） · 双语混合呈现（原生调试面板为中文文案，动态升级引导页为英文 Google Play 伪装界面） · 安装包体积 `8,775,325` 字节（外层 `classes.dex` 体积 `1,404,672` 字节，未加壳；核心二阶段母包加密藏于 `assets/f80at32d.zip`，体积 `8.33 MB`）
* **涉事软件与样本**：
  * **伪装应用名 / 包名 / 版本**：`D​i⁠‌‍x​m⁠⁠a‍⁠x ‌T‍‌⁠v`（表面渲染为 `Dixmax Tv`，版本号 `1.91.37.237`）/ `video.lotus19.ridenovel31`（实际主体代码为通用壳模板 `com.shell.template.app.ShellApplication`，`targetSdkVersion=36`）
  * **签名证书**：`Common Name: editor`
  * **恶意类别 / 模板**：`ShellTemplate-SDK36-2026`（可升级通用投放壳模板）
  * **内嵌 WebView 模板端点**：`https://appassets.shelltemplate.internal/upgrade-template/index.html`（本地资产映射，模板内容由加密载荷 `g2.e` 解密提供）；另含占位域 `https://cdn.example.io/app/update`
  * **声明系统高危权限（Manifest 实测标准系统权限 7 项，另有约 80 项随机自定义 `<permission>` 噪音共同构成初筛 85 项口径；零 `BIND_ACCESSIBILITY_SERVICE` 声明）**：`BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`DUMP` 等
  * **样本 SHA-256**：`44f9d5c684fb6f34465cd7593709a37cadb57aaf41430b0d043fa593e4faacab`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/ShellTemplate-SDK36-2026_44f9d5c684fb6f34.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒流媒体「Dixmax Tv」并嵌入 4 种零宽字符规避名称检索

* **行为序列与强迫交互**：
  1. 样本包名 `video.lotus19.ridenovel31` 与桌面名称 `Dixmax Tv` 均暗示影视/流媒体播放应用，但安装包内没有任何真实视频播放业务代码。
  2. 攻击者在 `res/values/strings.xml` 的 `app_name` 中密集嵌入 4 种不可见零宽字符（`U+200B`、`U+200C`、`U+200D`、`U+2060`）拼接为 `D​i⁠‌‍x​m⁠⁠a‍⁠x ‌T‍‌⁠v`，使系统桌面正常渲染为 `Dixmax Tv` 的同时，规避基于精确字符串匹配的包名与名称检索。
  3. 同时，Manifest 在 `video.lotus19.ridenovel31` 命名空间下堆砌数百个随机命名 Activity/Service 与近百个随机自定义 permission 作为静态噪音，核心逻辑则托管于 `com.shell.template.*` 通用壳模板中。
* **真实诱骗原话 / 界面文案**：

> **【桌面显示名称（`res/values/strings.xml` `app_name`，内嵌零宽字符）】**
> * `"D​i⁠‌‍x​m⁠⁠a‍⁠x ‌T‍‌⁠v"`（桌面视觉渲染为 `"Dixmax Tv"`）

#### 阶段 2：冷启动无界面路由分流——仿冒 Google Play「Update Available」页面诱导更新

* **行为序列与强迫交互**：
  1. 冷启动唯一 `LAUNCHER` 入口 `com.shell.template.app.LaunchRouterActivity` 后，应用不展示任何影视界面，直接在 `onCreate` 中启动协程 `d2.d` 进行无交互路由判定并随即调用 `finishAndRemoveTask()`。
  2. 当检测到存在母包更新配置时，路由直接切入 `com.shell.template.feature.upgrade.UpgradeActivity`，通过 WebView 加载 `https://appassets.shelltemplate.internal/upgrade-template/index.html`（模板由加密资产解出）。在真机/模拟器动态实采中，该页面高仿 **Google Play** 商店界面：顶部印有 Google Play 标志，标题显示 `"Update Available"`，下方展示 `Dixmax Tv` 图标与 `"Everyone"` 分级徽章，并以「Bug 修复与关键安全漏洞补丁（Critical security vulnerability patch）」为由要求用户点击紫色 `"Update"` 按钮（同时展示 `4.4` 伪造评分与 `"More info"` 按钮）。
  3. 若运行环境无母包配置，路由则进入原生中文「安装调试」面板 `com.shell.template.feature.debug.DebugInstallActivity`，提供「选择 APK / 安装所选 APK / 选择 Activity 启动 / 打开无障碍设置」四个按钮，允许主动点击跳转系统设置或跨包启动任意组件（无强迫循环）。
* **真实诱骗原话 / 界面文案**：

> **【动态实采 `UpgradeActivity` 仿 Google Play 升级诱导页（`44f9d5c684fb` 真机实采画面）】**
> * 顶部品牌与标题：`"Google Play"` / `"Update Available"`（“有可用更新”）
> * 副标题：`"To use this app, download the latest version."`（“要使用此应用，请下载最新版本。”）
> * 更新说明（What's new）：`"We are always making changes and improvements to this app. To make sure you do not miss a thing, just keep your Updates turned on."`（“我们一直在改进和完善此应用。为确保不错过任何内容，请保持开启更新。”）
> * 补丁列表：`• Bug fixes and performance improvements.` / `• Critical security vulnerability patch.`（“• 漏洞修复与性能提升。 / • 关键安全漏洞补丁。”）
> * 按钮：`"More info"` / `"Update"`（“更多信息” / “更新”）
>
> **【无母包配置分支 `DebugInstallActivity` 原生面板文案（`res/values/strings.xml`）】**
> * 标题与副标题：「安装调试」 / 「选择本地 APK，解析包信息后可直接安装、启动 Activity，或跳转系统无障碍设置。」
> * 提示文案：「在 Activity 列表中可一键启动或复制组件名。安装权限需在系统设置中授予本应用。」
> * 按钮：「选择 APK」 / 「安装所选 APK」 / 「选择 Activity 启动」 / 「打开无障碍设置」

#### 阶段 3：点击更新后连续触发 VPN 流量劫持授权与「允许安装未知应用」拆盾

* **行为序列与强迫交互**：
  1. 在真机运行实采的 `UpgradeActivity` 界面点击 `"Update"` 后，按钮变为 `"Updating"`，页面底部提示 `"Preparing update. Please follow the system prompt."`（准备更新，请按系统提示操作），随即拉起系统 VPN 授权框 `ConfirmDialog`。
  2. 系统 VPN 弹窗明确提示 `Dixmax Tv` 请求建立 VPN 连接以监控网络流量；用户点击 `"OK"` 放行后，应用紧接着调起 `Settings$ManageAppExternalSources`（系统「Install unknown apps」特殊访问设置页）或通过透明 `UnknownSourcesPermissionActivity` 引导开启 `"Allow from this source"`（允许来自此来源的应用安装）。
  3. 需要指出的是，本外壳样本本身在 `AndroidManifest.xml` 中**并未声明任何 `AccessibilityService` 或 `BIND_ACCESSIBILITY_SERVICE`**，但在 `DebugInstallActivity` 预留了直接跳转 `android.settings.ACCESSIBILITY_SETTINGS` 的按钮入口，核心二阶段母包与远端扩展载荷藏于加密容器 `assets/f80at32d.zip`。
* **真实诱骗原话 / 界面文案**：

> **【点击更新后的应用内提示与系统 VPN/未知来源安装引导（`44f9d5c684fb` 真机实采画面及 `strings.xml`）】**
> * 更新中状态提示：`"Preparing update. Please follow the system prompt."`（“正在准备更新。请遵循系统提示。”）
> * 系统 VPN 弹窗（`ConfirmDialog`）：`"Connection request"` — `"Dixmax Tv wants to set up a VPN connection that allows it to monitor network traffic. Only accept if you trust the source."`（“连接请求 — Dixmax Tv 想要设置一个 VPN 连接，使其可以监控网络流量。仅当您信任该来源时才接受。”）
> * 系统未知来源安装页提示（`Install unknown apps`）：`"Allow from this source"`（“允许来自此来源”）
> * 原生调试面板安装权限提示（`strings.xml`）：「请允许此应用安装未知来源应用」

![阶段 3 实景（本机实拍）：Dixmax Tv（ShellTemplate）真机运行全流程，顶行展示仿 Google Play「Update Available」页与系统 VPN「Connection request」弹窗，底行跳转系统「Install unknown apps」开启允许未知来源安装](../../../../assets/samples/android/44f9d5c684fb_utg_storyboard.png)

#### 阶段 4：释放自定义加密容器 `assets/f80at32d.zip` 二阶段母包（静态边界）

* **行为序列与强迫交互**：
  1. 在获得未知来源安装权限后，外壳通过 `PackageInstaller`（`z1.h.e(new p0(...))`）提交二阶段载荷安装，并通过 `UnknownSourcesPermissionActivity` 与 `LaunchRouterActivity` 衔接后续安装/启动路由。
  2. 样本包内携带 `8.33 MB` 的自定义加密文件 `assets/f80at32d.zip`（文件头十六进制魔数为 `53 56 4c 54 02 0c`，即 ASCII `"SVLT"`，非标准 ZIP 文件），需运行期由壳层模块 `g2.e` 解密后方能释放完整母包功能（二阶段母包内的具体窃密或无障碍诱导逻辑静态不可见）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **通用壳模板核心路由与权限控制代码锚点**：
  * **无界面冷启动分流**：`com.shell.template.app.LaunchRouterActivity#onCreate` 启动协程 `d2.d#d (case 1)`，依据母包配置校验 `(b0VarZ?.c?.d == a2.a.e)` 分别跳转 `UpgradeActivity` 或 `DebugInstallActivity` 并调用 `finishAndRemoveTask()`。
  * **仿更新 WebView 与模板资产**：`com.shell.template.feature.upgrade.UpgradeActivity` 加载本地映射 URL `https://appassets.shelltemplate.internal/upgrade-template/index.html`（另含静态占位字符串 `https://cdn.example.io/app/update`）；模板 HTML 由加密载荷 `g2.e` 在运行期解密供给。
  * **调试面板与未知来源安装器**：`com.shell.template.feature.debug.DebugInstallActivity#onCreate` 绑定 `c2.k#onClick`（`case 2` 调用 `z1.h.e(new p0(...))` 提交 `PackageInstaller` 安装；`case 4` 直接 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`）；`com.shell.template.platform.installer.UnknownSourcesPermissionActivity#c` 承接安装权限跳转。
* **字符混淆、冗余噪音与加密容器特征**：
  * `app_name` 混嵌 `U+200B`/`U+200C`/`U+200D`/`U+2060` 零宽字符；DEX 业务类均混淆为 `i`/`a`/`d0`/`f3` 等单双字符包名。
  * `AndroidManifest.xml` 中实际仅声明 7 项标准系统权限（含 `BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`DUMP`），其余约 80 项为随机生成的自定义 `<permission>` 噪音条目；DEX 中存在 `AccessibilityNodeInfo` 字符串引用但无任何 `AccessibilityService` 声明。
  * `assets/f80at32d.zip`（`8.33 MB`）采用自定义 `"SVLT"`（`53 56 4c 54 02 0c`）加密头封装二阶段载荷。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalwareBazaar` 在野实样静态逆向与真机实采分析）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar`（`MalwareBazaar_2022_2026` 样本池）
  * 样本 SHA-256：`44f9d5c684fb6f34465cd7593709a37cadb57aaf41430b0d043fa593e4faacab`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/ShellTemplate-SDK36-2026_44f9d5c684fb6f34.apk`
