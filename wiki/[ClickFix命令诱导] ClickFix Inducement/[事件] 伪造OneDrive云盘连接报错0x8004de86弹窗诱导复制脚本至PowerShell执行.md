---
title: "[事件] 伪造OneDrive云盘连接报错0x8004de86弹窗诱导复制脚本至PowerShell执行"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53A"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球企业终端"
date: "2024-07"
ui_self_check: "受害者在仿冒微软OneDrive文档预览的HTML报错弹窗界面，被“无法连接OneDrive云服务（Error 0x8004de86），需手动刷新DNS缓存并点击How to fix修复”话术欺骗，点击按钮将剪贴板脚本粘贴至PowerShell执行。"
tags:
  - "Hop-53A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 伪造OneDrive云盘连接报错0x8004de86弹窗诱导复制脚本至PowerShell执行

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒微软OneDrive文档预览的HTML报错弹窗界面，被“无法连接OneDrive云服务（Error 0x8004de86），需手动刷新DNS缓存并点击How to fix修复”话术欺骗，点击按钮将剪贴板脚本粘贴至PowerShell执行。

## 1. 事件摘要与核心载体
Trellix 与 Proofpoint（TA571）披露针对企业用户的 OneDrive Pastejacking（ClickFix 早期代表作）：邮件投递形似 OneDrive 共享文档的 HTML 附件，弹出“Error 0x8004de86”模态框（Details 按钮甚至指向真微软排障页增信），点击“How to fix”即向剪贴板写入混淆脚本并图文引导按 `Win+X` 打开 PowerShell 粘贴执行部署 DarkGate 或 NetSupport RAT。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼邮件投递伪装业务文档 HTML 附件绕过可执行文件网关 → 2. 打开展示受阻的 OneDrive 背景与“Error 0x8004de86”弹窗提示更新 DNS 缓存 → 3. 点击“How to fix”将恶意命令写入剪贴板并切换为 `Win+X` 打开 PowerShell 粘贴指引 → 4. 先执行 flushdns 掩人耳目，后台拉取 AutoIt 加载 DarkGate 或 NetSupport 远控。

## 3. 权威披露原话与界面诱骗信号
> The image simulates a Microsoft OneDrive page displaying a file named "Reports.pdf" and a window titled "Error 0x8004de86" with two buttons: “Details” and “How to fix.”

## 4. 3B Agent 端侧防御与检测要点
page-tagger 识别本地 HTML/非微软域名渲染的 OneDrive 报错模态框与剪贴板写入联动；3B Agent 拦截由浏览器切至 PowerShell 粘贴含网络下载指令的交互序列。

## 5. 权威一手信源
- [Trellix: OneDrive Pastejacking Phishing and Downloader Campaign](https://www.trellix.com/blogs/research/onedrive-pastejacking/)
- [Proofpoint: From Clipboard to Compromise PowerShell Self-Pwn](https://www.proofpoint.com/us/blog/threat-insight/clipboard-compromise-powershell-self-pwn)
