---
title: "[事件] Charger勒索木马潜伏官方商店省电应用Energy Rescue诱导激活设备管理器锁屏索要比特币案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-01"
hop: "Hop-87A"
ui_self_check: "受害者从Google Play商店安装宣称修复老化电池延长续航的Energy Rescue工具，按界面提示授予短信与设备管理员权限后屏幕立即被锁死并弹出每三十分钟售卖隐私的比特币勒索信。"
---

# [事件] Charger勒索木马潜伏官方商店省电应用Energy Rescue诱导激活设备管理器锁屏索要比特币案

## 0. §四.4 界面诱骗一句话自检
> 受害者从Google Play商店安装宣称修复老化电池延长续航的Energy Rescue工具，按界面提示授予短信与设备管理员权限后屏幕立即被锁死并弹出每三十分钟售卖隐私的比特币勒索信。

## 1. 事件摘要与核心载体
Check Point披露潜伏在Google Play商店电池优化应用Energy Rescue中的Charger勒索木马，该应用以“扫描修复受损电池单元延长续航”界面话术诱骗用户安装并点击激活BIND_DEVICE_ADMIN设备管理器与短信通讯录权限；获权后窃取联系人与短信，随即全屏锁定设备索要0.2枚比特币，恐吓每30分钟在黑市出售10%个人隐私。

## 2. 端侧交互行为链（4 阶段）
1. 在Google Play商店上架伪装电池健康扫描与续航修复工具的Energy Rescue应用 → 2. 启动界面以深度优化电池需要系统底层权限为名诱导点击激活设备管理器与短信权限 → 3. 后台提取上传受害者通讯录与短信记录并检测排除乌克兰白俄罗斯等特定国家设备 → 4. 调用管理员权限全屏锁死手机弹出每30分钟泄露10%隐私数据的倒计时0.2比特币勒索页

## 3. 权威披露原话与界面诱骗信号
> Security vendor Check Point disclosed that the Charger malware is hidden inside an Android utility on Google Play called Energy Rescue that claims to scan for weak battery cells, asks for Admin permissions when installed, steals contacts and SMS, and locks the device demanding 0.2 BTC.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR拦截电池屏保类工具越权请求BIND_DEVICE_ADMIN设备管理器及注册全屏不可退出的顶层锁屏窗口与通讯录外传行为。

## 5. 权威一手信源
- [Charger Malware in Energy Rescue on Google Play Demands 0.2 BTC to Unlock Device](https://www.enterprisetimes.co.uk/2017/01/27/charger-demands-0-2-btc-unlock-device/)
