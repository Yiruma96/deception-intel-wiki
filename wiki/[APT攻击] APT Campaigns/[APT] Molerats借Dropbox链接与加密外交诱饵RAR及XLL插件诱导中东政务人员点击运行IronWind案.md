---
title: "[APT] Molerats借Dropbox链接与加密外交诱饵RAR及XLL插件诱导中东政务人员点击运行IronWind案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "中东与北非"
date: "2023-11"
hop: "Hop-70A"
ui_self_check: "中东政府机构人员在钓鱼邮件导向的Dropbox云盘下载页或Excel加载项安全提示弹窗及RAR归档窗口中，被审阅中东外交政局简报的话术诱导点击下载并启用XLL加载项或双击伪装文件，触发IronWind下载器驻留。"
---

# [APT] Molerats借Dropbox链接与加密外交诱饵RAR及XLL插件诱导中东政务人员点击运行IronWind案

## 0. §四.4 界面诱骗一句话自检
> 中东政府机构人员在钓鱼邮件导向的Dropbox云盘下载页或Excel加载项安全提示弹窗及RAR归档窗口中，被审阅中东外交政局简报的话术诱导点击下载并启用XLL加载项或双击伪装文件，触发IronWind下载器驻留。

## 1. 事件摘要与核心载体
Proofpoint披露TA402（Molerats / Gaza Cybergang）针对中东与北非政府实体发起高定向鱼叉行动，利用Dropbox云盘链接、Excel加载项（.xll）及RAR压缩包投递外交主题诱饵，诱导目标点击启用加载项或双击运行释放IronWind多功能后门。

## 2. 端侧交互行为链（4 阶段）
1. 向中东政府机构发送涉地区外交局势主题鱼叉邮件与Dropbox下载链接 → 2. 诱导目标在浏览器云盘落地页下载RAR归档或打开伪装Excel加载项 → 3. 受害者在终端双击伪装诱饵或点击允许运行Excel加载项弹窗 → 4. 释放执行IronWind初始访问下载器并拉取后续Shellcode远控载荷

## 3. 权威披露原话与界面诱骗信号
> TA402 utilized three variations of this infection chain—Dropbox links, XLL file attachments, and RAR file attachments—with each variant consistently leading to the download of a DLL

## 4. 3B Agent 端侧防御与检测要点
在政企办公终端默认通过组策略阻止来自互联网区域的Excel XLL加载项运行，并对云盘外链下载的RAR内嵌可执行组件实施沙箱隔离。

## 5. 权威一手信源
- [TA402 Targets Middle East Entities with IronWind Malware | Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/ta402-uses-complex-ironwind-infection-chains-target-middle-east-based-government)
