---
title: "NVISO Cabassous 与 FluBot 安卓木马 MyAccessibilityService 覆盖层与短信蠕虫链路剖析"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "Android"
subtypes: ["A1", "A5", "A7"]
date: "2021-04-19"
source_vendor: "NVISO Labs"
source_url: "https://blog.nviso.eu/2021/04/19/how-to-analyze-mobile-malware-a-cabassous-flubot-case-study/"
hop: "Hop 239A-239B"
schema_version: "v2.3"
tags: ["高危权限诱导", "Android", "A1", "A5", "A7", "Hop239"]
---

# NVISO Cabassous 与 FluBot 安卓木马 MyAccessibilityService 覆盖层与短信蠕虫链路剖析

> **平台**：Android ｜ **高危权限诱导子类**：`A1 / A5 / A7` ｜ **披露日期**：2021-04-19 ｜ **一手来源**：[How to analyze mobile malware: a Cabassous/FluBot Case study - NVISO Labs](https://blog.nviso.eu/2021/04/19/how-to-analyze-mobile-malware-a-cabassous-flubot-case-study/)（NVISO Labs）

## 1. §0 诱骗环节与行为序列

NVISO 对伪装包裹追踪与常见应用包名的 Cabassous/FluBot 家族进行逆向剖析，还原其四大核心恶意模块协作链：通过短信钓鱼诱骗侧载后，由 IntentStarter 持续拉起系统设置诱骗开启 MyAccessibilityService，随后借无障碍自授默认短信与后台权限，调用 BrowserActivity 对银行应用弹出仿冒覆盖层窃取凭证，并由 ComposeSMSActivity 批量向通讯录群发钓鱼短信实现蠕虫式扩散。

- **典型诱饵与交互链**：快递追踪钓鱼短信诱骗安装 -> IntentStarter 强制跳转诱导开启 MyAccessibilityService -> BrowserActivity 银行覆盖窃密 + ComposeSMSActivity 短信群发扩散。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 提取 MyAccessibilityService、IntentStarter 与 ComposeSMSActivity 组合结构特征及 DGA/短信模板静态指标。 |
| **HSDR（运行时行为检测与阻断）** | 阻断恶意进程循环拉起无障碍设置页（抗退出锁屏式诱导）及获权后高频批量调用短信发送接口的行为。 |
| **page-tagger（界面/语义识别）** | 识别仿冒快递查询的侧载落地页及无障碍权限强引导弹窗，打断初次授权环节。 |
| **3B Agent（端侧智能体研判与提示）** | 关联短时间内通讯录读取、默认短信/无障碍授权与异常外发短信爆发特征，实施端侧一键隔离。 |

## 3. 一手参考来源

- [How to analyze mobile malware: a Cabassous/FluBot Case study - NVISO Labs](https://blog.nviso.eu/2021/04/19/how-to-analyze-mobile-malware-a-cabassous-flubot-case-study/) — NVISO Labs（2021-04-19）
