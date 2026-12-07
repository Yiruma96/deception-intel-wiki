---
title: "[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串"
category: 密码框诱导
tags: [密码框诱导, ModStealer, PokerStealer, Activator, DevilRobber, 1Password, macOS窃密]
created: 2026-12-06
updated: 2026-12-06
---

# [事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串

## 1. 事件与攻击范式概述
除主流商业 C++/Swift MaaS 窃密器外，macOS 生态长期并存多类脚本与盗版破解载体凭据窃取范式：2025 年曝光的跨平台 Node.js `ModStealer` 扫描全盘 `*password*`/`*secret*`/`*credential*` 配置文件；`PokerStealer` 谎称“偏好设置文件损坏”弹隐藏口令窗并 `sudo` 提权；`Activator` 与 `DevilRobber` 则藏身盗版软件激活向导直取系统钥匙串与 `1Password.agilekeychain`。

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] PokerStealer_CorruptPrefDialog_2cbb404c]] — 真实 Objective-See `PokerStealer (CorPref).zip` 实测 `Pokerstealer.sh`（`2cbb404c7233`），函数 `request_password()` 以 `A corrupt preference file has...` 系统报错恐吓弹出带当前用户名的 `osascript` 隐藏口令框，随即借 `sudo -S` 提权并将口令与公网 IP 回传 `psidude[.]com/mailer/mail.php`。
