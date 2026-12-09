# [sample] 良性对照：macOS 开源更新框架 Sparkle 透明更新弹窗与可跳过交互实证（ebdd1eee）

* **攻击类型**：良性防误报对照样本（非恶意攻击 · macOS 应用内软件更新框架 `Sparkle` 透明更新提示与显式跳过/延后选项，用于区分合法软件更新组件与假更新/假安装器诱骗）
* **活跃时间与地区**：开源项目持续公开发行（GitHub `sparkle-project/Sparkle`，本地解包样本 `Sparkle.framework` `2.10.1` / Build `2065`） · 跨地区广泛集成于 macOS 正规桌面软件，无恶意发案与受害感染指标
* **涉事软件与样本**：开源软件更新框架 `Sparkle`（品类 `software_updater_sdk`） · 开源仓库 `https://github.com/sparkle-project/Sparkle` · 解包核心组件 `cos-arm64_x86_64_Sparkle.framework_Versions_B_Updater.app_Contents_MacOS_Updater`（`339,728` B） · Bundle ID `org.sparkle-project.Sparkle` / `org.sparkle-project.Sparkle.Updater` · SHA-256 `ebdd1eee8154302a8f48c9e715458453cab54c423ed7e6eb23ed99e2e24341d6` · 样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-software_updater_sd_ebdd1eee8154302a.app_Contents_MacOS_Updater`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：透明展示宿主应用更新信息与版本变更说明（保留显式拒绝与延后入口）

* **行为序列与强迫交互**：
  1. 本样本为开源良性更新 SDK 对照样本（非恶意假更新诱骗）。当宿主应用触发版本检查并发现新版时，`Sparkle` 弹出标准 macOS 原生更新窗口，清晰标注宿主应用名称、当前版本号与目标版本号，并完整列出版本发布说明（Release Notes）。
  2. 窗口底部明确提供 `"Skip This Version"`（跳过此版本）与 `"Remind Me Later"`（稍后提醒）两个完全平等的退出/降级按钮，以及可选的自动下载复选框，不存在恶意假更新常见的无关闭按钮锁死、倒计时强制重启或伪造安全漏洞恐吓。
* **真实诱骗原话 / 界面文案**：

> **【官方真实更新提示窗口界面文案（英语，Sparkle Test App 原生示例界面）】**
> * `"A new version of Sparkle Test App is available! / Sparkle Test App 2.0 is now available—you have 1.5.1. Would you like to download it now?"`（直译：“有新版 Sparkle Test App 可用！/ Sparkle Test App 2.0 现已推出——您当前版本为 1.5.1。是否立即下载？”）
> * `"Automatically download and install updates in the future / Skip This Version / Remind Me Later / Install Update"`（直译：“今后自动下载并安装更新 / 跳过此版本 / 稍后提醒 / 安装更新”）

![阶段 1 实景（官方真实功能界面）：Sparkle 更新提示窗口，明确标注宿主应用版本（1.5.1 -> 2.0）与详细更新日志，底部同时提供 Skip This Version、Remind Me Later 与 Install Update 按钮，无强迫或恐吓元素](../../../assets/samples/macos/oss_official_sparkle-project__Sparkle.png)

#### 阶段 2：用户自主选择更新、跳过或延后（无后台强推或静默下载）

* **行为序列与强迫交互**：
  1. 仅当用户主动点击 `"Install Update"` 后，更新框架才由 `org.sparkle-project.Sparkle.Updater`（`Updater.app`）执行签名校验与更新包替换流程。
  2. 若用户点击 `"Skip This Version"` 或 `"Remind Me Later"`，更新提示立即关闭，宿主应用继续正常运行，不会反复重弹阻断用户工作。
* **真实诱骗原话 / 界面文案**：原文未记录本阶段额外弹窗原话（以阶段 1 所示原生按钮交互为准，无强制诱导话术）。

#### 阶段 3：按需衔接系统标准权限授权（无冷启动锁死或假系统框）

* **行为序列与强迫交互**：
  1. 在仅替换沙盒/应用目录内组件时遵循系统标准授权边界；若更新涉及系统目录或高危资源访问，仅按 macOS 原生规范触发系统授权流程，不伪造 `osascript` 密码框或全屏覆盖假系统隐私设置窗。
  2. `Updater.app` 虽设置 `LSUIElement = 1` 作为更新辅助组件运行于后台替换窗口期，但其 `CFBundleIdentifier` 明确声明为 `org.sparkle-project.Sparkle.Updater`，绝不冒充 `com.apple.*` 系统服务。

![阶段 3 实景（macOS 系统设置参照图）：macOS「隐私与安全性」TCC 权限面板标准样式示例（图中以「输入监听 Input Monitoring」面板中的 Karabiner-Core-Service 开关为例；正规组件遵循系统原生授权边界，绝不伪造系统设置或密码框）](../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

* **真实诱骗原话 / 界面文案**：原文未记录本阶段具体弹窗原话（本样本遵循 macOS 原生授权机制，无恶意话术）。

#### 阶段 4：完成更新或跳过退场（零持久化驻留与零防撤权）

* **行为序列与强迫交互**：
  1. 更新安装完毕后 `Updater.app` 退出并拉起更新后的宿主应用；若跳过或取消则不留后台常驻进程。
  2. 不存在篡改 TCC 数据库、静默投递二次载荷或通过跨窗点击阻止用户关闭更新的行为。
* **真实诱骗原话 / 界面文案**：原文未记录本阶段具体交互话术（本样本为良性对照，无窃密或防撤权行为）。

---

### 真实样本静态逆向与代码对抗特征

* **本地样本与 Bundle 元数据（已从解包 `Info.plist` 核验）**：
  * 核心可执文件：`cos-arm64_x86_64_Sparkle.framework_Versions_B_Updater.app_Contents_MacOS_Updater`（`339,728` B，SHA-256 `ebdd1eee8154302a8f48c9e715458453cab54c423ed7e6eb23ed99e2e24341d6`），通用二进制结构（`arm64` / `x86_64`）。
  * 框架与更新器声明：`Sparkle.framework` 的 `CFBundleIdentifier` 为 `org.sparkle-project.Sparkle`，`Updater.app` 的 `CFBundleIdentifier` 为 `org.sparkle-project.Sparkle.Updater`；版本号 `CFBundleShortVersionString` = `2.10.1`（`CFBundleVersion` = `2065`）；最低系统要求 `LSMinimumSystemVersion` = `12.0`。
  * 辅助属性标识：`Updater.app` 配置 `LSUIElement = 1`（用于更新替换期作为无 Dock 图标的短生命周期辅助更新进程），属于合法 SDK 更新器规范配置，并支持多达 36 种语言本地化包（含 `en`、`zh_CN`、`zh_HK`、`zh_TW` 等）。
* **与恶意假更新诱骗样本的关键区分特征**：① 签名与 Bundle ID 明确归属 `org.sparkle-project.Sparkle.Updater`，不仿冒 Apple/Adobe/Browser 进程；② 更新弹窗同时暴露具体版本差异、`Skip This Version` 与 `Remind Me Later` 退路；③ 无 `curl | bash` 载荷拉取、无伪造密码输入框窃取系统凭据。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 开源仓库**：
  * [sparkle-project/Sparkle 官方 GitHub 仓库](https://github.com/sparkle-project/Sparkle)
* **真实下载样本**：
  * SHA-256：`ebdd1eee8154302a8f48c9e715458453cab54c423ed7e6eb23ed99e2e24341d6`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-software_updater_sd_ebdd1eee8154302a.app_Contents_MacOS_Updater`
  * 原始样本路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_sparkle-project_Sparkle\cos-arm64_x86_64_Sparkle.framework_Versions_B_Updater.app_Contents_MacOS_Updater`
