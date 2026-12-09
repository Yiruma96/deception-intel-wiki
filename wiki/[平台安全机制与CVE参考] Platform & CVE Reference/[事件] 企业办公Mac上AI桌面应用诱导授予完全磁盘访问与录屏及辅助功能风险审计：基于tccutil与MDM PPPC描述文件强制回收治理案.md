# [事件] 企业办公 Mac 上 AI 桌面应用诱导授予完全磁盘访问与录屏及辅助功能风险审计：基于 tccutil 与 MDM PPPC 描述文件强制回收治理案

* **攻击类型**：高危权限过度授权与诱导（macOS TCC 权限泛滥） / 影子 AI 端侧数据外泄风险
* **活跃时间与地区**：2025 年 12 月 – 2026 年 11 月（集中披露于 2026 年 8–11 月：2026 年 8 月 20 日 OpenAI 确认 Apple Messages 插件需要完全磁盘访问；10 月 26 日 Apple 更新 macOS 27 企业说明；11 月 16 日发布 macOS 27.3 beta 2；11 月 18 日路透社披露 Meta Muse 读取 Signal 消息实测；11 月 19 日 Google 推出 Gemini macOS 操控功能；11 月 20 日 Jazz Security 发布治理报告）· 全球企业办公 macOS 终端 · 定量指标：在某仅批准少数生成式 AI 工具的企业环境中，Jazz 端侧代理实测检出 **1,223 个**运行中的 GenAI 工具；在 UCLA Anderson 环境中捕获此前防泄漏工具遗漏的敏感数据截屏外泄事件。
* **涉事软件与样本**：ChatGPT 桌面端及 Codex（`com.openai.codex`，含 Apple Messages 插件、Appshots、`Codex Computer Use` 与 Computer History）、Claude Desktop（`com.anthropic.claudefordesktop`，含 computer use 与 Quick Entry）、Google Gemini 桌面操控（仅限个人 Google 账号，脱离 Workspace 管控）、Screenpipe（4 个 Bundle ID：`screenpi.pe`、`.beta`、`.dev`、`.enterprise`）、Meta Muse 代理及已停服但可能遗留录屏授权的 Rewind（Limitless，2025 年 12 月 19 日起停用捕获）；涉及核心 macOS TCC 权限服务键包括 `SystemPolicyAllFiles`（完全磁盘访问）、`Accessibility`（macOS 27 显示为 Device Control and Data Access，macOS 27.3 beta 拆分为 `System & App Protection Override` 与 `Accessibility`）、`ScreenCapture`（屏幕与系统音频录制）、`AppleEvents`（自动化）及 `ListenEvent`（输入监控）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：办公效率 AI 桌面端自发安装与影子扩张

* **行为序列与强迫交互**：
  1. 员工为获得跨应用聊天检索、窗口快捷问答、屏幕记忆 OCR 或自动化桌面临时操作，自行在办公 Mac 下载安装第三方桌面 AI 客户端与本地代理工具。
  2. 部分能力（如 Gemini computer use 或员工登录的个人 ChatGPT 账号）直接绑定个人账户运行，完全绕开企业 SaaS 管理控制台策略，在企业内网迅速蔓延为大规模「影子 AI」攻击面。
* **真实诱骗原话 / 界面文案**：

> **【AI 桌面应用功能引导与索权理由原文】**
> * OpenAI Apple Messages 插件文档引导：`"Grant the requested macOS permissions"`（授予所请求的 macOS 权限）
> * OpenAI Computer Use 权限说明：`"so ChatGPT can see the target app"`（使 ChatGPT 能够看到目标应用）与 `"so ChatGPT can click, type, and navigate"`（使 ChatGPT 能够点击、输入与导航）
> * Anthropic Quick Entry 权限说明：`"to capture screenshots and share application windows"`（用于捕获屏幕截图并共享应用窗口）

#### 阶段 2：功能导向的三大最高危 TCC 权限集中授权

* **行为序列与强迫交互**：
  1. **完全磁盘访问（FDA）授权**：启用 ChatGPT Apple Messages 插件时，用户被引导授予 `Full Disk Access` 以读取和检索 iMessage、SMS 与 RCS 聊天记录。
  2. **录屏与辅助功能组合授权**：启用 ChatGPT Appshots / `Codex Computer Use`、Claude computer use / Quick Entry、Gemini computer use 或 Screenpipe 时，应用同时索取 `Screen & System Audio Recording` 与 `Accessibility`（Screenpipe 还可选索取 `Input Monitoring`），使第三方助手获得全屏视觉感知与跨窗口键鼠控制特权。
* **真实诱骗原话 / 界面文案**：

> **【macOS 系统隐私与安全权限提示原文（Apple 官方文案）】**
> * 完全磁盘访问（Full Disk Access）：`"Allow apps to access all files on your computer, including data from other apps (for example, Mail, Messages, Safari, and Home), data from Time Machine backups, and certain administrative settings for all users on this Mac."`（允许应用访问你电脑上的所有文件，包括来自邮件、信息、Safari 等其他应用的数据、时间机器备份以及此 Mac 上所有用户的特定管理设置。）
> * macOS 27.3 beta 强化风险确认项：`"can read, change, delete, and export this data without asking"`（无需询问即可读取、更改、删除和导出这些数据） / `"Read, Change, Delete, and Export All Your Data"`（读取、更改、删除和导出你的所有数据） / `"Monitor Everything You Do"`（监控你所做的一切）
> * 辅助功能与系统/应用保护覆盖（macOS 27 / 27.3 beta）：`"Allow apps to run scripts and system commands to control your Mac."`（允许应用运行脚本和系统命令以控制你的 Mac。）/ `"can fully control your Mac and apps"`, `"see every window and app, including ones in the background, and capture every keystroke"`（可完全控制你的 Mac 与应用，查看含后台在内的所有窗口和应用，并捕获每一次按键）
> * 屏幕与系统音频录制：`"Allow apps to record your screen and audio, or just your audio."`（允许应用录制你的屏幕和音频，或仅录制音频。）

#### 阶段 3：跨应用企业数据暴露与越权采集实证

* **行为序列与强迫交互**：
  1. **全盘与跨用户数据可达**：持有 FDA 的应用可无感通读企业 Mail 邮件库、客户 iMessage/SMS 历史、Safari 数据、同步的 OneDrive/Google Drive 目录，甚至可触达同一台 Mac 上**其他用户账户的数据**。
  2. **实证跨应用越权读取**：同时持有辅助功能与录屏权限的 AI 代理可查看并操控员工已登录的 Outlook、Slack、Teams、CRM/ERP 与浏览器会话（含 MFA 验证码与会议音频）。2026 年 11 月 18 日路透社报道证实，其联合 Signal 与 AI Now Institute 测试人员成功驱使 Meta 的 Muse 代理借助 Mac 辅助功能与截屏工具读取本机私密 Signal 聊天内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：历史授权持久化残留与企业分层回收治理

* **行为序列与强迫交互**：
  1. **系统升级不自动清零存量授权**：尽管 macOS 27.3 beta 2 引入按文件夹/按应用收窄授权、「每次询问（Ask First）」及菜单栏透明度指示器（且路透社称其有效阻断了此前测试的 Muse 读 Signal 路径），但 Apple 明确声明此前用户已授予的所有权限继续生效，且未明确 MDM 对新机制的管控支持。
  2. **四层闭环盘点与强制回收**：企业需组合实施——（1）在 macOS 27 借助 MDM 运行 `tccutil list` 盘点存量权限（传统直读 `TCC.db` 脚本已失效），并利用 EDR 订阅 `ES_EVENT_TYPE_NOTIFY_TCC_MODIFY` 实时监控权限变更；（2）下发 MDM PPPC 描述文件，对非必要 AI 应用将 `SystemPolicyAllFiles`、`ScreenCapture`、`ListenEvent` 与 `AppleEvents` 设为 `Deny`；（3）通过 AI 厂商受管配置在应用层关闭高危操控能力，并配合应用白名单及无企业登录态的独立标准测试账号隔离（该隔离账号内仍须禁用 FDA）；（4）部署 OS 级数据流动监控记录获准 AI 工具的实际粘贴、上传、截屏与提示词外发，并区分企业与个人账号。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **macOS TCC 与 PPPC 策略管控边界**：Apple PPPC 描述文件需经用户批准的 MDM 设备通道下发，不可手动安装，遵循「多配置冲突时最严格拒绝（`Deny`）优先」原则，且拒绝项不对用户弹窗并禁止用户自行修改；每个策略条目须绑定应用 Bundle ID 与 `codesign` 代码签名要求。需重点关注两项系统约束：（1）`ScreenCapture` 与 `ListenEvent` 仅可由描述文件拒绝，无法通过描述文件授予；（2）`Accessibility` 键在 macOS 27.0 已弃用且用户可在系统设置关闭 MDM 授予项，此外直接通过 PPPC 拒绝 Claude Desktop 辅助功能或录屏会连带中断 Quick Entry 功能。
* **厂商受管配置与权限管控互补**：OpenAI 支持通过本地 `/etc/codex/requirements.toml` 或高优先级 MDM 偏好域 `com.openai.codex`（`requirements_toml_base64` 键）强制关闭 `features.computer_use`、`allow_appshots` 与锁定操控并设为默认拒绝；Anthropic 支持在 `com.anthropic.claudefordesktop`（5.1231.0+）设备级配置中将 `computerUseEnabled` 置为 `false` 以跨登录账号禁停电脑操控（但不覆盖 Chrome 插件、本地 MCP 或终端工具）。由于厂商开关不会撤销已留存的 macOS TCC 授权且无法管控仅限个人账号的 Gemini 桌面端，必须与 MDM PPPC 拒绝策略、应用白名单及 OS 级数据流动审计联动闭环。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Full Disk Access on Mac: Auditing AI Apps Holding FDA, Accessibility & Screen Recording with tccutil and MDM PPPC - Jazz Security](https://jazz.security/dlp-explained/dlp-basics/ai-apps-with-full-disk-access-on-work-macs)
