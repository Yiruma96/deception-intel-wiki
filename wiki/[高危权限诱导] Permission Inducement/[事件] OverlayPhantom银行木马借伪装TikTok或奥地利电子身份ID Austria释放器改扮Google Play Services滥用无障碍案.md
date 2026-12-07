---
title: "[事件] OverlayPhantom银行木马借伪装TikTok或奥地利电子身份ID Austria释放器改扮Google Play Services滥用无障碍案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "奥地利与欧洲"
date: "2026-05"
hop: "Hop-117A"
ui_self_check: "受害者误装伪装TikTok或奥地利官方电子身份应用“ID Austria”的释放器后，二阶段载荷摇身一变为“Google Play Services”诱导开启无障碍权限，进而执行键盘记录、模拟手势与30余项远控指令。"
---

# [事件] OverlayPhantom银行木马借伪装TikTok或奥地利电子身份ID Austria释放器改扮Google Play Services滥用无障碍案

## 0. §四.4 界面诱骗一句话自检
> 受害者误装伪装TikTok或奥地利官方电子身份应用“ID Austria”的释放器后，二阶段载荷摇身一变为“Google Play Services”诱导开启无障碍权限，进而执行键盘记录、模拟手势与30余项远控指令。

## 1. 事件摘要与核心载体
Broadcom安全中心于2026年5月披露面向欧洲用户的Android银行木马OverlayPhantom：样本采用两阶段投递机制，第一阶段释放器伪装成TikTok或奥地利官方数字身份认证应用“ID Austria”以降低受害者戒心；激活后二阶段载荷伪装为系统组件“Google Play Services”诱骗开启Android无障碍服务权限，随即持续追踪用户操作行为、记录按键输入、模拟点击与滑动手势并建立持久控制，其后端支持逾30条远控指令并通过三个专用非标准端口维持多通道C2通信。

## 2. 端侧交互行为链（4 阶段）
1. 借仿冒TikTok或奥地利官方电子身份应用“ID Austria”的两阶段释放器诱骗用户侧载安装 → 2. 激活后第二阶段载荷改扮“Google Play Services”在引导界面诱使受害者开启无障碍服务 → 3. 滥用无障碍权限实时监测屏幕交互、记录输入凭据并模拟用户点击手势操作金融应用 → 4. 通过三个专用非标准端口连接多通道C2接收并执行逾30条持久化与窃密远控指令

## 3. 权威披露核心信号与界面诱骗机制
> OverlayPhantom通过仿冒TikTok或官方ID Austria释放器落地后改扮Google Play Services诱开无障碍，经三非标端口C2支持30余项手势模拟与键盘记录远控指令。

## 4. 3B Agent 端侧防御与检测要点
结合SG + page-tagger核验“ID Austria”及“Google Play Services”等政务与系统品牌名对应官方签名证书，并由HSDR阻断伪装系统服务名的无障碍手势注入与多非标端口外联。

## 5. 权威一手信源
- [OverlayPhantom - Android banking malware - Broadcom](https://www.broadcom.com/support/security-center/protection-bulletin/overlayphantom-android-banking-malware)
