---
title: "[事件] Smishing Triad仿冒Apple iCloud移除设备页套取失窃手机Apple ID"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球/19万域名"
date: "2025-10"
ui_self_check: "受害者在仿 iCloud 移除设备页，被“找回/验证设备”短信诱导输入 Apple ID 账密致丢失手机解锁。"
tags:
  - "Hop-48B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Smishing Triad仿冒Apple iCloud移除设备页套取失窃手机Apple ID

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿 iCloud 移除设备页，被“找回/验证设备”短信诱导输入 Apple ID 账密致丢失手机解锁。

## 1. 事件摘要与核心载体
Unit 42 2025 年 10 月披露关联 19.4 万个 FQDN 的大型短信钓鱼网，其中消费电子登录仿冒达 5,078 个（如 `icloud.com-remove-device[.]top`），专门向失窃 iPhone 机主发送定位发现短信骗取解锁密码。

## 2. 端侧交互行为链（4 阶段）
1. 失窃 iPhone 机主收到“您的设备已定位”钓鱼短信 → 2. 点击仿冒 iCloud 域名链接 → 3. 在高仿 Apple ID 登录与移除设备页输入账密 → 4. 攻击者解除激活锁洗白转卖手机。

## 3. 权威披露原话与界面诱骗信号
> Using our multi-faceted intelligence framework, we found a total of 194,345 fully qualified domain names (FQDNs) across 136,933 root domains associated with this campaign.

## 4. 3B Agent 端侧防御与检测要点
手机丢失后收到任何声称“已定位请点击查看”的短信 100% 为解锁钓鱼，仅通过官方 `icloud.com` 核实。

## 5. 权威一手信源
- [Unit 42: The Smishing Deluge Global Campaign (iCloud)](https://unit42.paloaltonetworks.com/global-smishing-campaign/)
