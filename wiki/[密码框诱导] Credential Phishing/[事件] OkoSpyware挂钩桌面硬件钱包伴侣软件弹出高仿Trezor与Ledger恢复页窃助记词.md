---
title: "[事件] OkoSpyware挂钩桌面硬件钱包伴侣软件弹出高仿Trezor与Ledger恢复页窃助记词"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-55B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球硬件冷钱包持有者"
date: "2025-06"
ui_self_check: "受害者在电脑插入Trezor或Ledger硬件钱包时，被驻留木马OkoSpyware（SeedHunter）挂钩弹出的定制化“固件异常需校验恢复助记词”面板欺骗，在电脑键盘逐词敲入12/24位助记词。"
tags:
  - "Hop-55B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] OkoSpyware挂钩桌面硬件钱包伴侣软件弹出高仿Trezor与Ledger恢复页窃助记词

## 0. §四.4 界面诱骗一句话自检
> 受害者在电脑插入Trezor或Ledger硬件钱包时，被驻留木马OkoSpyware（SeedHunter）挂钩弹出的定制化“固件异常需校验恢复助记词”面板欺骗，在电脑键盘逐词敲入12/24位助记词。

## 1. 事件摘要与核心载体
Kaspersky 披露专门围猎硬件钱包持有者的恶意框架 OkoSpyware（内含 SeedHunter 模块）：木马潜伏终端后持续监听 USB 接口，一旦检测到用户接入 Trezor 或 Ledger 硬件冷钱包，立即触发挂钩函数针对对应品牌布局弹出硬编码的高仿“设备同步/数据恢复”钓鱼界面，诱骗用户在电脑端输入原本物理隔离的恢复助记词。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者经伪装安装包在加密用户电脑植入 OkoSpyware 框架并静默监听外设 → 2. 当用户将 Trezor 或 Ledger 硬件钱包插入 USB 时立即识别设备型号 → 3. 弹出与所插品牌 UI 完全匹配的硬编码恢复向导谎称固件/数据异常需核验备份 → 4. 受害者在电脑屏幕 12/24 格输入框逐词键入助记词，被实时回传异地盗空冷钱包。

## 3. 权威披露原话与界面诱骗信号
> When it detects a connected Trezor or Ledger hardware wallet, it triggers the hooked functions to display a hard-coded phishing page aimed at stealing the user's seed phrase.

## 4. 3B Agent 端侧防御与检测要点
端侧强化“硬件冷钱包助记词仅限在物理设备按键输入、绝不上电脑屏幕敲入”红线规则，一旦检测到桌面窗口或网页渲染 12/24 词助记词输入框立即强阻断。

## 5. 权威一手信源
- [Kaspersky: OkoSpyware Framework Targeting Trezor & Ledger Seed Phrases](https://www.kaspersky.com/about/press-releases/kaspersky-reveals-a-new-malicious-framework-targeting-cryptocurrency-users-with-the-use-of-okospyware)
