---
title: "[事件] Substack专栏创作者遭遇高仿账号停用核验邮件与克隆登录框窃取凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2025-11"
hop: "Hop-70B"
ui_self_check: "专栏作者在收到复刻官方橙色视觉的立即核验账户以免停用邮件并点击按钮后，在一比一仿冒的Substack登录框界面中输入邮箱与密码，提交后页面重定向至真官网而后台会话已被攻击者接管。"
---

# [事件] Substack专栏创作者遭遇高仿账号停用核验邮件与克隆登录框窃取凭据案

## 0. §四.4 界面诱骗一句话自检
> 专栏作者在收到复刻官方橙色视觉的立即核验账户以免停用邮件并点击按钮后，在一比一仿冒的Substack登录框界面中输入邮箱与密码，提交后页面重定向至真官网而后台会话已被攻击者接管。

## 1. 事件摘要与核心载体
攻击者针对Substack独立专栏创作者发送像素级复刻官方字体与橙色Verify Now按钮的账号停用预警邮件，诱导作者在克隆登录框输入邮箱与密码并无缝重定向回真站降低警觉，窃取凭据以劫持订阅者邮件列表群发钓鱼链接。

## 2. 端侧交互行为链（4 阶段）
1. 向Substack创作者发送高仿官方排版的账户即将停用核验邮件 → 2. 创作者点击醒目的橙色Verify Now按钮跳转至克隆登录页面 → 3. 在高仿登录框输入注册邮箱与密码后页面自动重定向至真实官网 → 4. 攻击者后台立即尝试异地登录接管专栏向付费订阅者投递钓鱼信

## 3. 权威披露原话与界面诱骗信号
> It started with a subject line that felt urgent but believable: Action Required: Verify Your Substack Account to Avoid Suspension.

## 4. 3B Agent 端侧防御与检测要点
创作者平台账户应强制开启两步验证或通行密钥，端侧智能体检测从外部邮件跳转登录提交后又二次重定向回官网重新登录的典型钓鱼特征。

## 5. 权威一手信源
- [I Got A Phishing Email From 'Substack' And I Totally Fell For It - Medium Security Case](https://medium.com/@mianabdulmanan0786/i-got-a-phishing-email-from-substack-and-i-totally-fell-for-it-56bc38d3de03)
