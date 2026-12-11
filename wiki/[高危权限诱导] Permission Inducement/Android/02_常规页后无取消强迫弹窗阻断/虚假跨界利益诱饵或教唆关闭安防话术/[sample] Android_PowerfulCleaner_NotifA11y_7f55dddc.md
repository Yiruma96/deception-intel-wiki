# [sample] Android Powerful Cleaner Antivirus 仿谷歌证书与无障碍及通知监听双权劫持实样（SHA-256: 7f55dddc）

* **攻击类型**：高危权限诱导 · 伪装系统清理与杀毒工具（`Powerful Cleaner, Antivirus`），基于商业换皮模板植入无障碍全局操作与通知监听双高危劫持链路的 Android 恶意实样
* **活跃时间与地区**：首次捕获区间 `2025-2026`（来源：`MalwareBazaar_Live`）；单个在野样本静态逆向档案未披露独立发案国家/地区、感染量与涉案金额
* **涉事软件与样本**：
  * **伪装应用名与交付文件名**：桌面显示名 `Powerful Cleaner, Antivirus`（原始交付文件名 `7f55dddcfad05403f71580ec2e5acafdc8c9555e72f724eb1f9e37bf09b8cc0c.apk`，样本大小 `14,112,506` 字节）
  * **包名与恶意家族**：`com.pagnotto28.sellsourcecode.supercleaner`（保留商业源码模板 `sellsourcecode` 痕迹，`targetSdk=30`）；归类家族 `Cleaner-A11yNotif`
  * **签名证书**：伪造 `Google Inc.` 组织信息的自签证书（`Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View`）
  * **高危权限与组件**：Manifest 声明 `35` 项权限（原静态摘要记录 `32` 项核心权限），包含 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`；DEX 命中 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`notif_listener_jump`
  * **样本 SHA-256**：`7f55dddcfad05403f71580ec2e5acafdc8c9555e72f724eb1f9e37bf09b8cc0c`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Cleaner-A11yNotif_7f55dddcfad0_7f55dddcfad05403f71580ec2e5acafdc8c9555e72f724eb1f9e37bf09b8cc0c.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cleaner-A11yNotif_7f55dddcfad05403.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒清理杀毒工具伪装与系统状态诱导

* **行为序列与强迫交互**：
  1. 攻击者将恶意载荷打包进商业清理软件源码模板（`sellsourcecode.supercleaner`）并伪造 `O=Google Inc.` 签名证书，以 `Powerful Cleaner, Antivirus` 的系统清理与杀毒工具形象诱导用户下载安装。
  2. 应用启动后直接展示逼真的清理与杀毒仪表盘：顶部设 `Home`、`Clean up`、`Boost`、`Cool down`、`Pin`、`Game` 等快捷入口，中央以蓝色盾牌与星形图标显示内存与存储占用比例，下方排列 `Junk files`、`CPU Cooler`、`Phone boost`、`Antivirus`、`Power Saving`、`Game Booster` 六大实用功能入口，借日常维护需求消除受害者戒心。
* **真实诱骗原话 / 界面文案**：

> **【仿冒清理杀毒应用主界面展示文案】**
> * `"Powerful Cleaner, Antivir.."`（标题栏伪装应用名）
> * `"51 % Memory used / 6 % Storage used"`（“内存已用 51% / 存储已用 6%”——主界面仪表盘状态提示）
> * `"Junk files / CPU Cooler / Phone boost / Antivirus / Power Saving / Game Booster"`（“垃圾文件 / CPU 降温 / 手机加速 / 杀毒 / 省电 / 游戏加速”——诱骗功能入口）

![阶段 1 实景（本机实拍）：Powerful Cleaner, Antivirus 仿冒清理杀毒主界面，显示 51% 内存占用与 6% 存储占用及六项系统优化功能入口](../../../../assets/samples/android/7f55dddcfad0_emu_step1.png)

#### 阶段 2：防护横幅诱导与跳转双高危设置页

* **行为序列与强迫交互**：
  1. 当用户切换至 `Personal`（个人中心）页面或点击核心安全/清理功能时，应用顶部显示“已保护您的手机”的蓝色安全横幅，并在下方提供 `Settings` 入口。
  2. 应用内置 `notif_listener_jump` 跳转逻辑并配合 `BIND_ACCESSIBILITY_SERVICE` 引导路径，以“启用高级防护/自动清理权限”为借口将受害者导向系统「无障碍」与「通知使用权」授权界面，未获权前持续阻断或重弹引导。
* **真实诱骗原话 / 界面文案**：

> **【个人中心防护横幅与设置引导文案】**
> * `"Powerful Cleaner, Antivirus has protected your phone 1 day(s)"`（“Powerful Cleaner, Antivirus 已保护您的手机 1 天”——`Personal` 页面顶部蓝色盾牌横幅文案）
> * `"Settings"`（“设置”——横幅下方引导入口）

![阶段 2 实景（本机实拍）：Powerful Cleaner 个人中心界面，顶部蓝色横幅显示“Powerful Cleaner, Antivirus has protected your phone 1 day(s)”及下方 Settings 入口](../../../../assets/samples/android/7f55dddcfad0_emu_step2.png)

#### 阶段 3：强迫授予无障碍服务、通知监听与悬浮窗权限

* **行为序列与强迫交互**：
  1. 受害者在引导下于系统设置中开启 `Powerful Cleaner, Antivirus` 的无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）与通知监听通道。
  2. 应用同步持有 `SYSTEM_ALERT_WINDOW`（悬浮窗）、`WRITE_SETTINGS`（修改系统设置）、`PACKAGE_USAGE_STATS`（应用使用情况读取）、`QUERY_ALL_PACKAGES`（读取已安装应用列表）及 `REQUEST_INSTALL_PACKAGES`（请求安装应用包）权限，为全面监控用户前台应用与叠加诱导奠定条件。
* **真实诱骗原话 / 界面文案**：原文未披露系统授权框之外的独立阻断弹窗逐字文本。

#### 阶段 4：无障碍全局自动化操控与验证码/通知双通道收割

* **行为序列与强迫交互**：
  1. 获权后，木马利用 `a11y_window_content`、`a11y_find_by_id` 与 `a11y_find_by_text` 实时检索前台窗口控件树与文本，精准识别银行/支付应用及系统敏感设置页。
  2. 结合 `notif_listener_jump` 捕获的通知使用权通道，实时拦截并收割短信与系统通知中的一次性验证码；同时通过 `a11y_global_action` 自动执行系统全局返回或点击动作，操控系统设置页面并阻止用户撤销已授予的高危权限。
* **真实诱骗原话 / 界面文案**：原文未披露阶段 4 后台自动化操控与窃密阶段的具体界面文字。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 容器实证**：
  * 落盘 APK 实体大小 `14,112,506` 字节，无 BadPack 异常（`badpack=False`），内含 `1` 个未加商用壳的 `classes.dex`（`3,154,612` 字节，packer 检测为空）。
* **AndroidManifest 权限与伪造证书**：
  * Manifest 明文声明 `35` 项权限（原静态摘要统计 `32` 项权限），重点涵盖 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`。
  * 包名直接保留商业源码市场路径 `com.pagnotto28.sellsourcecode.supercleaner`，却在签名证书 Subject 中伪造 `Organization: Google Inc.` 与 `Locality: Mountain View` 等谷歌标识信息。
* **DEX 高危攻击原语命中**：
  * 静态字节明确检出 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content` 与 `notif_listener_jump`，印证其将无障碍服务控件检索/全局动作与通知监听跳转相结合的复合劫持能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于在野实样的独立逆向剖析档案，未附带新增外部网页报告；关联主事件档案见 `[[[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马]]`。
* **真实下载样本**：
  * **样本来源**：`MalwareBazaar_Live`（首次捕获 `2025-2026`）
  * **SHA-256**：`7f55dddcfad05403f71580ec2e5acafdc8c9555e72f724eb1f9e37bf09b8cc0c`
  * **本地样本总库归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Cleaner-A11yNotif_7f55dddcfad0_7f55dddcfad05403f71580ec2e5acafdc8c9555e72f724eb1f9e37bf09b8cc0c.zip`
  * **本地样本总库载荷路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cleaner-A11yNotif_7f55dddcfad05403.apk`
