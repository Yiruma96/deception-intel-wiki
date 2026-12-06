---
title: "[事件] Marcher借虚假Flash更新页侧载并弹出高仿网银与支付覆盖层"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-58A"
region: "欧洲/全球（奥地利、德国等）"
date: "2017-06"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-58A"
  - "端侧界面诱骗"
---

# [事件] Marcher借虚假Flash更新页侧载并弹出高仿网银与支付覆盖层

## 0. §四.4 界面诱骗一句话自检

> 受害者在假冒Adobe Flash更新与银行安全组件下载页被诱导侧载安装，随后在打开网银与PayPal等应用时被高仿登录及绑卡覆盖层诱导提交账户凭据与信用卡信息。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58A` ｜ **活跃地区**：欧洲/全球（奥地利、德国等） ｜ **时间**：`2017-06`
- **核心摘要**：Marcher银行木马通过钓鱼短信或邮件伪造Adobe Flash更新与银行安全应用下载页，诱导关闭未知来源限制并安装，在受害者打开目标金融应用时弹出假登录与信用卡覆盖层窃取凭据。

## 2. 端侧用户诱导行为链（四步法）

1. 通过钓鱼短信或邮件引导访问假Flash更新或假银行安全应用页 → 2. 诱导开启未知来源安装并授予多项敏感权限 → 3. 隐藏桌面图标并在后台监测目标金融与支付应用启动 → 4. 瞬间弹出高仿登录框与信用卡验证覆盖层窃取凭据

## 3. 一手通报与诱骗话术原话

> When the user opens any of the targeted apps, the malware will quickly overlay a fake login page, which lures the victim into supplying user credentials.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

禁止从浏览器或短信链接侧载更新包，并在端侧对覆盖于银行及支付应用之上的未知悬浮窗口实施强隔离与拦截。

## 5. 一手核验信源

1. [Credential phishing and an Android banking Trojan combine in Austrian mobile attacks - Proofpoint](https://www.proofpoint.com/us/threat-insight/post/credential-phishing-and-android-banking-trojan-combine-austrian-mobile-attacks)
2. [New Android Marcher Trojan Masquerades as Flash Update - Infosecurity Magazine (quoting Zscaler)](https://www.infosecurity-magazine.com/news/android-marcher-trojan-masquerades/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Cerberus_FlashPlayer_10Perms_NoDisplayAOSP_728a6ea4|[sample] Android_Cerberus_FlashPlayer_10Perms_NoDisplayAOSP_728a6ea4（Cerberus仅10权限极简银行木马Flash Player：泄露AOSP密钥+多枚空标题NoDisplay隐身Activity+无描述无障碍与加密二阶段载荷）]]（`sha256:728a6ea44aab` · 本地实样已落盘）
