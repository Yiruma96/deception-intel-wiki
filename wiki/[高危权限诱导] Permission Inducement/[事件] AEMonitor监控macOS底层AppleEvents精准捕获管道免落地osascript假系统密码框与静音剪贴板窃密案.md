---
title: "[事件] AEMonitor监控macOS底层AppleEvents精准捕获管道免落地osascript假系统密码框与静音剪贴板窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-02"
hop: "Hop-108B"
ui_self_check: "攻击者通过curl管道直传osascript或执行编译态.scpt脚本弹出隐藏输入的假系统密码框，绕过传统命令行字符串检测，但在AppleEvents总线层仍暴露出syso,dlog与htxt=true特征。"
---

# [事件] AEMonitor监控macOS底层AppleEvents精准捕获管道免落地osascript假系统密码框与静音剪贴板窃密案

## 0. §四.4 界面诱骗一句话自检
> 攻击者通过curl管道直传osascript或执行编译态.scpt脚本弹出隐藏输入的假系统密码框，绕过传统命令行字符串检测，但在AppleEvents总线层仍暴露出syso,dlog与htxt=true特征。

## 1. 事件摘要与核心载体
安全研究员发布的 `AEMonitor` 技术剖析揭示了 `MacSync`、`DigitStealer`、`Phexia` 与朝鲜 `BlueNoroff` 等现代 macOS 威胁如何规避基于命令行参数的传统 EDR 规则：攻击者不再直接运行带明文参数的 `osascript -e 'display dialog ... with hidden answer'`，而是采用 `curl ... | osascript -l JavaScript`、编译态 `.scpt` 内嵌 `run script` 动态拉取执行，使进程树命令行中完全看不到 `display dialog` 或 `password` 字样。研究证明，无论外层如何混淆，只要渲染原生密码弹窗、静音系统音量或读取剪贴板，AppleScript 运行时必然在 `com.apple.appleevents` 子系统产生结构化 AppleEvents（如密码框 `syso,dlog` 携带 `htxt=true` 及返回结果 `aevtansr`、静音 `aevt,stvl*mute=true`、读剪贴板 `Jons,gClp`），从而实现免命令行依赖的通杀检测。

## 2. 端侧交互行为链（4 阶段）
1. **L0 远程无参数脚本投递**：通过虚假会议修复或终端粘贴诱导执行 `curl -fsSL ... | osascript -l JavaScript` 或运行伪装 `.scpt` 文件。
2. **L1 命令行脱敏逃避规则检测**：脚本正文经标准输入流或 `run script` 内存求值加载，`ps`/EndpointSecurity 命令行审计无法匹配 `display dialog` 字符串。
3. **L2 原生隐藏输入密码框渲染与静音**：在桌面弹出高仿系统设置图标与隐藏回显输入框（底层触发 `syso,dlog` 且 `htxt=true`），同时发送 `aevt,stvl` 将输出音量静音掩盖异常提示音。
4. **L4 捕获aevtansr明文回执与剪贴板洗劫**：通过匹配同一 `returnID` 的 `aevtansr` 事件获取用户输入的开机密码，并触发 `Jons,gClp` 窃取剪贴板助记词。

## 3. 权威披露原话与界面诱骗信号
> 实测表明，即便恶意软件彻底抹去 osascript 命令行内联脚本特征，其在调用系统级隐藏密码输入框、静默系统音量与窃取剪贴板时，仍会在 com.apple.appleevents 事件流中留下不可伪造的 syso,dlog（htxt=true）与 Jons,gClp 协议指纹。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：扫描 `.scpt` 编译字节码中的动态 `run script` 调用链及从 `/tmp/.` 隐藏路径加载脚本的 `syso,dsct` 模式。
- **HSDR（高敏行为识别）**：直接订阅或采集 `com.apple.appleevents` 事件层遥测，对非系统签名进程发起带 `htxt=true` 的 `syso,dlog` 隐藏输入弹窗与 `Jons,gClp` 剪贴板读取实时告警。
- **3B Agent**：当检测到 `curl` 管道喂入 `osascript` 随即触发隐藏密码输入 AppleEvent 时，立即冻结目标进程并浮窗警示假系统密码框欺骗。

## 5. 权威一手信源
- [AEMonitor: Monitoring macOS Apple Events (syso,dlog & htxt=true) to Detect Non-Inline osascript Fake Password Prompts - Pepe Berba](https://pberba.github.io/security/2026/02/21/aemonitor/)
