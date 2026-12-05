---
title: "[事件] 网页ClickFix人机验证弹窗诱导运行框执行curl拉取HijackLoader与DeerStealer"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53A"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球Windows终端"
date: "2025-06"
ui_self_check: "受害者在重定向进入的伪造人机验证网页弹窗界面，被“按Win+R打开运行窗口粘贴验证指令完成核验”话术诱导，亲手执行编码PowerShell拉取now.msi加载HijackLoader与DeerStealer窃密。"
tags:
  - "Hop-53A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 网页ClickFix人机验证弹窗诱导运行框执行curl拉取HijackLoader与DeerStealer

## 0. §四.4 界面诱骗一句话自检
> 受害者在重定向进入的伪造人机验证网页弹窗界面，被“按Win+R打开运行窗口粘贴验证指令完成核验”话术诱导，亲手执行编码PowerShell拉取now.msi加载HijackLoader与DeerStealer窃密。

## 1. 事件摘要与核心载体
eSentire 威胁响应团队（TRU）披露 2025 年高发的 ClickFix → HijackLoader → DeerStealer（XFiles）攻击链：受害者被重定向至伪造验证页，按弹窗指引打开 Windows 运行框粘贴执行混淆 PowerShell，利用 `curl` 下载伪装 `now.msi` 安装包并经 PNG 图像隐写模块在内存激活 DeerStealer 窃取钱包与浏览器全量凭据。

## 2. 端侧交互行为链（4 阶段）
1. 恶意重定向将访客导向伪造安全验证或人机核验落地页 → 2. 弹窗将 Base64/混淆 PowerShell 命令写入剪贴板并图文诱导按 `Win+R` 粘贴回车 → 3. 命令调用系统自带 `curl` 下载无害命名的 `now.msi` 载荷容器 → 4. 解密 PNG 隐写配置启动 HijackLoader 并在内存注入 DeerStealer 搜刮钱包与 Cookie。

## 3. 权威披露原话与界面诱骗信号
> victims are redirected to a phishing page prompting the user to execute a malicious command in the Windows Run Prompt. Immediately following is the download and execution of HijackLoader... and DeerStealer.

## 4. 3B Agent 端侧防御与检测要点
3B Agent 实时审计注册表 `RunMRU` 与进程树中由 `explorer.exe` 直接拉起含 `powershell`/`curl`/`msiexec` 远端 URL 的运行框命令，实施秒级阻断。

## 5. 权威一手信源
- [eSentire TRU: DeerStealer Delivered via ClickFix & HijackLoader](https://www.esentire.com/blog/dont-get-caught-in-the-headlights-deerstealer-analysis)
