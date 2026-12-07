---
title: "[事件] Pikabot劫持真实历史邮件线程诱密码解压假发票ZIP运行JS加载DLL"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-51B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球企业"
date: "2024-01"
ui_self_check: "受害者在被劫持的真实历史邮件线程界面，被“查看附件发票/文件”话术诱导输入密码解压 ZIP 并运行 JS/LNK 加载 Pikabot。"
tags:
  - "Hop-51B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Pikabot劫持真实历史邮件线程诱密码解压假发票ZIP运行JS加载DLL

## 0. §四.4 界面诱骗一句话自检
> 受害者在被劫持的真实历史邮件线程界面，被“查看附件发票/文件”话术诱导输入密码解压 ZIP 并运行 JS/LNK 加载 Pikabot。

## 1. 事件摘要与核心载体
Trend Micro 披露 Water Curupira（关联 Black Basta）利用窃取的邮件线程发起逼真回复，诱骗员工用邮件正文密码解压假发票 ZIP 并运行其中 JS/LNK 调用 `rundll32` 加载 Pikabot。

## 2. 端侧交互行为链（4 阶段）
1. 收到插入真实历史邮件线程的回复邮件 → 2. 使用邮件正文提供的密码解压假发票 ZIP → 3. 点击假 OneDrive 链接或包内 JS/LNK 脚本 → 4. 调用 `rundll32` 内存加载 Pikabot DLL。

## 3. 权威披露原话与界面诱骗信号
> The malicious actors who send these emails employ thread-hijacking, a technique where malicious actors use existing email threads

## 4. 3B Agent 端侧防御与检测要点
对历史邮件线程突然附带“解压密码 + 压缩包内脚本/快捷方式”的异常回复保持警惕并禁用脚本双击执行。

## 5. 权威一手信源
- [Trend Micro: Water Curupira Pikabot Thread-Hijacking Campaign](https://www.trendmicro.com/en/research/24/a/a-look-into-pikabot-spam-wave-campaign.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202403_PikaBot_Document0326_BlackSeaNewsChaff_PointEXE_JS_b26eea12|Windows 2024-03 PikaBot 邮件线程劫持载荷 document_03.26.js（填充黑海刻赤海峡新闻报道注释稀释 + MSXML2/ADODB.Stream 拉取巴西失陷站 Point.exe 实样）]]（`2024-03-26` | `Windows` | `b26eea12f033`）
