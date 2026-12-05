---
title: "[事件] BrasDex巴西假银行升级界面Santander Atualizacao诱开无障碍自动转PIX"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "巴西"
date: "2023-05"
ui_self_check: "受害者在假 \"Santander Atualização\" 或系统设置界面，被更新话术诱导开启无障碍服务，致 PIX 遭自动转账。"
tags:
  - "Hop-47B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] BrasDex巴西假银行升级界面Santander Atualizacao诱开无障碍自动转PIX

## 0. §四.4 界面诱骗一句话自检
> 受害者在假 "Santander Atualização" 或系统设置界面，被更新话术诱导开启无障碍服务，致 PIX 遭自动转账。

## 1. 事件摘要与核心载体
ThreatFabric 披露巴西首个全自动转账木马 BrasDex，伪装为银行安全升级界面（如 "Santander Atualização"），诱导开启无障碍后在后台记录击键并自动发起 PIX 划款。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼页面诱导下载仿冒银行更新 APK → 2. 弹出假银行升级提示诱开无障碍 → 3. 后台键盘记录网银凭据 → 4. ATS 引擎自动发起 PIX 转账。

## 3. 权威披露原话与界面诱骗信号
> Santander Atualização

## 4. 3B Agent 端侧防御与检测要点
银行更新仅通过官方应用商店进行，端侧拦截非官方包名使用银行品牌弹窗诱导开启无障碍。

## 5. 权威一手信源
- [ThreatFabric: BrasDex Brazilian ATS Android Banker](https://www.threatfabric.com/blogs/double-trouble-in-latam)
