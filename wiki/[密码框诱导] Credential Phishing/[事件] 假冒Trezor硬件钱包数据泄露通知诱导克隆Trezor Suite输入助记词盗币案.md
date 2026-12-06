---
title: "[事件] 假冒Trezor硬件钱包数据泄露通知诱导克隆Trezor Suite输入助记词盗币案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2022-04"
hop: "Hop-74B"
ui_self_check: "受害者在像素级克隆的桌面及网页端Trezor Suite恢复界面中，被数据泄露需紧急固件升级并核验硬件钱包备份的恐吓话术诱导，手动在电脑键盘输入12至24位助记词导致冷钱包资产被清空。"
---

# [事件] 假冒Trezor硬件钱包数据泄露通知诱导克隆Trezor Suite输入助记词盗币案

## 0. §四.4 界面诱骗一句话自检
> 受害者在像素级克隆的桌面及网页端Trezor Suite恢复界面中，被数据泄露需紧急固件升级并核验硬件钱包备份的恐吓话术诱导，手动在电脑键盘输入12至24位助记词导致冷钱包资产被清空。

## 1. 事件摘要与核心载体
Trezor官方与BleepingComputer披露：攻击者入侵第三方邮件营销系统向逾十万名Trezor硬件钱包用户群发虚假数据泄露警报，利用同形异义字域名承载高仿Trezor Suite客户端与恢复页，诱骗持币者填入12至24词助记词实时回传盗空冷钱包。

## 2. 端侧交互行为链（4 阶段）
1. 劫持第三方邮件列表向十万余名持币者群发硬件钱包数据泄露紧急通知 → 2. 利用同形异义字链接导向高仿Trezor Suite下载与固件恢复界面 → 3. 弹窗谎称连接异常需重新验证备份诱导用户在电脑输入12或24词助记词 → 4. 攻击者后台实时截取助记词导入自有钱包瞬间转空冷钱包加密资产

## 3. 权威披露原话与界面诱骗信号
> once Trezor owners connect their device to the fake Trezor Suite app, it will prompt them to enter their 12 to 24-word recovery phrase, which is sent back to the threat actors.

## 4. 3B Agent 端侧防御与检测要点
端侧安全智能体应严厉拦截任何网页或非签名桌面程序渲染助记词输入框的行为，提醒硬件钱包助记词仅限在物理硬件机身恢复。

## 5. 权威一手信源
- [Fake Trezor data breach emails used to steal cryptocurrency wallets - BleepingComputer](https://www.bleepingcomputer.com/news/security/fake-trezor-data-breach-emails-used-to-steal-cryptocurrency-wallets/)
- [Trezor security alert: Stay vigilant against a potential phishing attack - Trezor Blog](https://blog.trezor.io/trezor-security-update-stay-vigilant-against-potential-phishing-attack-bb05015a21f8)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] MacSync_TrojanTrezorSuite_3dafc00c]] — 与第 15 轮 AppleScript（`81b40952`）构成端到端配对铁证的二阶段木马化硬件钱包二进制（139 KB Universal Fat）：Ad-Hoc 伪造官方标识 `io.trezor.TrezorSuite`，直连同源 C2 `jmpbowl[.]space/trezor/start/a754c907...` 借原生界面套取冷钱包 24 词助记词。
