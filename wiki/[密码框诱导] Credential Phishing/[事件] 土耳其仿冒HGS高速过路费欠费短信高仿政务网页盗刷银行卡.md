---
title: "[事件] 土耳其仿冒HGS高速过路费欠费短信高仿政务网页盗刷银行卡"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-64A"
region: "土耳其"
date: "2026-03"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-64A"
  - "端侧界面诱骗"
---

# [事件] 土耳其仿冒HGS高速过路费欠费短信高仿政务网页盗刷银行卡

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿土耳其HGS高速收费或政务机构网页，被存在未缴HGS高速过路费欠款的话术诱导输入个人身份信息、银行卡号及安全验证码。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64A` ｜ **活跃地区**：土耳其 ｜ **时间**：`2026-03`
- **核心摘要**：土耳其警察总局EGM发布反诈预警，不法分子群发谎称存在未缴HGS高速过路费欠款的钓鱼短信，诱导车主点击链接进入高仿公共机构缴费网页，套取银行卡、信用卡及个人信息实施盗刷。

## 2. 端侧用户诱导行为链（四步法）

1. 诈骗者向车主群发声称存在未缴HGS过路费欠款的钓鱼短信 → 2. 诱导点击短信内可疑链接跳转高仿公共机构与HGS缴费网页 → 3. 页面以逾期罚款或法律追责施压要求在线填卡结清欠费 → 4. 窃取受害者银行卡与信用卡信息及验证码完成未授权扣款

## 3. 一手通报与诱骗话术原话

> Ödenmemiş HGS borcunuz bulunmaktadır, hediye çeki kazandınız gibi içeriklerin oltalama amaçlı olabileceğini unutmayınız.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿点击短信中的HGS欠费催缴链接，应直接通过官方e-Devlet政务门户或PTT正规渠道查询过路费账单。

## 5. 一手核验信源

1. [Emniyetten vatandaşlara siber dolandırıcılık uyarısı (Anadolu Ajansı / EGM)](https://www.aa.com.tr/tr/gundem/emniyetten-vatandaslara-siber-dolandiricilik-uyarisi/3882863)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_BankBot_2023CordovaAktifEdiniz_1bdb7b83|[sample] Android_BankBot_2023CordovaAktifEdiniz_1bdb7b83（2023 BankBot 14权限Cordova壳Asistan：土语祈使句Aktif Ediniz同时冒充无障碍与设备管理员标签）]]（`sha256:1bdb7b83f396` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Cerberus_2023Turkish1WordDelta_5362c410|[sample] Android_Cerberus_2023Turkish1WordDelta_5362c410（2023 Cerberus土耳其假系统更新：应用名与服务名一词微差规避同名检测+大量空标题Theme.NoDisplay）]]（`sha256:5362c4101f15` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_BankBot_2024TurkishEDevlet_9cdd0b82|[sample] Android_BankBot_2024TurkishEDevlet_9cdd0b82（2024 BankBot冒充土耳其国家政务门户e-Devlet Kapısı：服务名伪装Google Play Hizmetleri+无用算术循环反分析）]]（`sha256:9cdd0b8226d5` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_TurkishDynobil_NPCertBanker_836cf40f|[sample] Android_TurkishDynobil_NPCertBanker_836cf40f（土耳其汽车检测品牌Dynobil 73620同源银行木马：南京NP管理器证书+无障碍手势+VPN+设备锁）]]（`sha256:836cf40fff80` · 本地实样已落盘）
- [[samples/[sample] Android_TurkishInatTV_A11yVpnBanker_5e0eb996|[sample] Android_TurkishInatTV_A11yVpnBanker_5e0eb996（土耳其热门影视马甲İnat TV银行木马：泄露AOSP测试密钥+无障碍手势自动点击+VPN+设备管理员锁机）]]（`sha256:5e0eb996bb8b` · 本地实样已落盘）
