---
title: "Mirax MaaS 安卓木马 Meta 广告诱骗、无障碍动态 HTML 覆盖层与 SOCKS5 住宅代理劫持"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "Android"
subtypes: ["A1", "A5", "A6", "A8"]
date: "2026-10-04"
source_vendor: "Cleafy Threat Intelligence"
source_url: "https://www.cleafy.com/cleafy-labs/mirax-a-new-android-rat-turning-infected-devices-into-potential-residential-proxy-nodes"
hop: "Hop 239A-239B"
schema_version: "v2.3"
tags: ["高危权限诱导", "Android", "A1", "A5", "A6", "A8", "Hop239"]
---

# Mirax MaaS 安卓木马 Meta 广告诱骗、无障碍动态 HTML 覆盖层与 SOCKS5 住宅代理劫持

> **平台**：Android ｜ **高危权限诱导子类**：`A1 / A5 / A6 / A8` ｜ **披露日期**：2026-10-04 ｜ **一手来源**：[Mirax: a new Android RAT turning infected devices into potential residential proxy nodes](https://www.cleafy.com/cleafy-labs/mirax-a-new-android-rat-turning-infected-devices-into-potential-residential-proxy-nodes)（Cleafy Threat Intelligence）

## 1. §0 诱骗环节与行为序列

攻击者通过 Meta 信息流广告触达西班牙语区及欧洲逾 20 万账号，诱导侧载伪装应用；安装后诱导开启无障碍服务（Accessibility Services），随即从 C2 动态拉取针对银行应用的 HTML 覆盖层窃取账密，持续记录键盘输入并采集设备锁屏 PIN 长度、图案结构与生物识别状态，同时利用 SOCKS5 协议与 Yamux 多路复用将受害手机转化为持久化住宅代理节点绕过风控。

- **典型诱饵与交互链**：Meta 广告投放诱骗安装 -> 无障碍权限引导开启 -> 动态下发仿冒银行登录 HTML 覆盖层 -> 锁屏 PIN/图案特征外泄与 SOCKS5/Yamux 代理隧道驻留。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 拦截非官方渠道安装包同时声明 BIND_ACCESSIBILITY_SERVICE、SYSTEM_ALERT_WINDOW 与后台长连 SOCKS5/Yamux 代理特征的复合高危组合。 |
| **HSDR（运行时行为检测与阻断）** | 实时监测无障碍服务开启后立即触发全屏 WebView 覆盖层并伴随本地端口/出站多路复用代理隧道建立的行为链，自动触发强阻断。 |
| **page-tagger（界面/语义识别）** | 识别动态注入的银行登录 WebView 覆盖页与宿主应用包名/签名不一致、以及无障碍权限引导页的诱导性视觉布局。 |
| **3B Agent（端侧智能体研判与提示）** | 在用户授权无障碍或切换至金融应用时，结合覆盖层特征与后台异常代理流量进行端侧推理，弹出防远程控屏与防住宅代理劫持警示。 |

## 3. 一手参考来源

- [Mirax: a new Android RAT turning infected devices into potential residential proxy nodes](https://www.cleafy.com/cleafy-labs/mirax-a-new-android-rat-turning-infected-devices-into-potential-residential-proxy-nodes) — Cleafy Threat Intelligence（2026-10-04）
