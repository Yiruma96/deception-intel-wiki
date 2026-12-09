---
title: "三星 KNOX UniversalMDMClient 自定义 smdm 协议 URI 半修复漏洞致静默安装恶意 APK"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "Android"
subtypes: ["A2"]
date: "2014-11-11"
source_vendor: "Quarkslab"
source_url: "https://blog.quarkslab.com/abusing-samsung-knox-to-remotely-install-a-malicious-application-story-of-a-half-patched-vulnerability.html"
hop: "Hop 239A-239B"
schema_version: "v2.3"
tags: ["高危权限诱导", "Android", "A2", "Hop239"]
---

# 三星 KNOX UniversalMDMClient 自定义 smdm 协议 URI 半修复漏洞致静默安装恶意 APK

> **平台**：Android ｜ **高危权限诱导子类**：`A2` ｜ **披露日期**：2014-11-11 ｜ **一手来源**：[Abusing Samsung KNOX to remotely install a malicious application: story of a half patched vulnerability - Quarkslab's blog](https://blog.quarkslab.com/abusing-samsung-knox-to-remotely-install-a-malicious-application-story-of-a-half-patched-vulnerability.html)（Quarkslab）

## 1. §0 诱骗环节与行为序列

三星设备默认预装的 KNOX UniversalMDMClient 组件注册了自定义浏览器 URI 协议 smdm://。用户一旦在网页或钓鱼消息中被诱导点击特制 smdm:// 链接，系统即唤起 LaunchActivity 解析远端参数并借由预装 MDM 特权静默下载安装任意恶意 APK；即便首轮补丁限定仅允许更新同包名同签名应用，仍暴露了预装高权 URI 入口缺乏强来源鉴权与用户显式安装确认的经典边界风险。

- **典型诱饵与交互链**：网页或短信诱骗点击 smdm:// 链接 -> 唤起 UniversalMDMClient LaunchActivity -> 绕过标准未知来源安装确认实现静默应用下发。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 全面排查预装 MDM 与系统应用注册的自定义 BROWSABLE Scheme，禁止直接响应外部不可信 URI 执行静默安装。 |
| **HSDR（运行时行为检测与阻断）** | 监控浏览器或第三方应用通过自定义 URI 唤起系统安装器/MDM 客户端并触发静默 APK 落盘安装的行为。 |
| **page-tagger（界面/语义识别）** | 识别钓鱼页中隐藏或伪装为系统更新/安全升级按钮的自定义协议跳转链接（smdm:// 等）。 |
| **3B Agent（端侧智能体研判与提示）** | 在任何非应用商店渠道触发高权静默安装流程前，强制拉起二次确认并核验包签名与来源域名。 |

## 3. 一手参考来源

- [Abusing Samsung KNOX to remotely install a malicious application: story of a half patched vulnerability - Quarkslab's blog](https://blog.quarkslab.com/abusing-samsung-knox-to-remotely-install-a-malicious-application-story-of-a-half-patched-vulnerability.html) — Quarkslab（2014-11-11）
