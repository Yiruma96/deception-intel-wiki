---
title: "[事件] NFCShare假冒德意志银行诱导贴卡输PIN与巴西新版NGate木马化正版支付应用HandyPay实时中继盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "德国与巴西零售银行储户"
date: "2026-04"
hop: "Hop-107A"
ui_self_check: "德国储户点击德意志银行主题钓鱼链接安装APK后按屏幕动画把实体银行卡贴在手机背面感应区并输入卡片PIN码，或巴西储户安装被篡改的正版NFC支付工具HandyPay完成“安全核验”，卡片EMV非接数据已被WebSocket毫秒级中继至异地ATM机无卡取现。"
---

# [事件] NFCShare假冒德意志银行诱导贴卡输PIN与巴西新版NGate木马化正版支付应用HandyPay实时中继盗刷案

## 0. §四.4 界面诱骗一句话自检
> 德国储户点击德意志银行主题钓鱼链接安装APK后按屏幕动画把实体银行卡贴在手机背面感应区并输入卡片PIN码，或巴西储户安装被篡改的正版NFC支付工具HandyPay完成“安全核验”，卡片EMV非接数据已被WebSocket毫秒级中继至异地ATM机无卡取现。

## 1. 事件摘要与核心载体
Recorded Future旗下Insikt Group在《2026上半年恶意软件与漏洞趋势报告》中将Android NFC中继欺诈列为H1 2026最突出的移动端威胁趋势，并点名拆解两起标志性界面诱骗战役：（1）2026年1月针对德国储户的**`NFCShare`**行动通过仿冒德意志银行（Deutsche Bank）官方钓鱼活动诱导受害者安装恶意APK，界面全屏指导用户“将实体支付卡贴近手机背面NFC感应区并输入银行卡PIN码完成安全升级”，实时读取NFC芯片数据经WebSocket回传远端；（2）2026年4月袭击巴西的**新版`NGate`**则直接对合法NFC中继支付应用**`HandyPay`**实施重打包木马化改造，利用正版支付工具原有的NFC权限与流畅交互界面将受害者贴卡数据与PIN码无缝中继至钱骡控制的终端，直接在POS机盗刷或ATM机无卡提现。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者在德国投放高仿德意志银行安全通知引流侧载`NFCShare`，或在巴西分发木马化重打包的正版应用`HandyPay`（新版`NGate`） → 2. 诱导用户批准应用运行所需的NFC近场通信与网络权限，进入伪装“银行卡安全芯片重新绑定/限额解冻”引导界面 → 3. 界面播放贴卡动画诱导受害者将实体借记卡/信用卡紧贴手机背面NFC天线，并在紧随弹出的数字键盘输入真实ATM取款PIN码 → 4. 通过低延迟WebSocket信道将APDU非接交互报文实时中继至异地ATM或POS终端，配合窃得的PIN码当场完成无物理卡提现

## 3. 权威披露原话与界面诱骗信号
> Recorded Future《2026上半年恶意软件趋势报告》披露，Android NFC木马成为最显著移动威胁：1月现身的NFCShare借德意志银行主题钓鱼诱导安装APK贴卡输PIN回传WebSocket，4月巴西新版NGate则直接木马化篡改合法应用HandyPay中继盗刷并窃取PIN码。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层严查重打包篡改合法支付工具签名（如`HandyPay`签名突变）的行为，并对非发卡行官方认证APK在调用`NfcAdapter.enableReaderMode`读取EMV金融IC卡AID（`A000000003`/`A000000004`）的同时渲染自定义PIN码数字键盘且建立外部WebSocket流的行为实施硬阻断。

## 5. 权威一手信源
- [H1 2026 Malware & Vulnerability Trends: Deutsche Bank NFCShare APK & Brazil NGate Trojanized HandyPay Relay Attacks - Recorded Future](https://www.recordedfuture.com/research/h1-2026-malware-vulnerability-trends)
