---
title: "[事件] SoumniBot韩国安卓银行木马利用畸形Manifest清单混淆绕过静态查杀"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-42A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "韩国"
date: "2024-04"
tactics: ["Defense Evasion", "Collection"]
tags:
  - "Hop-42A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] SoumniBot韩国安卓银行木马利用畸形Manifest清单混淆绕过静态查杀

## 1. 事件摘要与核心载体
卡巴斯基 2024 年 4 月披露定向攻击韩国 Android 网银用户的 SoumniBot：通过构造畸形 AndroidManifest 解析缺陷实现清单混淆规避静态分析，安装后弹“应用不可用将移除”假提示隐藏图标，经 MQTT 回连并定向窃取 `/NPKI/yessign` 韩国银行数字证书与短信。

## 2. 端侧交互行为链（4 阶段）
1. 诱骗安装采用畸形 Manifest 混淆绕过常规安全查杀的恶意 APK → 2. 启动后弹出“不可用即将移除”假提示并隐藏桌面图标麻痹用户 → 3. 后台通过 MQTT 协议连接控制端 → 4. 定向搜刮外部存储中的韩国银行数字证书、短信、相册与联系人。

## 3. 权威披露原话与诱骗信号
> The developers of SoumniBot unfortunately succeeded due to insufficiently strict validations in the Android manifest parser code.

## 4. 3B Agent 端侧防御与检测要点
端侧安装器严格校验 APK 清单文件结构合规性，阻断异常畸形 Manifest 封装及安装后立即隐藏图标读取证书目录的行为。

## 5. 权威一手信源
- [Kaspersky Securelist: SoumniBot Obfuscates App Manifest](https://securelist.com/soumnibot-android-banker-obfuscates-app-manifest/112334/)
