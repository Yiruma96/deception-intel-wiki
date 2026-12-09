# [事件] MITRE ATT&CK macOS AppleScript 执行规范：原生框架调用绕过命令行监控与假弹窗诱骗

* **攻击类型**：执行（Execution）——命令与脚本解释器（Command and Scripting Interpreter）：依托 macOS 跨应用事件通信与原生脚本接口执行恶意逻辑及界面诱骗
* **活跃时间与地区**：规范条目创建于 2020-03-09、最近更新于 2026-05-12（Version 1.3） · 全球 macOS 终端环境（原规范未披露单一事件发案数、感染量或涉案金额）
* **涉事软件与样本**：
  * **受滥用系统机制与原生接口**：`AppleScript`、`AppleEvents` 跨应用消息机制、命令行解释器 `osascript`、进程内原生框架接口（`NSAppleScript`、`OSAScript`），以及 Mail 规则、`Calendar.app` 闹钟、Automator 工作流与 `.scpt` / `.plist` 触发载体
  * **关联恶意软件与攻击活动**：APT38、Bundlore、Cuckoo Stealer、Dok、GlassWorm、macOS.OSAMiner、ThiefQuest（原始规范未披露具体包名、签名证书或 SHA-256/MD5 哈希，亦无关联本地样本）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：脚本载体投递与多路径隐蔽触发

* **行为序列与强迫交互**：
  1. 攻击者向目标 macOS 主机投递脚本文件或原生脚本加载器（如 APT38 投递 `.scpt` 文件），亦可通过 Mail 规则、日历闹钟提醒或 Automator 工作流等系统自动化入口隐蔽触发脚本执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借原生系统接口规避命令行进程监控

* **行为序列与强迫交互**：
  1. 除通过命令行工具调用脚本外，恶意 Mach-O 二进制可直接调用 `NSAppleScript` 或 `OSAScript` 原生 API 在进程内部完成脚本解析与执行，完全不拉起 `/usr/bin/osascript` 子进程，从而规避仅依赖命令行进程名触发的检测策略；自 macOS 10.10 起脚本亦可直接访问系统原生 API。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：跨应用事件操控与伪造对话框凭据诱骗

* **行为序列与强迫交互**：
  1. 利用 `AppleEvents` 跨应用通信能力，脚本可定位前台打开窗口、发送合成击键、向浏览器注入恶意 JavaScript（如 Bundlore），或向用户呈现仿冒系统提示的伪造对话框与密码窃取弹窗（如 Cuckoo Stealer、APT38），诱导用户提交本地凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：敏感数据窃取、持久化与防御管控

* **行为序列与强迫交互**：
  1. 攻击逻辑借脚本能力检索系统钥匙串凭据、复制本地敏感目录、与已开启的远程会话交互或拉起次级脚本载荷（如 GlassWorm），并通过登录项或后台自启配置维持驻留（如 Dok、macOS.OSAMiner、ThiefQuest）。防御侧应对 AppleScript 强制实施可信开发者代码签名与 Gatekeeper 审查、配置应用执行控制，并将命令行解释器与原生脚本 API 调用及异常跨应用事件链纳入联合监控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Command and Scripting Interpreter: AppleScript, Sub-technique T1059.002 - Enterprise | MITRE ATT&CK](https://attack.mitre.org/techniques/T1059/002)
