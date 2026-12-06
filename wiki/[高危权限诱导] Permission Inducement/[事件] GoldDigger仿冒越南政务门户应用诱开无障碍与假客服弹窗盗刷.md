---
title: "[事件] GoldDigger仿冒越南政务门户应用诱开无障碍与假客服弹窗盗刷"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-52A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "越南/泰国"
date: "2023-10"
ui_self_check: "受害者在仿冒应用商店下载页与假冒越南政务及电力门户App界面中，被启用服务授权提示及“账户状态异常、请联系银行客服解冻”的恐吓弹窗诱导，开启无障碍权限并点击假客服语音按钮或在伪造网银覆盖层中输入凭证。"
tags:
  - "Hop-52A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] GoldDigger仿冒越南政务门户应用诱开无障碍与假客服弹窗盗刷

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒应用商店下载页与假冒越南政务及电力门户App界面中，被启用服务授权提示及“账户状态异常、请联系银行客服解冻”的恐吓弹窗诱导，开启无障碍权限并点击假客服语音按钮或在伪造网银覆盖层中输入凭证。

## 1. 事件摘要与核心载体
Group-IB 披露针对越南逾 50 家金融机构的 GoldDigger 及 GoldDiggerPlus 木马：借高仿商店投递假政务与电力应用诱开无障碍权限，并释放内置客服模块拦截真银行启动，弹出账户异常保护模式弹窗诱导连线假客服及输入网银凭证。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼短信跳转高仿商店网页诱导开启未知来源并侧载假政务门户 APK → 2. 首次启动展示本地化政务界面并弹窗诱导在系统设置开启无障碍权限 → 3. 内置客服子包拦截真银行启动并弹出账户异常假告警框 → 4. 诱导点击联系客服接入实时语音社工或在伪造网银页面输入账号密码。

## 3. 权威披露原话与界面诱骗信号
> Your bank account is in an unusual state. The protected mode is switched on. You can contact the bank customer service to unfreeze your account.

## 4. 3B Agent 端侧防御与检测要点
page-tagger 识别侧载政务类应用索取无障碍权限及“账户异常解冻/联系客服”阻塞弹窗语义；3B Agent 结合 SG 监控模拟点击自授权与抢占金融包名前台栈顶行为并阻断。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Ajina_MyGovUZ_UzbekGov_A11y_SMS_202612_df42eaee|Android 2026-12 Ajina 仿乌兹别克国家政务门户 MyGov.uz（SDK 34 + MT Manager 混淆无障碍短信劫持实样）]]（`df42eaeee459`，`Android`，永久落盘验证）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `GoldDigger` / `org.swmuv.cfikb` | `2de18464e34b76e9...` | 伪装 `Avianca` 航空却残留简体中文校验提示 + 路径穿越型 `res/xml/..xml` 混淆 + `isAccessibilityTool=true` 与增强网页无障碍 | [查看完整逆向](./samples/%5Bsample%5D%20GoldDigger_org.swmuv.cfikb_2de18464.md) |

## 5. 权威一手信源
- [Group-IB: Dissecting Android Trojan GoldDigger](https://www.group-ib.com/blog/golddigger-fraud-matrix/)
- [Group-IB: GoldFactory & GoldDiggerPlus Analysis](https://www.group-ib.com/blog/goldfactory-ios-trojan/)
- [`[sample] GoldDigger_IKD_com.zam.tquroa_c3d528b3.md`](./samples/%5Bsample%5D%20GoldDigger_IKD_com.zam.tquroa_c3d528b3.md) — 2025-04 印尼官方数字身份证 IKD 实测（3D 人脸活体视频骗录 `detect_face_*` + `close_baac_pin_catch_window` + 明文中文校验串泄露 + `U+2064` 不可见别名 + `[.yk3]` 密文）
- [GoldDigger (`com.plofy.aow` / `c036132c`) — 2025-03 冒充菲律宾国家政务eGOVph+[.yvb]加密串与简体中文校验串泄露实测逆向](samples/[sample]%20GoldDigger_eGOVph_com.plofy.aow_c036132c.md)
