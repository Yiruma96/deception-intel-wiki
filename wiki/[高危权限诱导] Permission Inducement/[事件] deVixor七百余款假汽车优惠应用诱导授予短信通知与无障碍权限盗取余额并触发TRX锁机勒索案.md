---
title: "[事件] deVixor七百余款假汽车优惠应用诱导授予短信通知与无障碍权限盗取余额并触发TRX锁机勒索案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "中东"
date: "2026-01"
hop: "Hop-99A"
ui_self_check: "购车者访问仿冒知名汽车经销商的低价促销网站下载专属看车申领APK，按启动弹窗授予短信、通讯录、通知收集与无障碍权限后，不仅银行卡号、账户余额与币安验证码被正则扫描搬空，手机还随时被远程锁死索要波场币赎金。"
---

# [事件] deVixor七百余款假汽车优惠应用诱导授予短信通知与无障碍权限盗取余额并触发TRX锁机勒索案

## 0. §四.4 界面诱骗一句话自检
> 购车者访问仿冒知名汽车经销商的低价促销网站下载专属看车申领APK，按启动弹窗授予短信、通讯录、通知收集与无障碍权限后，不仅银行卡号、账户余额与币安验证码被正则扫描搬空，手机还随时被远程锁死索要波场币赎金。

## 1. 事件摘要与核心载体
Cyble研究实验室（CRIL）与Symantec于2026年1月联合披露样本量超700个、集银行盗刷、间谍监控与锁屏勒索于一体的安卓远控平台deVixor：攻击者批量架设仿冒当地合法汽车销售企业（如`asankhodroo[.]shop`）的钓鱼网站，以大幅购车折扣诱导用户下载安装专属APK；应用启动后依次诱导受害者批准短信读写、通讯录、文件访问、全设备通知收集及新版追加的AccessibilityService无障碍权限（防卸载与隐藏图标），依托Firebase下发指令与独立C2回传数据双通道架构，执行`GET_CARD_NUMBER`与`GET_EXCHANGE`用正则表达式扫描收件箱提取银行卡号、存款余额及Binance/CoinEx动态码，并可随时远程触发内置勒索模块锁死设备勒索Tron（TRX）加密货币。

## 2. 端侧交互行为链（4 阶段）
1. 搭建仿冒知名汽车贸易公司的特惠购车门户，诱导意向车主侧载专属申领APK并分配独立Telegram Bot追踪ID → 2. 启动首屏连环弹窗诱导授予短信、文件、通知捕获及AccessibilityService无障碍服务权限并隐藏自身存在 → 3. 双服务器分工运作：经Firebase通道接收指令，调用正则扫描短信库全量搜刮银行卡号、实时余额与加密交易所OTP → 4. 榨干金融价值或按操作员指令随时激活内置勒索锁机界面，阻断设备正常访问并勒索TRX加密货币赎金

## 3. 权威披露原话与界面诱骗信号
> Cyble与Broadcom安全公告指出，累计逾700个样本的deVixor伪装合法汽车经销商网站诱骗安装，诱导授予短信、通知收集与无障碍防卸载权限以正则提取银行卡号及交易所验证码，并内嵌可远程触发的锁机模块勒索TRX加密货币。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别车企促销类网页直接分发APK的钓鱼特征，并由HSDR阻断侧载应用获取短信与通知权限后高频全量遍历`content://sms/inbox`且持有全屏锁机覆盖能力的复合威胁。

## 5. 权威一手信源
- [deVixor: Evolving Android Banking RAT & Ransomware (700+ Samples) Targeting Automotive Buyers - Cyble](https://cyble.com/blog/devixor-android-banking-rat-ransomware-iran/)
- [Protection Bulletin: deVixor Android Banking & TRX Ransomware Malware - Broadcom Symantec](https://www.broadcom.com/support/security-center/protection-bulletin/devixor-android-malware)
