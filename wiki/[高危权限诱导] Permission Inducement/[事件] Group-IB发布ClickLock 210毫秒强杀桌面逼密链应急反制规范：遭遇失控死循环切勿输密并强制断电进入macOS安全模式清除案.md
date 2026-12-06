---
title: "[事件] Group-IB发布ClickLock 210毫秒强杀桌面逼密链应急反制规范：遭遇失控死循环切勿输密并强制断电进入macOS安全模式清除案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球（33国）"
date: "2026-07"
hop: "Hop-112B"
ui_self_check: "受害者粘贴终端命令后若拒绝输入假弹窗开机密码，ClickLock便启动强杀循环每210毫秒持续杀死Finder、Dock与全部浏览器长达83小时逼迫屈服；安全专家明确警示此时绝不可输入密码，须强制关机切入Safe Mode清除。"
---

# [事件] Group-IB发布ClickLock 210毫秒强杀桌面逼密链应急反制规范：遭遇失控死循环切勿输密并强制断电进入macOS安全模式清除案

## 0. §四.4 界面诱骗一句话自检
> 受害者粘贴终端命令后若拒绝输入假弹窗开机密码，ClickLock便启动强杀循环每210毫秒持续杀死Finder、Dock与全部浏览器长达83小时逼迫屈服；安全专家明确警示此时绝不可输入密码，须强制关机切入Safe Mode清除。

## 1. 事件摘要与核心载体
Infosecurity Magazine 报道了 Group-IB 针对具备“桌面瘫痪胁迫索密”特性的模块化 macOS 窃密器 `ClickLock` 发布的端侧应急处置红线指南。在 `ClickLock` 攻击链中，一旦受害者在 ClickFix 终端粘贴后察觉异常并点击取消伪造的系统密码框，木马并不甘心退出，而是注册持久化 LaunchAgent 并在下次登录启动高强度进程强杀循环——反复杀死桌面核心进程与浏览器使整台 Mac 彻底无法正常操作，屏幕中央仅留一个密码框逼迫受害者为了恢复电脑而交出开机密码；针对这一极具威慑力的心理胁迫界面，Group-IB 给出明确的端侧反制铁律：**任何要求粘贴终端命令的网页均视为攻击；若桌面突然出现失控级应用连环闪退并只剩密码框，切忌输入密码“息事宁人”，而应立即强制长按电源关机并启动进入 macOS 安全模式（Safe Mode）剥离恶意 LaunchAgent**。

## 2. 端侧交互行为链（4 阶段）
1. **L0 网页终端粘贴命令诱发ClickLock落地**：受害者轻信人机验证或故障修复页面，在 `Terminal` 粘贴执行恶意指令。
2. **L1 拒绝假密码框触发持久化强杀胁迫模式**：受害者警觉点取消后，木马植入持久化 `LaunchAgent` 并在重启登录时激活桌面核心进程强杀循环。
3. **L2 屏幕瘫痪心理逼宫诱骗交出开机密码**：Finder、Dock 与浏览器反复闪退无法使用，仅留唯一系统风格密码框制造“输入密码即可恢复正常”的假象。
4. **L4 端侧应急反制：拒绝输密并强制关机进Safe Mode**：按 Group-IB 处置规范强制断电并进入 macOS 安全模式（禁用第三方启动代理），保全钥匙串与钱包资产免遭洗劫。

## 3. 权威披露原话与界面诱骗信号
> Group-IB 应急指引给出了对抗强迫锁机式 macOS 窃密的核心心法：当桌面应用突然被无限强杀且仅剩密码框时，输入密码不会修好电脑反而会瞬间奉上钥匙串，正确处置是立刻强制关机并进入安全模式清除。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测用户态 `~/Library/LaunchAgents/*.plist` 中包含针对 `Finder`、`Dock`、`Activity Monitor`、`Terminal` 与 `NotificationCenter` 的 `killall`/`pkill` 死循环脚本。
- **page-tagger（页面打标）**：在端侧防骗交互卡中固化“遭遇网页指令粘贴后桌面异常闪退并强制弹密码框 -> 严禁输密、直接强制重启进安全模式”的一键应急话术。
- **HSDR + 3B Agent**：监控非系统进程在 `5` 秒内连续向 `Finder`/`Dock`/`Activity Monitor` 发送 `SIGKILL` 信号，触发内核级进程保护自动挂起杀手进程并回滚其 `LaunchAgent`。

## 5. 权威一手信源
- [Modular macOS Stealer ClickLock Uses Kill Loops to Force Password Entry: Safe Mode Countermeasure Guidance - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/clicklock-macos-stealer-clickfix/)
