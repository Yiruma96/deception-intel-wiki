# [事件] Apple Platform Security《Terminal and script protections》（2026年8月）披露官方三条件反ClickFix终端粘贴警示与脚本阻断机制

* **攻击类型**：高危权限与命令执行诱导防御机制（反 ClickFix 终端粘贴社工、剪贴板命令树阻断及 `AppleScript` / `JXA` 脚本拦截）
* **活跃时间与地区**：Apple 官方文档发布于 2026 年 8 月 3 日，对应适用系统为 `macOS 26.4` 及以上版本，覆盖全球 macOS 终端；本条目基于官方平台安全架构说明与端侧诱骗对抗映射，原文未披露具体在野受害者数量、发案数或涉案金额
* **涉事软件与样本**：受保护系统组件与原生应用包括 `Terminal.app`、第三方终端模拟器、`XProtect`、`OpenScripting` 框架、`Finder` 恶意软件保护覆写机制及 `Apple Safe Browsing Service`；检测与触发关联应用包括主流 Web 浏览器、`Messages`、`Mail`、`Preview`、常见第三方即时通讯软件及开发者工具链（如 `Xcode` 及常见第三方 IDE）；高危载荷形态涉及剪贴板恶意终端命令（如结合外部网络拉取或脚本执行链）与 `AppleScript` / `JavaScript for Automation (JXA)` 恶意脚本；无独立公开 SHA-256/MD5 样本哈希或本地实样归档

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工诱骗复制恶意命令行或下载脚本

* **行为序列与强迫交互**：
  1. 本条目依据 Apple 官方《Apple Platform Security — Terminal and script protections》（2026 年 8 月 3 日发布），阐述 macOS 系统层对抗社会工程学命令诱导的原生防线，原文未收录独立真实受害者案件或特定在野话术样本。
  2. Apple 在文档开篇指出，随着 macOS 传统反恶意软件防线持续强化，威胁行为者越来越多地转向社会工程学手段——诱导用户手动将恶意命令复制并粘贴到终端执行，或诱骗用户下载并运行恶意脚本（业界通常称为 ClickFix 或假安装指南类攻击）。
  3. 典型诱骗源涵盖用户日常接触的外部信息与浏览入口，包括主流 Web 浏览器、`Messages`、`Mail`、`Preview` 以及常见第三方即时通讯软件；既有旧档案分析亦指出，常见诱导载体包括伪装人机验证页、快速安装教程或聊天窗口发送的 `curl` / `osascript` 等命令串。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：粘贴入 `Terminal.app` 触发官方三条件警示及宽限期边界

* **行为序列与强迫交互**：
  1. 在运行 `macOS 26.4` 及以上版本的设备上，当用户将外部应用中的文本粘贴至 `Terminal.app` 时，系统启用「终端粘贴保护（Terminal paste protection）」，该提示与剪贴板具体文本内容无关（regardless of the contents of the paste being copied）。
  2. 官方首次明确该安全警示对话框仅在以下**三项条件同时满足**时才会触发：
     - 用户超过 **30 天**未打开过 `Terminal.app`；
     - 系统上未检测到常见开发者工具链（如 `Xcode` 及其他常见第三方 IDE）；
     - 粘贴内容源自特定高风险来源应用，包括主流浏览器、`Messages`、`Mail`、`Preview` 以及常见第三方即时通讯软件。
  3. 当三项条件同时成立且用户执行粘贴时，系统弹出对话框解释潜在风险，要求用户在执行粘贴文本前显式确认。
  4. **初始配置 24 小时宽限期**：在设备首次完成初始系统设置后的 24 小时内，系统提供免提示宽限期以便用户配置环境；且后续系统软件更新不会重置该 24 小时宽限期。
  5. **攻击面与绕过边界**：由上述三条件可见，若受害者主机已安装 `Xcode`/IDE、近 30 天内曾打开终端，或攻击者诱骗用户先将命令粘贴至备忘录/文本编辑器（如 Notes/TextEdit）后再二次复制进 `Terminal.app`（打破“直接源自浏览器/通讯软件”条件），又或引导使用第三方终端模拟器，原生的 `Terminal.app` 三条件粘贴弹窗将不会弹出。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：全终端进程树追踪与剪贴板命令阻断

* **行为序列与强迫交互**：
  1. 为弥补单一终端弹窗的覆盖边界，macOS 在 `macOS 26.4` 引入了面向**任意终端模拟器（包括第三方终端应用）**的「剪贴板命令阻断（Pasteboard command blocking）」机制。
  2. 当用户将文本粘贴进任何终端模拟器并触发执行时，`XProtect` 会对由此衍生出的完整进程树（process tree）进行追踪并检查其运行时行为。
  3. 与粘贴命令相关的网络实体或外连特征会实时送交 `Apple’s Safe Browsing Service` 校验；一旦识别出已知恶意来源，系统直接阻断进程执行并向用户发出通知。
  4. 同时，`XProtect` 会评估跨进程树的行为模式，对符合已知恶意软件技术的活动链实施主动拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：`AppleScript` / `JXA` 脚本内存级扫描与 Finder 覆写放行边界

* **行为序列与强迫交互**：
  1. 在脚本执行层面，macOS 通过将 `XProtect` 扫描能力直接集成至 `OpenScripting` 框架，实现对 `AppleScript` 与 `JavaScript for Automation (JXA)` 脚本的本地统一检测（AppleScript scanning）。
  2. 无论恶意脚本是从存储介质加载还是直接在内存中加载运行，均受 `OpenScripting` 框架的本地扫描约束；一旦匹配已知恶意特征签名，macOS 即刻阻断执行并向用户弹窗通知。
  3. **恶意软件保护覆写边界（Override Boundary）**：
     - 若被拦截脚本关联于存储在以下四类位置的文件——**内置存储（Internal storage）**、**外置设备（External device）**、**云端服务（Cloud-based service）**或**已挂载文件服务器（Mounted file server）**——用户仍可通过 `Finder` 既有的恶意软件保护覆写（malware protection override）路径手动确认放行；
     - 若脚本执行时**未关联任何磁盘文件**（例如直接从内存中执行的无文件脚本），则**不允许直接覆写放行**，用户必须先将脚本保存为文件后才能申请覆写。
  4. 该机制一方面阻断了无文件内存级 `osascript` / `JXA` 载荷的静默落地，另一方面也意味着若攻击者诱骗用户先将脚本保存至本地并按“安全提示放行教程”在 Finder 中手动覆写，仍存在被二次社工突破的风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Terminal and script protections - Apple Platform Security](https://support.apple.com/guide/security/terminal-and-script-protections-sece3b202c4b/web)
