---
title: "NVISO 比利时金融定向安卓银行木马无障碍覆盖层、点击劫持与防采集属性绕过"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "Android"
subtypes: ["A1", "A5"]
date: "2021-05-11"
source_vendor: "NVISO Labs"
source_url: "https://blog.nviso.eu/2021/05/11/new-malware-family-now-also-targets-belgian-financial-apps/"
hop: "Hop 239A-239B"
schema_version: "v2.3"
tags: ["高危权限诱导", "Android", "A1", "A5", "Hop239"]
---

# NVISO 比利时金融定向安卓银行木马无障碍覆盖层、点击劫持与防采集属性绕过

> **平台**：Android ｜ **高危权限诱导子类**：`A1 / A5` ｜ **披露日期**：2021-05-11 ｜ **一手来源**：[New mobile malware family now also targets Belgian financial apps - NVISO Labs](https://blog.nviso.eu/2021/05/11/new-malware-family-now-also-targets-belgian-financial-apps/)（NVISO Labs）

## 1. §0 诱骗环节与行为序列

NVISO 分析了定向攻击比利时金融应用的安卓银行木马家族：样本通过社工诱导获取无障碍服务与覆盖层权限，并综合运用三种覆盖手法——不可交互透明层透传点击的 Tapjacking、精准对齐控件的字段级覆盖，以及全屏 WebView 仿冒登录页。报告同时验证了常见防线失效原因：无障碍服务可直接无视 importantForAccessibility=no 与 FLAG_SECURE，并通过自动化操作关闭 Android O 引入的“应用正在覆盖其他应用”系统通知提示。

- **典型诱饵与交互链**：社工诱骗开启无障碍与悬浮窗 -> 检测目标银行 App 前台启动 -> 全屏 WebView 覆盖窃密并自动关闭系统覆盖告警通知。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 检测样本对 AccessibilityService 与 SYSTEM_ALERT_WINDOW 的联合声明及针对系统通知设置页面的自动点击脚本。 |
| **HSDR（运行时行为检测与阻断）** | 通过 AccessibilityManager 核查已启用无障碍服务白名单，阻断非可信无障碍服务关闭系统悬浮窗警告通知。 |
| **page-tagger（界面/语义识别）** | 对比银行原生界面结构与全屏 WebView 覆盖层特征，识别字段对齐式局部覆盖与全屏仿冒登录页。 |
| **3B Agent（端侧智能体研判与提示）** | 在金融登录流程中主动感知高风险无障碍服务与覆盖窗口共存状态，及时冻结交易输入并提示排查。 |

## 3. 一手参考来源

- [New mobile malware family now also targets Belgian financial apps - NVISO Labs](https://blog.nviso.eu/2021/05/11/new-malware-family-now-also-targets-belgian-financial-apps/) — NVISO Labs（2021-05-11）
