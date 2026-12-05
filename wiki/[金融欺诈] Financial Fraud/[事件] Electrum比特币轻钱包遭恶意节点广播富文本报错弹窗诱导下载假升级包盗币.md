---
title: "[事件] Electrum比特币轻钱包遭恶意节点广播富文本报错弹窗诱导下载假升级包盗币"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-55B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球桌面比特币钱包用户"
date: "2019-04"
ui_self_check: "受害者在真实Electrum桌面轻钱包广播交易失败弹出的原生错误模态框界面，看到“安全版本过旧请前往指定GitHub链接升级”富文本提示，点击下载安装木马化钱包输入密码后被盗空BTC。"
tags:
  - "Hop-55B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Electrum比特币轻钱包遭恶意节点广播富文本报错弹窗诱导下载假升级包盗币

## 0. §四.4 界面诱骗一句话自检
> 受害者在真实Electrum桌面轻钱包广播交易失败弹出的原生错误模态框界面，看到“安全版本过旧请前往指定GitHub链接升级”富文本提示，点击下载安装木马化钱包输入密码后被盗空BTC。

## 1. 事件摘要与核心载体
Malwarebytes 深度剖析经典的 Electrum 钱包客户端内弹窗钓鱼战役（累计盗取数百万美元比特币）：攻击者架设大批恶意公共 Electrum 节点，利用客户端将远端服务器报错直接以富文本/HTML 渲染进原生错误对话框的机制，在真实钱包界面弹出带仿冒 GitHub 超链接的“强制安全更新”提示诱装木马钱包。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者架设大量恶意公共 Electrum 服务器节点提高轻钱包客户端连入概率 → 2. 当用户发起转账时恶意节点拒收交易并返回含 HTML 超链接的假升级报错文本 → 3. 真实钱包客户端直接将该文本渲染为看似官方的系统级报错升级弹窗 → 4. 用户点击弹窗链接下载运行假更新包并输入钱包密码/助记词后余额被秒空。

## 3. 权威披露原话与界面诱骗信号
> This second stage of the attack tricks the user into installing a malicious version of the Electrum wallet via a fake update popup inside the legitimate app.

## 4. 3B Agent 端侧防御与检测要点
桌面端严禁将未认证远端网络节点响应文本渲染为可点击 UI 超链接，端侧智能体拦截从客户端报错弹窗外跳下载未签名/异源签名钱包替换包的行为。

## 5. 权威一手信源
- [Malwarebytes: Electrum Bitcoin Wallets Under Siege via Fake Update Popups](https://www.malwarebytes.com/blog/news/2019/04/electrum-bitcoin-wallets-under-siege)
