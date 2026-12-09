# [事件] MITRE ATT&CK Android 隐藏应用图标技术规范（2025-10 更新）：启动器图标抑制与 Android 10+ 限制机制

* **攻击类型**：MITRE ATT&CK 战术类别为 Defense Evasion（防御规避），父技术类别为 Hide Artifacts（隐藏制品）；通过抑制应用启动器图标隐藏存在痕迹并增加用户卸载难度。
* **活跃时间与地区**：规范创建于 2022-03-30，最后更新于 2025-10-24（v1.1）；适用平台以 Android 为主（亦含 iOS 相关实例，全球范围）。原文收录 22 个恶意软件家族案例，未披露具体发案数或涉案金额。
* **涉事软件与样本**：
  * 恶意家族（原文披露）：`BankBot/Spy Banker`、`Agent Smith`、`Android/AdDisplay.Ashas`、`BusyGasper`、`Cerberus`、`Desert Scorpion`、`DoubleAgent`、`Drinik`、`FakeSpy`、`FlexiSpy`、`FlixOnline`、`Ginp`、`Gustuff`、`Mandrake`、`Rotexy`、`S.O.V.A.`、`SimBad`、`SpyC23`、`Tiktok Pro`、`Twitoor`、`ViceLeaker`（含隐藏代码但分析版本未调用）及 iOS 端 `YiSpecter`（原文未披露包名、签名证书或样本哈希，无本地样本归档）。
  * 涉事机制与系统接口：`PackageManager.setComponentEnabledSetting()`（将 `LAUNCHER` Activity 设为 `COMPONENT_ENABLED_STATE_DISABLED`）、无 Launcher Activity 配置及 Android 10 合成活动（Synthesized Activity）机制。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：安装或首次启动后抑制图标

* **行为序列与强迫交互**：
  1. 恶意应用通过编程方式隐藏自身在应用启动器中的图标，该操作无需申请特殊权限（如 `BankBot/Spy Banker`、`Agent Smith`、`BusyGasper`、`DoubleAgent`、`Drinik`、`FlixOnline`、`S.O.V.A.`、`SimBad`、`SpyC23`、`Twitoor`），部分样本在安装或首次启动后即自动隐藏（如 `Cerberus`、`Ginp`、`Gustuff`、`Rotexy`、`Tiktok Pro`）。
  2. 部分家族具备条件化或跨组件隐藏行为：`FakeSpy` 在检测到模拟器环境时隐藏图标；`FlexiSpy` 除隐藏自身外还可隐藏 `SuperSU` 图标；`Android/AdDisplay.Ashas` 会依据 C2 响应创建快捷方式；iOS 端 `YiSpecter` 则滥用私有 API 从 SpringBoard 隐藏图标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Android 10+ 系统级限制与例外条件

* **行为序列与强迫交互**：
  1. 自 Android 10 起，系统引入了限制应用完全隐藏启动器图标的机制。仅当应用属于系统应用、未请求任何权限、本身不包含 Launcher Activity，或设备处于全托管/工作资料（Work Profile）模式时，其图标才可被完全隐藏。
  2. 对不满足上述条件的普通应用，系统会在启动器中展示一个“合成活动（Synthesized Activity）”图标；用户点击该图标后将直接跳转至系统设置中的对应应用详情页面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：后台隐蔽驻留与防御缓解

* **行为序列与强迫交互**：
  1. 缺乏桌面入口使普通用户难以察觉应用已安装并阻碍常规卸载，从而为后台服务或恶意功能的持续驻留提供掩护。
  2. 防御侧应推动系统升级至 Android 10 及以上版本、对用户开展“合成活动”图标识别宣教，并在应用审核与运行时监测中排查禁用自身 `LAUNCHER` 组件但仍维持后台或前台服务活跃的应用行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hide Artifacts: Suppress Application Icon, Sub-technique T1628.001 - MITRE ATT&CK](https://attack.mitre.org/techniques/T1628/001)
