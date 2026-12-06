---
title: "[事件] 仿冒Ledger Live与硬件钱包桌面端恶意磁盘映像诱导绕过拦截运行假程序骗取助记词案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-05"
hop: "Hop-82B"
ui_self_check: "受害者在仿冒Ledger Live的恶意磁盘映像挂载窗口及假钱包应用弹窗中，先被安装图示诱导绕过Gatekeeper运行克隆客户端，再被账户存在异常活动需恢复验证警告诱骗输入二十四词助记词。"
---

# [事件] 仿冒Ledger Live与硬件钱包桌面端恶意磁盘映像诱导绕过拦截运行假程序骗取助记词案

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒Ledger Live的恶意磁盘映像挂载窗口及假钱包应用弹窗中，先被安装图示诱导绕过Gatekeeper运行克隆客户端，再被账户存在异常活动需恢复验证警告诱骗输入二十四词助记词。

## 1. 事件摘要与核心载体
针对冷钱包持币者的窃密战役通过恶意磁盘映像投递高仿Ledger Live与Trezor桌面端，诱导用户按挂载向导绕过系统拦截并覆盖正版客户端，弹出安全错误框骗取助记词。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼渠道下发仿冒硬件钱包管理端的恶意磁盘映像 → 2. 挂载界面引导用户绕过系统安全校验安装克隆版应用 → 3. 篡改替换本地正版钱包并弹出账户异常需恢复的警告框 → 4. 诱导持币者输入完整助记词并实时加密回传攻击者服务器

## 3. 权威披露原话与界面诱骗信号
> The fake app then displays a convincing alert about suspicious activity, prompting the user to enter their seed phrase

## 4. 3B Agent 端侧防御与检测要点
安全智能体应保护官方钱包安装目录免遭未授权覆盖替换，并结合应用代码签名校验识别伪造助记词恢复界面的钓鱼行为。

## 5. 权威一手信源
- [Anti-Ledger malware: The battle for Ledger Live seed phrases - Moonlock](https://moonlock.com/anti-ledger-malware)
- [Phishing crypto-wallet clones in the App Store and other attacks on iOS and macOS crypto owners - Kaspersky](https://www.kaspersky.com/blog/ios-macos-fake-crypto-apps/55665/)
