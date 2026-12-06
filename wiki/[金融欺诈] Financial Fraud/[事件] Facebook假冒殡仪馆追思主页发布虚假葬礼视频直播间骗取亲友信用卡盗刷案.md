---
title: "[事件] Facebook假冒殡仪馆追思主页发布虚假葬礼视频直播间骗取亲友信用卡盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "欧美与全球"
date: "2024-09"
hop: "Hop-77A"
ui_self_check: "逝者亲友在社交平台假冒追思群组跳转的山寨葬礼视频直播间注册界面中，被远程观看追思仪式需先完成小额付费验证的话术诱导，输入信用卡号与安全码导致资金被盗刷。"
---

# [事件] Facebook假冒殡仪馆追思主页发布虚假葬礼视频直播间骗取亲友信用卡盗刷案

## 0. §四.4 界面诱骗一句话自检
> 逝者亲友在社交平台假冒追思群组跳转的山寨葬礼视频直播间注册界面中，被远程观看追思仪式需先完成小额付费验证的话术诱导，输入信用卡号与安全码导致资金被盗刷。

## 1. 事件摘要与核心载体
诈骗团伙抓取公开讣告盗用逝者照片建立假冒追思主页，发布伪造葬礼视频直播外链，诱导悲痛亲友在山寨直播间付费墙注册框输入信用卡全套信息并实施异地盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 抓取公开讣告盗用逝者遗像创建社交追思群组 → 2. 标注真实葬礼时间并挂载新注册的山寨直播链接 → 3. 弹出虚假直播间门槛要求完成小额信用卡验证 → 4. 窃取亲友输入的信用卡信息并实施持续盗刷

## 3. 权威披露原话与界面诱骗信号
> Scammers are flooding Facebook with groups that purport to offer video streaming of funeral services for the recently deceased. Friends and family who follow the links for the streaming services are then asked to cough up their credit card information.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体检测社交讣告外链的新注册域名与异常付费墙特征，实时拦截在追思直播页面索取信用卡的钓鱼收银台。

## 5. 权威一手信源
- [Scam Funeral Streaming Groups Thrive on Facebook - Krebs on Security](https://krebsonsecurity.com/2024/09/scam-funeral-streaming-groups-thrive-on-facebook/)
- [Scammers impersonate funeral home staff to prey on mourning families - FTC](https://www.ftc.gov/business-guidance/blog/2023/06/scammers-impersonate-funeral-home-staff-prey-mourning-families-can-it-get-any-lower)
