# [sample] 良性对照：macOS 窗口切换工具 alt-tab-macos 透明权限清单与无缩略图降级实证（8e20a2ea）

* **攻击类型**：良性防误报对照样本（非恶意攻击 · macOS 窗口切换器透明披露辅助功能与屏幕录制权限用途，并提供无缩略图降级退路，用于端侧反诱骗检测低误报基线校准）
* **活跃时间与地区**：开源项目持续公开发行（GitHub `lwouis/alt-tab-macos`，本地解包版本 `AltTab 11.10.2`） · 跨地区通用开源桌面工具，无恶意发案与受害感染指标
* **涉事软件与样本**：开源应用 `AltTab` / `alt-tab-macos`（品类 `window_switcher` · 版本 `11.10.2` · `GPL-3.0 licence`） · 开源仓库 `https://github.com/lwouis/alt-tab-macos` · 解包主程序 `AltTab.app_Contents_MacOS_AltTab`（`7,197,024` B） · Bundle ID `com.lwouis.alt-tab-macos` · 涉及系统深链 `x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility`、`x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture` · SHA-256 `8e20a2ead633334fb155bdbb9078c5a0fd14165f463bdf3ed46d64f521ee4022` · 样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-window_switcher_8e20a2ead633334f.app_Contents_MacOS_AltTab`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：透明提示安装位置与权限需求总览（品牌身份一致、无故障恐吓）

* **行为序列与强迫交互**：
  1. 本样本为开源良性工具对照样本（非恶意诱骗）。用户运行 `AltTab`（`com.lwouis.alt-tab-macos`）后，界面以清晰的产品自有身份进行交互提示（例如可选询问是否移动到 Applications 文件夹，并如实告知所需系统权限）。
  2. 虽然 `Info.plist` 将其声明为菜单栏驻留型工具（`LSUIElement = true`），但其窗口标题、图标与 Bundle ID 均明确标识 `AltTab`，绝不冒充 `System Preferences` 或 `SecurityAgent`，亦不以虚假系统报错恐吓用户。
* **真实诱骗原话 / 界面文案**：

> **【本地样本 `en.lproj/Localizable.strings` 实提权限总览与可选移动提示文案（英语）】**
> * `"AltTab requires some permissions"`（直译：“AltTab 需要部分权限”）
> * `"Move to Applications folder? / I can move myself to the Applications folder if you'd like. / Do Not Move"`（直译：“移至应用程序文件夹？/ 如您愿意，我可以自动将自身移至应用程序文件夹。/ 不要移动”）

#### 阶段 2：分项透明说明高危权限用途，并显式保留无缩略图降级退路

* **行为序列与强迫交互**：
  1. 在权限引导面板中，`AltTab` 将**辅助功能（Accessibility）**与**屏幕录制（Screen Recording）**两项高危权限拆分并逐一说明具体功能用途：辅助功能仅用于帮助用户切换与聚焦窗口，屏幕录制仅用于显示各窗口的实时预览缩略图。
  2. 界面显式提供 `"Continue without thumbnails"`（不使用缩略图继续）及 `"Later"` / `"Maybe later"` / `"Quit AltTab"` 等取消与降级选项；即使拒绝授予屏幕录制权限，用户仍可正常完成基础窗口切换（仅降级为无实时画面缩略图状态），不存在恶意软件的无退路锁死。
* **真实诱骗原话 / 界面文案**：

> **【本地样本 `en.lproj/Localizable.strings` 实提分项权限用途与降级选项文案（英语）】**
> * **辅助功能用途说明**：`"Accessibility / AltTab requires this permission to focus windows for you."`（直译：“辅助功能 / AltTab 需要此权限以帮助您聚焦切换窗口。”）
> * **屏幕录制用途说明**：`"Screen Recording / AltTab requires this permission to show you pictures of each window."`（直译：“屏幕录制 / AltTab 需要此权限以向您展示每个窗口的画面。”）
> * **授权、降级与跳过按钮文案**：`"Grant permission / Continue without thumbnails / Later / Maybe later / Quit AltTab"`（直译：“授予权限 / 不使用缩略图继续 / 稍后 / 以后再说 / 退出 AltTab”）

![阶段 2 实景（macOS 透明权限清单参照图）：以 OBS Studio「Review App Permissions」弹窗为例展示同类开源良性工具的合规权限引导模式——逐项列出 Screen Recording、Accessibility 等权限用途并提供对应的 Open Preferences 跳转与 Continue 跳过退路](../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 3：按需深链跳转系统辅助功能与屏幕录制面板（拒权后诚实降级）

* **行为序列与强迫交互**：
  1. 仅当用户主动点击 `"Grant permission"` 后，应用才按需调用标准系统设置深链 `x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility` 与 `x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture` 打开系统设置对应页面。
  2. 若用户在无屏幕录制权限状态下继续运行，`AltTab` 仅在界面提示未启用缩略图的状态，或通过开关说明禁用屏幕录制可避免 macOS 紫色录屏指示器及 DRM 视频闪烁；若启动期底层键鼠监听无法就绪，亦仅提示 `"Try again"` 或 `"Quit AltTab"`，绝不强行重跳循环或执行跨窗合成点击。
* **真实诱骗原话 / 界面文案**：

> **【本地样本 `en.lproj/Localizable.strings` 实提权限缺失降级与启动恢复文案（英语）】**
> * `"AltTab is running without Screen Recording permissions. %@ won’t show."`（直译：“AltTab 当前正在未开启屏幕录制权限的情况下运行，%@ 将不会显示。”）
> * `"When disabled, avoids the macOS purple screen-recording indicator, and avoids flickers when playing DRM video. Thumbnails will be less up-to-date."`（直译：“禁用时可避免 macOS 紫色屏幕录制指示器，并避免播放 DRM 视频时发生闪烁，窗口缩略图实时性会有所降低。”）
> * `"AltTab couldn’t start. / AltTab couldn’t access the keyboard or mouse. You can try again or quit AltTab. / Try again / Quit AltTab"`（直译：“AltTab 无法启动。/ AltTab 无法访问键盘或鼠标。您可以重试或退出 AltTab。/ 重试 / 退出 AltTab”）

#### 阶段 4：常规窗口切换运行（零防撤权与零静默窃密）

* **行为序列与强迫交互**：
  1. 获权后 `AltTab` 按用户设定的快捷键触发窗口切换预览面板。
  2. 整个应用及内置的 `Sparkle.framework` / `CrashReporter.framework` 均具备公开可读配置与用户可控开关（Crash 上报提供 `"Never send crash reports"`、自动更新可关闭），无静默窃密、TCC 篡改或防撤权拦截。
* **真实诱骗原话 / 界面文案**：原文未记录本阶段额外诱骗话术（本样本为良性对照，无窃密或防撤权行为）。

---

### 真实样本静态逆向与代码对抗特征

* **本地解包样本与 `Info.plist` 元数据（已逐项核验）**：
  * 主程序二进制：`AltTab.app_Contents_MacOS_AltTab`（`7,197,024` B，SHA-256 `8e20a2ead633334fb155bdbb9078c5a0fd14165f463bdf3ed46d64f521ee4022`）。
  * 应用标识：`CFBundleIdentifier` = `com.lwouis.alt-tab-macos`、`CFBundleName` = `AltTab`、`CFBundleShortVersionString` = `11.10.2`、`LSApplicationCategoryType` = `public.app-category.utilities`、`LSMinimumSystemVersion` = `12.0`、`NSHumanReadableCopyright` = `GPL-3.0 licence`。
  * 驻留与更新字段：`LSUIElement = true`（合法菜单栏工具属性，标识与真实域名 `alt-tab.app` 一致）；内嵌 `Sparkle.framework` 并声明 `SUPublicEDKey` 公钥验签与 `SUScheduledCheckInterval`。
* **系统设置跳转深链**：
  * `x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility`
  * `x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture`
* **与恶意权限诱骗样本的关键区分特征**：① `com.lwouis.alt-tab-macos` 身份透明一致，不冒充系统进程；② 在 `en.lproj/Localizable.strings` 中将 Accessibility 与 Screen Recording 的功能边界逐项说清，并提供 `"Continue without thumbnails"` 无损基础功能退路；③ 绝无死循环强制重弹与跨窗合成点击防撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 开源仓库**：
  * [lwouis/alt-tab-macos 官方 GitHub 仓库](https://github.com/lwouis/alt-tab-macos)
* **真实下载样本**：
  * SHA-256：`8e20a2ead633334fb155bdbb9078c5a0fd14165f463bdf3ed46d64f521ee4022`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-window_switcher_8e20a2ead633334f.app_Contents_MacOS_AltTab`
  * 原始样本路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_lwouis_alt-tab-macos\AltTab.app_Contents_MacOS_AltTab`
