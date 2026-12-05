---
title: "[事件] 伪造Web3社群人机验证页图文诱导拖拽恶意Bookmarklet书签窃取钱包会话"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-55B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球Discord与Web3交易用户"
date: "2025-08"
ui_self_check: "受害者在伪装成社群或Web3交易终端人机验证的网页界面，按图文提示将“Triple click to verify”图标拖上浏览器书签栏并在已登录钱包标签页点击，触发`javascript:`脚本窃取会话与密钥。"
tags:
  - "Hop-55B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 伪造Web3社群人机验证页图文诱导拖拽恶意Bookmarklet书签窃取钱包会话

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装成社群或Web3交易终端人机验证的网页界面，按图文提示将“Triple click to verify”图标拖上浏览器书签栏并在已登录钱包标签页点击，触发`javascript:`脚本窃取会话与密钥。

## 1. 事件摘要与核心载体
慢雾（SlowMist）披露针对嵌入式钱包交易平台（如 Fomo）与 Discord 社群的恶意书签（Malicious Bookmarklet）界面诱骗案：钓鱼验证页伪装图形核验步骤，诱导用户把名为“Triple click to verify”但实际包含 `javascript:` 代码的按钮拖入浏览器书签栏，随后在已登录的目标交易站标签页点击执行，直接同源读取本地存储会话与私钥。

## 2. 端侧交互行为链（4 阶段）
1. 利用社群公告或代币外链将用户导向高仿人机安全验证网页 → 2. 页面通过动画指引诱导用户将验证图标拖拽添加至浏览器顶部书签栏 → 3. 引导切回已登录的社群或嵌入式 Web3 交易终端页面点击该书签完成核验 → 4. `javascript:` 书签脚本在目标域同源上下文执行，静默窃取 LocalStorage 令牌与钱包数据。

## 3. 权威披露原话与界面诱骗信号
> The page instructs the user to drag the icon to the browser's bookmarks bar... Instead of an ordinary webpage URL, it contained a piece of code beginning with javascript:, known as a bookmarklet.

## 4. 3B Agent 端侧防御与检测要点
端侧浏览器智能体监控网页诱导拖拽 `javascript:` 协议链接进入书签栏的交互行为，并在金融/钱包域名上下文下阻断未知书签脚本读取敏感存储。

## 5. 权威一手信源
- [SlowMist: Malicious Bookmark Phishing Attack Targeting Web3 Users](https://slowmist.medium.com/threat-intelligence-analysis-of-a-malicious-bookmark-phishing-attack-targeting-fomo-users-0985bff1ed36)
