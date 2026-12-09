# [事件] Black Hat USA 2025 XUnprotect逆向剖析macOS第三层防线XProtect Remediator（20+专杀器）与TCC及来源沙箱绕过面

* **攻击类型**：高危权限诱导与端侧安全防线对抗 · macOS 第三层防线 XProtect Remediator（XPR）清杀机制逆向、Provenance Sandbox 来源溯源绕过及高权限扫描器 TCC 利用（TOCTOU 任意文件删除与信息泄露）
* **活跃时间与地区**：2025 年 8 月公开披露（Black Hat USA 2025，研究人员 Koh M. Nakagawa `@tsunek0h` / FFRI Security, Inc.；涵盖 2023–2025 年 XPR 版本演进，如 2023 年 3 月 v91、2023 年 4 月 v96、2023 年 10 月 v114 及 macOS Sequoia 15） · 全球 macOS 生态 · XPR 每月更新 **1–2 次**、内置 **20+ 款**家族专用扫描器（研究拆解其中 **15 款**使用 `RemediationBuilder` 的扫描器），并披露 `CVE-2024-40842`、`CVE-2024-40843` 等漏洞
* **涉事软件与样本**：核心研究目标为 `/Library/Apple/System/Library/CoreServices/XProtect.app`（`Contents/MacOS/XProtectRemediator*`、`XProtect`、`XProtectPluginService.xpc`）；涉及扫描器模块 `Adload`、`BadGacha`、`CardboardCutout`、`ColdSnap`、`Eicar`、`KeySteal`、`Pirrit`、`RankStank`、`RedPine`、`RoachFlight`、`SheepSwap`、`SnowDrift`、`WaterNet`、`Dolittle`、`Bundlore`；关联恶意软件与伪装应用包括 AMOS macOS Stealer、3CX 供应链二阶段载荷 `UpdateAgent`（CDHash `04e23817983f1c0e9290ce7f90e6c9e75bf45190` 与未知变体 `99c31f166d1f1654a1b7dd1a6bec3b935022a020`）、Empire Transfer、ChromeLoader、TriangleDB 间谍软件及伪造应用 `ChromeInstaller.app`；涉及高危权限与属性 `kTCCServiceSystemPolicyAllFiles`（FDA）、`com.apple.private.xprotect.trustedpluginservice`、`com.apple.system-task-ports.read` 与 11 字节 `com.apple.provenance` 扩展属性

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工或供应链绕过前两层防线落地执行

* **行为序列与强迫交互**：
  1. macOS 恶意软件通过供应链投毒（如 3CX 供应链攻击中的 `UpdateAgent`）或社会工程诱骗用户自行禁用 Gatekeeper（如 AMOS 窃密器通过挂载 DMG 内的背景图引导用户绕过校验，或投递伪装应用 `ChromeInstaller.app`），穿透第一层（App Store / Gatekeeper + Notarization）与第二层（Gatekeeper / 传统 XProtect）阻断后成功落地执行。
  2. 攻击者持久化写入多阶段载荷（如向 `$HOME/Library/LaunchAgents` 释放二阶段、三阶段文件）；在默认机制下，位于 Provenance Sandbox 中的进程执行 `create`、`rename`、`open`（含 `O_RDWR` 或 `O_TRUNC`）、`link` 等 14 类操作时会被内核自动附加并向子进程遗传 11 字节的 `com.apple.provenance` 扩展属性，从而使 ExecPolicy 与 XPR 能追溯载荷最初来源应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（文中指出 `XPR BadGacha` 通过 OCR 识别挂载 DMG 背景图中的 Gatekeeper 绕过引导文本，并援引 AMOS 窃密器与 `ChromeInstaller.app` 作为示例，但未在正文中摘录具体引导原话）。

#### 阶段 2：脱离 Provenance Sandbox 隐藏攻击来源链

* **行为序列与强迫交互**：
  1. 为规避 XProtect Remediator 通过 `com.apple.provenance` 属性反向关联初始感染包并向 Apple 上报遥测（更新 YARA、吊销证书 CRL 与公证状态），高阶攻击者实施来源沙箱逃逸。
  2. **LaunchServices 路径逃逸**：恶意进程释放 `.terminal` 脚本并通过 `open` 命令调用 `Terminal.app` 执行；由于 `Terminal.app` 不在 Provenance Sandbox 内运行，其派生的后续载荷不会继承 `com.apple.provenance` 追踪标记。
  3. **XPC 路径逃逸**：利用 `automator` 通过 XPC 执行 workflow 文件脱离沙箱上下文（该向量已在 macOS Sequoia 15 修复）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：系统定时调度 XPR 扫描与高权限接口暴露面

* **行为序列与强迫交互**：
  1. macOS 后台通过 `DAS-CTS` 调度 `XProtect` 经 XPC 拉起 `XProtectPluginService.xpc`，进而以 root 或用户权限调用各 Swift 编写的 XPR 扫描器（如 `BadGacha` 枚举 `FileManager.mountedVolumeURLs` 对 DMG 背景图运行 OCR；`RedPine` 持有 `com.apple.system-task-ports.read` 对非平台进程内存 `__TEXT` 段及加载库执行 YARA 扫描；`RoachFlight` 查杀特定 CDHash 进程）。
  2. 部分 XPR 扫描器拥有极高权限（如全盘访问 `kTCCServiceSystemPolicyAllFiles`），在未修复前既可能因未清除 `MAGIC` 环境变量而暴露 TCC 信息泄露（`CVE-2024-40842`），也可能在“YARA 规则匹配完成”与“执行文件清除”之间存在时间窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：利用 XPR 竞态条件提权/任意文件删除及对抗事后清除

* **行为序列与强迫交互**：
  1. **经典 TOCTOU 绕过 TCC 实现任意文件删除（`CVE-2024-40843`）**：攻击者通过 `log` 命令实时监听 XPR 扫描器命中 YARA 规则的日志时点，在扫描器确认匹配后、尚未执行清除动作前的极短窗口内，使用符号链接（symlink）将待匹配文件替换为系统或用户受 TCC 保护的目标文件，借高权限 XPR 扫描器完成越权删除。
  2. 此外，若攻击者采用仅驻留内存的反射加载并伪造 `dyld` 的 `all_images_info` 指定合法路径作为 backing file（对抗类似 `XPR RedPine` 对空 backing file 的反射加载检测），可进一步提高事后清杀难度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **XPR 运行时与字符串混淆机制**：
  * 所有 XPR 扫描器均为剥离符号（stripped）的 Swift Mach-O 二进制，但在 `mod_init_func_0` 构造函数中于 `_start` 之前使用简单 XOR 密码解密敏感字符串（YARA 规则、路径与 CDHash），并将解密后指针写入 `__DATA.__common`。
  * 入口方法 `XProtectPluginProtocol.main(api: XPPluginAPI.XPAPIHelpersProtocol)` 会验证 `XProtectPluginService` 的 `com.apple.private.xprotect.trustedpluginservice` entitlement，显式清除 `MAGIC` 环境变量（修复 `CVE-2024-40842`），并经 `sysctl` 启用 Vnode Rapid Aging 以抑制进程级 `atime` 更新；内部含未在在野扫描器启用的 `XPAPIHelpers.alertGUI`（`XPAlertGUIProtocol`）。
* **RemediationBuilder DSL 与典型扫描器逻辑**：
  * 15 款扫描器基于 Swift 5.4 Result Builders 实现声明式清除规则（`FileRemediationBuilder` 与 `ProcessRemediationBuilder`）。
  * `XPR RoachFlight` 硬编码针对 3CX 供应链样本的两个 CDHash：`04e23817983f1c0e9290ce7f90e6c9e75bf45190`（`UpdateAgent`）与 `99c31f166d1f1654a1b7dd1a6bec3b935022a020`。
  * `XPR RedPine`（`reportOnly = True`）针对 TriangleDB 间谍软件扫描内存 `__TEXT` 段并检查 `/usr/lib/libsqlite3.dylib`、`CoreLocation`、`AVFoundation`、`FMCore.framework` 等加载路径。
* **Provenance Sandbox 数据结构与研究工具链**：
  * `com.apple.provenance` 为 11 字节整数（如 `01 02 00 E9 AC 02 3A 98 15 DF 25`，前 3 字节未知，后 8 字节由 `arc4random` 生成）。
  * 演讲公开逆向分析工具集：`binja-swift-analyzer`、`binja-missing-link`、`dump_secret_config`、`RemediationBuilderDSLSpec`、`OpenRemediationBuilder`、`XPRTestSuite` 与 `ShowProvenanceInfo`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [XUnprotect: Reverse Engineering macOS XProtect Remediator - Black Hat USA 2025](https://i.blackhat.com/BH-USA-25/Presentations/USA-25-Koh-XUnprotect-Reverse-Engineering-macOS-XProtect-Remediator-V2.pdf)
