---
title: "[事件] ClearFake仿Google reCAPTCHA人机校验弹窗分步图文诱开终端粘贴命令"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-51B"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球/Win与macOS"
date: "2026-05"
ui_self_check: "受害者在网页仿 Google reCAPTCHA 人机校验界面，被分步图文提示诱导打开 macOS Terminal 或 Windows 运行框粘贴执行命令。"
tags:
  - "Hop-51B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] ClearFake仿Google reCAPTCHA人机校验弹窗分步图文诱开终端粘贴命令

## 0. §四.4 界面诱骗一句话自检
> 受害者在网页仿 Google reCAPTCHA 人机校验界面，被分步图文提示诱导打开 macOS Terminal 或 Windows 运行框粘贴执行命令。

## 1. 事件摘要与核心载体
Trend Micro 2026 年 5 月深度分析 ClearFake 最新跨平台演变：网页弹出含真实 Google SVG 徽标的高仿 "I'm not a robot" 校验框，勾选后展示分步图文引导用户按系统分别打开 macOS Terminal 或 Windows 运行框粘贴命令。

## 2. 端侧交互行为链（4 阶段）
1. 访问被攻陷的合法网页 → 2. 勾选弹出高仿 Google reCAPTCHA 人机校验框 → 3. 按分步图文指引打开终端（Terminal / Win+R） → 4. 按 `Cmd+V`/`Ctrl+V` 粘贴并回车执行恶意脚本。

## 3. 权威披露原话与界面诱骗信号
> The first showed a convincing Google reCAPTCHA lookalike that contained an authentic Google logo SVG, the “I'm not a robot” checkbox

## 4. 3B Agent 端侧防御与检测要点
端侧 3B Agent 识别“reCAPTCHA 复选框 + 分步系统快捷键打开终端粘贴引导”经典 ClickFix 图文特征并阻断剪贴板执行。

## 5. 权威一手信源
- [Trend Micro: ClearFake Smart Contracts & Cross-Platform Terminal Lure](https://www.trendmicro.com/en_us/research/26/e/smart-contracts-for-command-and-control.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202610_FakeCaptcha_HWFingerprintURLGating_VoidToolsEverythingPersist_PS1_7623bd07|Windows 2026-10 FakeCaptcha 7 维硬件指纹门控载荷 pidor.ps1（Base64 上报 MachineGuid/卷号/BIOS/GPU 过筛沙箱 + 滥用 VoidTools Everything.exe 官方自启参数驻留实样）]]（`2026-10-12` | `Windows` | `7623bd07f235`）
- [[samples/[sample] Windows_202610_FakeCaptcha_ClickFix_NetOptService_OneShotSchtasks_Outline_PS1_96f7d97b|Windows 2026-10 FakeCaptcha 伪造网络优化服务 stage2.ps1（一次性自毁计划任务 OneShotwiv6pw 脱离父进程 + 落地 Outline.exe 实样）]]（`2026-10-26` | `Windows` | `96f7d97b54a2`）
- [[samples/[sample] Windows_202612_FakeCaptcha_ClickFix_k7zq2m_DoubleBase64_JSONCallback_PS1_e0dba4d0|Windows 2026-12 FakeCaptcha ClickFix 剪贴板回执载荷 k7zq2m.ps1（双层 UTF-16LE+ASCII Base64 回传 idt/ids 至 swappshome[.]com 实样）]]（`2026-12-01` | `Windows` | `e0dba4d04d87`）
- [[samples/[sample] ClickFix_reCAPTCHA_AlibabaCloud_OSS_Payload_1882cd2a|ClickFix 假 Google reCAPTCHA 弹窗（滥用阿里云新加坡 OSS 托管二阶段 PowerShell 载荷实样）]]（`1882cd2a1c88`，`Windows`，永久落盘验证）
