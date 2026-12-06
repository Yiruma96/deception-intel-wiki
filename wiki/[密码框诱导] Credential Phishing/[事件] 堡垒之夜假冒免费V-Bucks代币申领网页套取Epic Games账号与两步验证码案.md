---
title: "[事件] 堡垒之夜假冒免费V-Bucks代币申领网页套取Epic Games账号与两步验证码案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2022-12"
hop: "Hop-70B"
ui_self_check: "受害者在复刻堡垒之夜视觉风格的免费V-Bucks代币生成器及克隆Epic Games登录框界面中，被官方认证限时派发游戏币需登录账户发放的话术诱导，输入账号密码与两步验证码导致高价值皮肤账号被盗卖。"
---

# [事件] 堡垒之夜假冒免费V-Bucks代币申领网页套取Epic Games账号与两步验证码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在复刻堡垒之夜视觉风格的免费V-Bucks代币生成器及克隆Epic Games登录框界面中，被官方认证限时派发游戏币需登录账户发放的话术诱导，输入账号密码与两步验证码导致高价值皮肤账号被盗卖。

## 1. 事件摘要与核心载体
不法分子针对《堡垒之夜》（Fortnite）青少年玩家投放印有伪造Epic官方认证徽章的免费V-Bucks代币申领页面，玩家选择平台与代币数量后跳转至克隆Epic Games单点登录与2FA界面，凭据被盗后账号即被换绑转售。

## 2. 端侧交互行为链（4 阶段）
1. 青少年玩家经短视频广告或游戏社区链接进入高仿Fortnite免费代币页 → 2. 页面展示虚假发放进度条与官方印章诱导点击登录绑定账户 → 3. 玩家在克隆Epic Games登录窗输入账号密码与两步验证码 → 4. 攻击者后台实时接管账号换绑邮箱并将稀有皮肤账号挂牌出售

## 3. 权威披露原话与界面诱骗信号
> Do not trust offers for free V-Bucks, games, or other items from unofficial sources. Do not enter your login details on external websites.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应对包含免费游戏代币生成器特征且弹出仿冒Epic或主机平台聚合登录框的外部页面实施钓鱼识别与青少年模式强阻断。

## 5. 权威一手信源
- [Securing your Epic Games account - Epic Games Support](https://www.epicgames.com/help/epic-accounts-c74/account-security-c112/securing-your-epic-account-a3663)
- [Swindle royale: Fortnite scammers get busy - Kaspersky](https://www.kaspersky.com/blog/top-four-fortnite-scams/37896/)
