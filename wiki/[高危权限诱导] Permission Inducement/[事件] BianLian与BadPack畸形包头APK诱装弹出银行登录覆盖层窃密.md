---
title: "[事件] BianLian与BadPack畸形包头APK诱装弹出银行登录覆盖层窃密"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球"
date: "2024-08"
ui_self_check: "受害者在假应用商店或更新页面安装畸形 APK 并授权，随后在弹出高仿银行覆盖层弹窗中输入账号密码遭窃密。"
tags:
  - "Hop-47B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] BianLian与BadPack畸形包头APK诱装弹出银行登录覆盖层窃密

## 0. §四.4 界面诱骗一句话自检
> 受害者在假应用商店或更新页面安装畸形 APK 并授权，随后在弹出高仿银行覆盖层弹窗中输入账号密码遭窃密。

## 1. 事件摘要与核心载体
Bitdefender 2024 年披露逾 9,200 个采用 BadPack 畸形 ZIP 包头的样本（涵盖 BianLian 等银行木马），故意破坏压缩头绕过静态分析，在端侧正常安装后弹出银行登录覆盖层截获凭证与短信。

## 2. 端侧交互行为链（4 阶段）
1. 从假更新页下载畸形封装 APK → 2. 畸形包头绕过部分安全扫描顺利安装 → 3. 诱导授权并在前台弹出银行覆盖层 → 4. 截获输入的账密与短信验证码。

## 3. 权威披露原话与界面诱骗信号
> deliberately corrupt the ZIP headers so that analysis tools fail to open the file

## 4. 3B Agent 端侧防御与检测要点
端侧安装器在安装阶段直接拒绝对 ZIP 目录头异常或被刻意破坏的 APK 进行解析放行。

## 5. 权威一手信源
- [Bitdefender Labs: GhostMap & BadPack Android Malware](https://www.bitdefender.com/en-gb/blog/labs/ghostmap-android)
