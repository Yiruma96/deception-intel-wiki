---
title: "[事件] Ajina.Banker伪装中亚政务税务与金融应用界面套取银行卡与短信"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-52A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "乌兹别克斯坦/中亚"
date: "2024-09"
ui_self_check: "受害者在Telegram群组推广的仿冒税务返现、公共服务及本地银行APK界面中，被“查询补贴/绑定银行卡领返现”表单话术诱导，授予短信读取权限并直接输入本地银行卡号、有效期与手机号。"
tags:
  - "Hop-52A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Ajina.Banker伪装中亚政务税务与金融应用界面套取银行卡与短信

## 0. §四.4 界面诱骗一句话自检
> 受害者在Telegram群组推广的仿冒税务返现、公共服务及本地银行APK界面中，被“查询补贴/绑定银行卡领返现”表单话术诱导，授予短信读取权限并直接输入本地银行卡号、有效期与手机号。

## 1. 事件摘要与核心载体
Group-IB 披露席卷乌兹别克斯坦等中亚地区的安卓银行木马 Ajina.Banker：黑产通过 Telegram 频道伪装政府福利、税务返现与本地支付应用诱导侧载，启动时索取短信拦截权限并展示逼真的卡号与有效期绑定界面，同步截获 2FA 短信盗刷资金。

## 2. 端侧交互行为链（4 阶段）
1. 在本地热门 Telegram 群组发布伪装税务返现与民生补贴的 APK 安装包 → 2. 诱导用户侧载并在首次打开时批准读取与接收短信权限 → 3. 界面弹出本地化“绑定银行卡领取补贴/核验身份”输入框套取卡号与有效期 → 4. 后台静默拦截银行下发的 2FA 验证码短信完成盗刷。

## 3. 权威披露原话与界面诱骗信号
> the Ajina.Banker malware is a major cyber threat in the Central Asia region, disguising itself as legitimate apps to steal banking information and intercept 2FA messages.

## 4. 3B Agent 端侧防御与检测要点
端侧拦截社交群组直接分发的未签名政务/金融 APK，识别“索取 READ_SMS 权限 + 应用内自建银行卡与有效期采集页”的高危组合。

## 5. 权威一手信源
- [Group-IB: Ajina.Banker Uzbek Android Pandemic](https://www.group-ib.com/blog/ajina-malware/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202507_Ajina_SDK34_Video_ZeroA11y_ZeroLauncher_TashkentCert_8b5cfe53|Android 2025-07 Ajina 银行木马 Video（SDK 34 零无障碍零图标却含 6 项 DEX 原语 + 塔什干随机证书实样）]]（`8b5cfe53c6b3` · `Android` · 本地实样已落盘）
