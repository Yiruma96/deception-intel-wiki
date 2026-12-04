---
title: "[事件] Konfety双生恶意应用畸形压缩包头规避检测与广告劫持"
schema_version: "2.2"
hop: "Hop-33A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球"
date: "2025-02"
tactics: ["Defense Evasion", "Impact"]
tags:
  - "Hop-33A"
  - "RealWorldCase"
---

# [事件] Konfety双生恶意应用畸形压缩包头规避检测与广告劫持

## 1. 事件摘要与核心载体
HUMAN 与 Zimperium 2025 年披露 Konfety 行动利用 250 余款“双生应用（Evil Twin）”模式，在官方商店上架无害诱饵版、在第三方渠道分发同包名恶意版，并采用畸形 ZIP 压缩包头规避自动化解析与查杀。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者同时维护官方商店正常诱饵应用与第三方广告渠道的同包名恶意版 → 2. 经恶意广告重定向诱导用户侧载畸形封装的恶意 APK → 3. 畸形压缩头令常规分析工具失效，但系统仍可解析安装 → 4. 安装后隐藏图标并劫持浏览器、推送全屏欺诈广告与钓鱼页面。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字广告文本（以免费工具与小游戏广告跳转为主）。

## 4. 3B Agent 端侧防御与检测要点
禁止经浏览器广告直接侧载安装 APK；端侧安装器严格校验 ZIP 结构合规性与签名一致性，阻断异常封装安装包。

## 5. 权威一手信源
- [HUMAN Security: Konfety Evil Twin Evasion Operation](https://www.humansecurity.com/newsroom/human-discovers-konfety-ad-fraud-operation-wielding-novel-evil-twin-evasion-method/)
- [Zimperium: Konfety Returns With New Evasion Techniques](https://zimperium.com/blog/konfety-returns-classic-mobile-threat-with-new-evasion-techniques)
