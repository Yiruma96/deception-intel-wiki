# [事件] Android android.content.pm包管理与CallScreeningService来电筛选规范（2026-08更新）：隐藏桌面图标驻留与来电静默拦截链

* **攻击类型**：高危权限诱导 · 组件隐身驻留与通信拦截风险（动态禁用桌面启动器组件及滥用来电筛选能力）
* **活跃时间与地区**：2026-08（旧档案记录为 2026-08-28 更新；公开 API 规范页面未标注具体发案时间与地区） · 全球（Android 生态） · 原文为官方 API 参考文档，未披露感染量或涉案金额
* **涉事软件与样本**：Android `android.content.pm` 系统包管理接口（含 `PackageManager`、`PackageManager.ComponentEnabledSetting`、`LauncherApps`、`LauncherActivityInfo`、`PackageInstaller`、`InstallSourceInfo`、`ApplicationInfo`、`ActivityInfo`、`ServiceInfo`、`ProviderInfo`、`PermissionInfo`、`SigningInfo` 等）；关联风险机制涉及运行时隐藏应用入口与系统通信控制边界（注：旧档案中提及的 `CallScreeningService` 与 `InCallService` 属 `android.telecom` 体系，本次抓取的 `android.content.pm` 原文未包含其定义；无特定恶意样本包名、域名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用安装与高危权限/角色诱导

* **行为序列与强迫交互**：
  1. 攻击者分发经 `PackageInstaller` 机制侧载或伪装的恶意 Android 应用，安装来源信息记录于 `InstallSourceInfo`，应用组件与权限声明定义在 `AndroidManifest.xml` 中。
  2. 应用在安装后引导受害者授予无障碍、通知读取或来电管理等相关系统权限及默认角色，为后续隐身驻留与后台拦截建立前置条件（基于 `android.content.pm` 权限与组件架构及旧档案风险分析）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：调用组件启用状态接口隐藏桌面图标

* **行为序列与强迫交互**：
  1. 在获取关键权限或完成初始引导后，恶意应用利用 `android.content.pm` 提供的 `PackageManager` 及 `PackageManager.ComponentEnabledSetting` 组件状态控制机制，在运行时修改自身入口 `Activity` 组件的启用状态。
  2. 一旦桌面启动器（可通过 `LauncherApps`、`LauncherActivityInfo` 检索可启动组件）不再展示该应用图标，用户往往误以为应用安装失败或已被清理，从而降低主动卸载概率，使恶意组件在后台持续驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐蔽驻留后的通信阻断与状态维持

* **行为序列与强迫交互**：
  1. 应用借助后台组件（`ServiceInfo`、`ProviderInfo`）维持持久运行，并在具备相关权限或系统角色的情况下配合通信侧能力干扰外部核验。
  2. 结合旧档案梳理的高危滥用模式，部分恶意程序在隐藏入口后会静默拦截或静音风控回拨与预警来电，阻断受害者接收风险提示，延长诈骗或资金转移时间窗口（注：具体来电筛选接口不位于 `android.content.pm` 原文页面中）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：持久化残留与排查阻力

* **行为序列与强迫交互**：
  1. 由于桌面启动器快捷方式与可启动入口已被禁用，普通用户难以从主屏幕直接定位并卸载涉事应用，只能通过系统设置中的应用包管理列表核查 `PackageInfo` 与 `SigningInfo` 信息进行清理。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [android.content.pm | API reference - Android Developers](https://developer.android.com/reference/android/content/pm/package-summary)
