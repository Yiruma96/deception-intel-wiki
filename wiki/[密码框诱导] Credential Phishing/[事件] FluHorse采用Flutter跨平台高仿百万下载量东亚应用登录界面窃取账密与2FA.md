---
title: "[事件] FluHorse采用Flutter跨平台高仿百万下载量东亚应用登录界面窃取账密与2FA"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-57-Daily"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "中国台湾/越南/东亚"
date: "2023-05"
ui_self_check: "受害者在邮件链接诱导侧载的基于Flutter开发的仿冒知名高速通行与金融应用登录界面，被像素级复刻的官方登录表单诱导输入账号密码与银行卡信息并被后台截取2FA短信。"
tags:
  - "Hop-57-Daily"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] FluHorse采用Flutter跨平台高仿百万下载量东亚应用登录界面窃取账密与2FA

## 0. §四.4 界面诱骗一句话自检
> 受害者在邮件链接诱导侧载的基于Flutter开发的仿冒知名高速通行与金融应用登录界面，被像素级复刻的官方登录表单诱导输入账号密码与银行卡信息并被后台截取2FA短信。

## 1. 事件摘要与核心载体
Check Point Research 披露专攻东亚市场的安卓恶意软件 FluHorse：攻击者借助知名机构邮件引流，使用 Google Flutter 跨平台框架完整复刻当地超百万下载量的热门应用（如台湾 ETC 与越南知名银行/交通应用）登录 UI，利用 Flutter 独立虚拟机特性长期逃逸传统静态查杀，在界面套取账密并拦截双因素验证码。

## 2. 端侧交互行为链（4 阶段）
1. 通过冒充高信誉机构的钓鱼邮件投递仿冒百万下载量热门应用的下载链接 → 2. 诱导安卓用户侧载基于 Flutter 框架开发的克隆应用绕过传统查杀 → 3. 前台呈现 1:1 高仿登录与缴费表单诱骗受害者提交账密与支付信息 → 4. 后台静默拦截运营商下发的 2FA 短信验证码回传攻击者完成盗刷。

## 3. 权威披露原话与界面诱骗信号
> The malware features several malicious Android applications that mimic legitimate applications, most of which have more than 1,000,000 installs. These malicious apps steal the victims' credentials and Two-Factor Authentication (2FA) codes.

## 4. 3B Agent 端侧防御与检测要点
端侧强化 Flutter 自绘引擎（`libflutter.so`）应用的包名/签名证书校验，结合视觉截图与 OCR 检测克服传统 XML 视图树无法解析 Flutter 控件的盲区。

### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `FluHorse` / `com.dsfdgfd.sdfsdf` | `0a577ee60ca676e4...` | Flutter AOT 自绘（`libapp.so` 3.52 MB）+ 零无障碍仅 7 权限 + 实测提取 `sms_flutter/api/login.dart`、`webifrview.dart` 与 `IncomingSmsReceiver` 2FA 拦截 | [查看完整逆向](./samples/%5Bsample%5D%20FluHorse_com.dsfdgfd.sdfsdf_0a577ee6.md) |

## 5. 权威一手信源
- [Check Point Research: Eastern Asian Android Assault - FluHorse](https://research.checkpoint.com/2023/eastern-asian-android-assault-fluhorse/)
