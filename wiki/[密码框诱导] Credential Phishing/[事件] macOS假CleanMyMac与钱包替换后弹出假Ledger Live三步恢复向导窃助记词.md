---
title: "[事件] macOS假CleanMyMac与钱包替换后弹出假Ledger Live三步恢复向导窃助记词"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球/macOS加密用户"
date: "2026-03"
ui_self_check: "受害者在假系统偏好锁弹窗及替换后的 Ledger Live 假“恢复向导”，被诱导输入开机密码与助记词，致钥匙串与资产失窃。"
tags:
  - "Hop-48A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] macOS假CleanMyMac与钱包替换后弹出假Ledger Live三步恢复向导窃助记词

## 0. §四.4 界面诱骗一句话自检
> 受害者在假系统偏好锁弹窗及替换后的 Ledger Live 假“恢复向导”，被诱导输入开机密码与助记词，致钥匙串与资产失窃。

## 1. 事件摘要与核心载体
Malwarebytes 2026 年 3 月披露假 CleanMyMac 站点投递 SHub Stealer 后，先用假 "Required Application Helper" 锁图标密码框骗取开机密码，再篡改本地 Exodus/Ledger Live `app.asar` 弹出假 3 步恢复向导窃取助记词。

## 2. 端侧交互行为链（4 阶段）
1. 执行假站指令落地 SHub Stealer → 2. 弹出假锁图标密码框校验 `dscl` 口令 → 3. 暗中替换本机加密钱包 `app.asar` → 4. 启动钱包时弹出假 3 步恢复向导骗走助记词。

## 3. 权威披露原话与界面诱骗信号
> Required Application Helper. Please enter password for continue.

## 4. 3B Agent 端侧防御与检测要点
任何本地已激活的桌面钱包突然弹出“重新恢复输入助记词向导”必属篡改告警，端侧监控 Electron `app.asar` 完整性。

## 5. 权威一手信源
- [Malwarebytes: Fake CleanMyMac Backdoors Crypto Wallets on macOS](https://www.malwarebytes.com/blog/threat-intel/2026/03/fake-cleanmymac-site-installs-shub-stealer-and-backdoors-crypto-wallets)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_202604_AmosStealer_AppleScript_SingleBtnModal_LedgerLiveTrojan_6f33360d|macOS 2026-04 AmosStealer 35.6 KB AppleScript（无取消按钮 System Preferences 密码框 + 替换 Ledger Live 本地重签实样）]]（`6f33360d3a3d` · `macOS` · 本地实样已落盘）
- [[samples/[sample] macOS_RealTimeSpy_FakeExodusUpdate_26a2711c|[sample] macOS_RealTimeSpy_FakeExodusUpdate_26a2711c（木马化Exodus-MacOS-1.64.1-update.app捆绑商业监控RealTimeSpy窃密截屏）]]（`sha256:26a2711c4567` · 本地实样已落盘）
