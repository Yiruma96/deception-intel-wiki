---
title: "三星 Galaxy 应用商店 Browsable Intent 白名单绕过致一键静默安装恶意应用"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "Android"
subtypes: ["A2"]
date: "2022-05-04"
source_vendor: "Reversec Labs (F-Secure)"
source_url: "https://labs.reversec.com/advisories/2022/05/samsung-galaxy-one-tap-install-malicious-application"
hop: "Hop 239A-239B"
schema_version: "v2.3"
tags: ["高危权限诱导", "Android", "A2", "Hop239"]
---

# 三星 Galaxy 应用商店 Browsable Intent 白名单绕过致一键静默安装恶意应用

> **平台**：Android ｜ **高危权限诱导子类**：`A2` ｜ **披露日期**：2022-05-04 ｜ **一手来源**：[Advisory: Samsung Galaxy - One Tap Install Malicious Application](https://labs.reversec.com/advisories/2022/05/samsung-galaxy-one-tap-install-malicious-application)（Reversec Labs (F-Secure)）

## 1. §0 诱骗环节与行为序列

研究人员在 Pwn2Own 2021 针对三星 Galaxy S21 发现，Galaxy App Store 处理来自浏览器的 Browsable Intent 时，仅依赖可被外部伪造的 Intent 字符串参数校验来源是否为 com.sec.android.app.samsungapps，结合一键安装白名单逻辑（isWhiteListAppForOneClick），攻击者可先向商店上传恶意应用并诱导受害者点击钓鱼超链接，实现无需额外安装确认的“一键静默安装”。

- **典型诱饵与交互链**：钓鱼网页诱导点击特制超链接 -> 携带伪造来源 Extra 唤起 Galaxy Store Browsable Intent -> 绕过安装确认一键静默安装恶意 App。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 严格校验应用商店导出 Activity 的调用方 UID/签名，禁止使用客户端可伪造的 Intent Extra 字段判定可信来源。 |
| **HSDR（运行时行为检测与阻断）** | 对由浏览器网页直接拉起应用商店并跳过详情页直接进入静默下载安装态的异常链路实施强制中断。 |
| **page-tagger（界面/语义识别）** | 在浏览器拦截页与商店跳转过渡层识别伪装为领奖、安全检测或系统升级的恶意一键安装诱饵。 |
| **3B Agent（端侧智能体研判与提示）** | 在检测到外部超链接直接触发免确认安装请求时，弹出显式应用包名、开发者与权限风险核对弹窗。 |

## 3. 一手参考来源

- [Advisory: Samsung Galaxy - One Tap Install Malicious Application](https://labs.reversec.com/advisories/2022/05/samsung-galaxy-one-tap-install-malicious-application) — Reversec Labs (F-Secure)（2022-05-04）
