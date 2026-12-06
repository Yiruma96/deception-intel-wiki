---
title: "[sample] ClickFix_ChromeCriticalVuln_d12447bc（2026-07 假Chrome严重漏洞强制更新模态窗ClickFix诱导运行隐藏PowerShell落盘ChromeSetup.exe）"
category: ClickFix
platform: Web/Windows
family: ClickFix-ChromeVuln
sha256: d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693
first_seen: 2026-07-20
parent_event: "[[[事件] DriveSurge劫持数千网站弹出假Chrome报错更新页诱导ClickFix]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d12447bc79fd6fe4\d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693.zip"
attack_surface: ["web_clickfix_clipboard_hijack", "windows_run_dialog_social_engineering"]
coercion_mechanisms: ["fake_chrome_critical_vulnerability_scare", "update_modal_command_copy_coaching"]
evasion_techniques: ["hidden_window_powershell_temp_chromesetup", "40kb_brand_cloned_alert_ui"]
solvable_layers: ["page-tagger", "HSDR", "3B-Agent", "SG"]
tags: [实测在野样本, 个案逆向剖析, Web/Windows, ClickFix, ClickFix-ChromeVuln]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] ClickFix_ChromeCriticalVuln_d12447bc（2026-07 假Chrome严重漏洞强制更新模态窗ClickFix诱导运行隐藏PowerShell落盘ChromeSetup.exe）

> **一句话核心结论**：2026-07-20 捕获的 40.4 KB 假浏览器漏洞 ClickFix 页面 `index(2).html`，以 `"Chrome Security Update Required | Critical Vulnerability Found"` 红色警报打开更新模态窗，向剪贴板注入隐藏窗口命令从 `panychurasc0[.]com/ORIGINAL/13.exe` 落盘伪装为 `ChromeSetup.exe` 并立即启动。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693` |
| 威胁家族 / 平台 / 日期 | **ClickFix-ChromeVuln** / Web/Windows / `2026-07-20` |
| 归属主线 / 挂接母页 | ClickFix / [[[事件] DriveSurge劫持数千网站弹出假Chrome报错更新页诱导ClickFix]] |
| 原始文件名 / 体积 | `index(2).html` / `40,379` 字节 |
| 静态结构与脚本特征 | `clickfix` |
| 页面标题 | `Chrome Security Update Required | Critical Vulnerability Found` |
| 本地样本实体路径 | [d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d12447bc79fd6fe4/d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d12447bc79fd6fe4\d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693.html`) |
| 本地加密归档包（密码 `infected`） | [d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **严重漏洞恐吓 + 伪安装程序落地**：页面声明发现严重浏览器漏洞须立即修复，实际 `UPDATE_COMMAND` 将远端可执行载荷下载至系统临时目录并重命名为 `ChromeSetup.exe` 后台静默拉起，同时命中 `page-tagger`（假 Chrome 更新 + 命令修复步骤）、`HSDR` 与剪贴板静态检测器。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`web_clickfix_clipboard_hijack`, `windows_run_dialog_social_engineering`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_chrome_critical_vulnerability_scare`, `update_modal_command_copy_coaching`
- **对抗规避手法（`evasion_techniques`）**：`hidden_window_powershell_temp_chromesetup`, `40kb_brand_cloned_alert_ui`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `HSDR`, `3B-Agent`, `SG`
