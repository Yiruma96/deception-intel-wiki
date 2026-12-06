---
title: "[事件] GriftHorse逾两百款实用工具狂弹中奖通知诱导输入手机号触发高额月租暗扣案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "全球（逾70个国家与地区）"
date: "2021-09"
hop: "Hop-71B"
ui_self_check: "受害者在手机系统通知栏与自动跳转的母语高仿领奖网页界面，被每小时至少五次的恭喜中奖请立即领取弹窗轰炸及输入手机号核验领奖资格的话术诱骗提交号码，导致被绑定每月逾30欧元的运营商高额增值订阅。"
---

# [事件] GriftHorse逾两百款实用工具狂弹中奖通知诱导输入手机号触发高额月租暗扣案

## 0. §四.4 界面诱骗一句话自检
> 受害者在手机系统通知栏与自动跳转的母语高仿领奖网页界面，被每小时至少五次的恭喜中奖请立即领取弹窗轰炸及输入手机号核验领奖资格的话术诱骗提交号码，导致被绑定每月逾30欧元的运营商高额增值订阅。

## 1. 事件摘要与核心载体
Zimperium揭露波及逾70国超千万台设备的GriftHorse欺诈木马，藏身心率监测、翻译与扫码等200余款商店应用。安装后每小时至少五次狂弹中奖通知，按IP归属跳转母语领奖页诱导输入手机号，触发每月超30欧元话费暗扣。

## 2. 端侧交互行为链（4 阶段）
1. 使用Apache Cordova框架批量开发逾200款实用工具上架商店规避静态查杀 → 2. 应用启动后以每小时不少于五次的频率在通知栏狂弹中奖待领取弹窗 → 3. 用户点击通知后按IP地理位置跳转对应母语的高仿领奖页诱导输入手机号 → 4. 提交至高价WAP增值短信计费网关每月自动从话费账单扣除逾30欧元

## 3. 权威披露原话与界面诱骗信号
> the victim is bombarded with alerts on the screen letting them know they had won a prize and needed to claim it immediately. These pop ups reappear no less than five times per hour

## 4. 3B Agent 端侧防御与检测要点
切勿在任何弹窗中奖页面输入手机号码，端侧安全智能体应结合应用后台高频通知轰炸特征与混合容器内嵌WAP增值计费网关跳转实施阻断。

## 5. 权威一手信源
- [GriftHorse Android Trojan Steals Millions from Over 10 Million Victims Globally | Zimperium](https://zimperium.com/blog/grifthorse-android-trojan-steals-millions-from-over-10-million-victims-globally)
