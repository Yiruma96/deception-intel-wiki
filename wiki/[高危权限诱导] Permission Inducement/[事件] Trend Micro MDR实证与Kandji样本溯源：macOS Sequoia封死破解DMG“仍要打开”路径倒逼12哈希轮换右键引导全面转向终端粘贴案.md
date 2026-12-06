---
title: "[事件] Trend Micro MDR实证与Kandji样本溯源：macOS Sequoia封死破解DMG“仍要打开”路径倒逼12哈希轮换右键引导全面转向终端粘贴案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-09"
hop: "Hop-109B"
ui_self_check: "以往下载盗版软件DMG按向导右键打开或进“系统设置 -> 隐私与安全性 -> 仍要打开（Open Anyway）”即可强行运行，而在macOS Sequoia上即使点击“仍要打开”仍被拦截报包含恶意软件，黑产遂改弹终端命令诱导。"
---

# [事件] Trend Micro MDR实证与Kandji样本溯源：macOS Sequoia封死破解DMG“仍要打开”路径倒逼12哈希轮换右键引导全面转向终端粘贴案

## 0. §四.4 界面诱骗一句话自检
> 以往下载盗版软件DMG按向导右键打开或进“系统设置 -> 隐私与安全性 -> 仍要打开（Open Anyway）”即可强行运行，而在macOS Sequoia上即使点击“仍要打开”仍被拦截报包含恶意软件，黑产遂改弹终端命令诱导。

## 1. 事件摘要与核心载体
综合 Kandji 对 `AMOS` 动态哈希轮换 DMG 投递架构的剖析与 Trend Micro MDR 团队对 macOS Sequoia 环境下真实破解软件感染链的取证，清晰呈现了苹果 Gatekeeper 加固如何重塑端侧诱骗形态。在 Sequoia 之前，攻击者在根域名放无害欢迎页掩护，在 `/name` 与 `/name/files` 子目录放置 `12` 个每次下载均微调字节改变哈希值的未签名 `.dmg`，窗口内引导用户“右键打开”或去系统设置点 `Open Anyway` 即可执行；然而 Trend Micro MDR 实测取证证实，在 macOS Sequoia 增强型 Gatekeeper 与 XProtect 联动下，未验证恶意 `.dmg` 安装器不仅首次被拦，**即便用户专门进入 `System Settings > Privacy & Security` 强点 `Open Anyway`（仍要打开），系统依然阻断执行并提示无法打开恶意软件**，直接倒逼黑产在数周内大规模弃用传统右键 DMG 向导、全面转向终端粘贴（Terminal-based）命令安装。

## 2. 端侧交互行为链（4 阶段）
1. **L0 破解创意与办公软件下载引流**：用户搜索破解版设计或生产力工具，落入根路径伪装无害欢迎页、深层目录托管多态哈希 `.dmg` 的分发站。
2. **L1 旧式DMG右键向导与Open Anyway强开尝试**：挂载 `.dmg` 后试图按传统习惯右键打开或进入“系统设置 -> 隐私与安全性”点击 `Open Anyway` 强行放行。
3. **L2 Sequoia增强型Gatekeeper二次硬阻断**：macOS Sequoia 对命中特征或高危未验证安装器在 `Open Anyway` 确认后仍执行硬拦截并提示移入废纸篓，使传统 GUI 拆盾失效。
4. **L3–L4 黑产迅速切换为DMG内嵌终端粘贴向导**：攻击者将 DMG 窗口教程改为“打开终端粘贴卷宗内安装命令”，借命令行彻底绕开 GUI 层 Gatekeeper 审批。

## 3. 权威披露原话与界面诱骗信号
> MDR 一线遥测给出了明确因果实证：macOS Sequoia 让强点系统设置 Open Anyway 也无法救活未签名恶意 DMG 安装器，这一平台级加固直接促使黑产将诱骗界面从右键图标打开升级为终端命令执行。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：不再依赖固定文件 SHA-256 哈希拦截 `.dmg`（防范 `/name` 目录逐次微调字节变哈希），改为提取 Mach-O 节区结构与脚本语义特征。
- **page-tagger（页面打标）**：同时覆盖旧版“进隐私与安全性点仍要打开（Open Anyway）”与新版“挂载 DMG 后复制命令到终端运行”两代破盾图文模板。
- **HSDR + 3B Agent**：监控任何从挂载卷宗 `/Volumes/*` 复制或读取命令在 `Terminal.app` 中移除 `quarantine` 或管道执行的绕过行为。

## 5. 权威一手信源
- [An MDR Analysis of the AMOS Stealer Campaign: macOS Sequoia Blocking 'Open Anyway' on DMG Installers & Pivot to Terminal - Trend Micro](https://www.trendmicro.com/tr_tr/research/25/i/an-mdr-analysis-of-the-amos-stealer-campaign.html)
- [How AMOS macOS Stealer Avoids Hash Detection via 12 Hash-Rotating DMGs & Right-Click Open Prompts - Kandji](https://www.kandji.io/blog/amos-macos-stealer-analysis)
