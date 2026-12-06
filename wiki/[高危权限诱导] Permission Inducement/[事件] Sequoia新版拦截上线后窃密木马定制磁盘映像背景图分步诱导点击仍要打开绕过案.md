---
title: "[事件] Sequoia新版拦截上线后窃密木马定制磁盘映像背景图分步诱导点击仍要打开绕过案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-09"
hop: "Hop-82B"
ui_self_check: "受害者在挂载的伪装破解软件磁盘映像窗口中，被分步截图话术诱导前往系统设置的隐私与安全性面板点击仍要打开并输入管理员密码，从而绕过新版Gatekeeper拦截运行窃密木马。"
---

# [事件] Sequoia新版拦截上线后窃密木马定制磁盘映像背景图分步诱导点击仍要打开绕过案

## 0. §四.4 界面诱骗一句话自检
> 受害者在挂载的伪装破解软件磁盘映像窗口中，被分步截图话术诱导前往系统设置的隐私与安全性面板点击仍要打开并输入管理员密码，从而绕过新版Gatekeeper拦截运行窃密木马。

## 1. 事件摘要与核心载体
苹果在Sequoia系统收紧右键打开豁免后，AMOS等窃密黑产迅速升级恶意磁盘映像内置背景向导，通过高亮箭头截图教用户进入系统设置点击仍要打开强行放行未公证木马。

## 2. 端侧交互行为链（4 阶段）
1. 诱导下载伪装破解应用的恶意磁盘映像 → 2. 挂载窗口背景图展示进入隐私与安全性设置的分步截图 → 3. 受害者按指引点击仍要打开并输入系统密码豁免拦截 → 4. 窃密载荷静默运行并外传本地敏感凭据与钱包数据

## 3. 权威披露原话与界面诱骗信号
> Forcing the install using the Open Anyway option

## 4. 3B Agent 端侧防御与检测要点
端侧检测智能体应关联挂载卷背景图的设置引导视觉特征与隐私面板人工豁免动作，在未公证程序获批启动前阻断凭据读取。

## 5. 权威一手信源
- [An MDR Analysis of the AMOS Stealer Campaign Targeting macOS via Cracked Apps - Trend Micro](https://www.trendmicro.com/en/research/25/i/an-mdr-analysis-of-the-amos-stealer-campaign.html)
- [How to fix macOS cannot verify that this app is free from malware - Moonlock](https://moonlock.com/macos-cannot-verify-this-app-is-free-from-malware-error)
