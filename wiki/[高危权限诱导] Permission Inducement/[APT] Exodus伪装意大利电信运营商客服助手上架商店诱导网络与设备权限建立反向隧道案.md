---
title: "[APT] Exodus伪装意大利电信运营商客服助手上架商店诱导网络与设备权限建立反向隧道案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "意大利"
date: "2019-03"
hop: "Hop-85A"
ui_self_check: "受害者在官方应用商店下载伪装成移动运营商客服支持与套餐优化的意大利语应用，在服务核验界面被诱导批准录音、定位与网络控制权限。"
---

# [APT] Exodus伪装意大利电信运营商客服助手上架商店诱导网络与设备权限建立反向隧道案

## 0. §四.4 界面诱骗一句话自检
> 受害者在官方应用商店下载伪装成移动运营商客服支持与套餐优化的意大利语应用，在服务核验界面被诱导批准录音、定位与网络控制权限。

## 1. 事件摘要与核心载体
意大利监控软件Exodus（eSurvAgent）在三年间将25款伪装成电信运营商官方服务助手的应用上架Google Play商店，受害者按套餐核验界面提示授予敏感设备与网络权限后，一阶段加载器静默拉取Exodus Two核心载荷并建立加密隧道与本地反向Shell通道，窃取社交记录、通话录音与Wi-Fi凭据。

## 2. 端侧交互行为链（4 阶段）
1. 伪装意大利本地移动运营商官方客服助手上架Google Play商店 → 2. 借SIM卡套餐核验界面诱导用户点击同意多项运行时设备与网络权限 → 3. 后台静默拉取二阶段载荷与本地提权模块获取全盘应用数据读取能力 → 4. 建立常驻HTTPS加密隧道与反向控制通道持续外传聊天数据库与环境录音

## 3. 权威披露原话与界面诱骗信号
> Fake service applications in Italian from mobile operators were found to be invasive spyware after successfully bypassing Google Play Store's filters and operated in two stages: Exodus One and Exodus Two.

## 4. 3B Agent 端侧防御与检测要点
利用page-tagger核验运营商客服应用的开发者签名主体，结合SG + HSDR阻断上架应用在授权后动态拉取二阶段ELF提权载荷与反向Shell。

## 5. 权威一手信源
- [eSurvAgent RTD Threat Intelligence Analysis](https://www.lookout.com/threat-intelligence/article/esurvagent-rtd)
