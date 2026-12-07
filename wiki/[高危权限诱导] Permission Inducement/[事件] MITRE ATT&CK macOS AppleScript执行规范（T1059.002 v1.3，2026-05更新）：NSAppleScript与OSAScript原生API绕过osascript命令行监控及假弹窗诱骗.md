# [事件] MITRE ATT&CK macOS AppleScript执行规范（T1059.002 v1.3，2026-05更新）：NSAppleScript与OSAScript原生API绕过osascript命令行监控及假弹窗诱骗

- **追踪批次**：`Hop-165B`
- **涉及地区**：全球
- **披露/更新时间**：2026-05
- **§0 准入自检**：MITRE ATT&CK 2026-05-12更新企业子技术规范T1059.002 v1.3（AppleScript）揭示macOS恶意软件除调用/usr/bin/osascript外，还可直接在Mach-O内调用NSAppleScript/OSAScript原生API完全绕过osascript命令行监控，并可借Mail规则、日历闹钟与Automator触发假对话框套取凭据（M1+M3+M4）。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Command and Scripting Interpreter: AppleScript (T1059.002, v1.3)》（2026年5月12日更新）：AppleScript依托AppleEvents跨应用通信机制，能够枚举打开窗口、发送合成击键、调用macOS Native APIs（自macOS 10.10起）并弹出极高仿真的原生样式假对话框（M4）。规范特别指出了端侧检测极易漏报的两大盲区：（1）恶意Mach-O二进制可直接调用系统原生框架API **`NSAppleScript`** 或 **`OSAScript`** 在进程内部执行AppleScript，全程不拉起`/usr/bin/osascript`命令行进程，从而绕过仅盯防`osascript`进程名的传统EDR规则；（2）除终端与脚本外，AppleScript还可通过Mail规则、Calendar.app闹钟、`#!/usr/bin/osascript`文本脚本及Automator工作流隐蔽触发。

## 2. 端侧四阶段交互链

1. macOS恶意载荷借假DMG、ClickFix或恶意Automator/日历工作流落地，为规避`/usr/bin/osascript`进程监控，直接在Mach-O内部链接调用`NSAppleScript`/`OSAScript`原生API → 2. 进程内AppleScript枚举前台窗口并调用`display dialog ... with hidden answer`弹出高仿真假系统密码框（M4） → 3. 同时发送AppleEvents尝试操控Safari、Finder或已打开的SSH会话窃取敏感数据 → 4. 若端侧仅监控`osascript`命令行执行而未覆盖进程内AppleEvents/OSA框架调用，该窃密链将悄然漏过

## 3. 核心要点提炼

> 在Mach-O内直接调用`NSAppleScript`/`OSAScript`原生API可彻底绕过`/usr/bin/osascript`命令行监控，端侧必须从符号审计与AppleEvents行为层同步封堵。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧SG应在Mach-O静态分析中将非自动化工具导入`NSAppleScript`/`OSAScript`符号列为高危关注项；HSDR应结合Endpoint Security监控非白名单进程通过原生OSA框架发送跨应用AppleEvents或拉起隐藏密码输入框，补齐无`osascript`子进程场景的检测盲区。

## 5. 一手验证来源

- [Command and Scripting Interpreter: AppleScript, Sub-technique T1059.002 - Enterprise | MITRE ATT&CK](https://attack.mitre.org/techniques/T1059/002/)
