---
title: "[APT] APT28 Operation RoundPress邮箱XSS强制登出重现登录框窃取凭证"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-51A"
category: "[密码框诱导] Credential Phishing"
is_apt: true
region: "欧洲/乌克兰政军"
date: "2025-05"
ui_self_check: "受害者在 Roundcube 邮箱被 XSS 强制登出回到登录页，被“重新登录”假象诱导输入密码遭 SpyPress 窃取。"
tags:
  - "Hop-51A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] APT28 Operation RoundPress邮箱XSS强制登出重现登录框窃取凭证

## 0. §四.4 界面诱骗一句话自检
> 受害者在 Roundcube 邮箱被 XSS 强制登出回到登录页，被“重新登录”假象诱导输入密码遭 SpyPress 窃取。

## 1. 事件摘要与核心载体
ESET 披露 APT28 的 Operation RoundPress 行动针对欧洲与乌克兰政军部门网页邮箱，利用 XSS 在用户阅读新闻邮件时静默插入 iframe 强制注销当前会话并跳回登录界面，诱使受害者重新输入账密回传窃密。

## 2. 端侧交互行为链（4 阶段）
1. 在 Roundcube 网页邮箱打开新闻主题邮件 → 2. 邮件内嵌 XSS 脚本静默触发会话强制登出 → 3. 页面自动回到登录框诱使受害者以为会话过期重新输密 → 4. SpyPress 拦截账密回调外传。

## 3. 权威披露原话与界面诱骗信号
> This logs the victim out, forcing them to reenter their credentials.

## 4. 3B Agent 端侧防御与检测要点
端侧浏览器密码管理器严格校验邮箱域名并在无故突然登出跳回登录页时提示异常排查 XSS 劫持。

## 5. 权威一手信源
- [ESET Research: Operation RoundPress Webmail Espionage](https://www.welivesecurity.com/en/eset-research/operation-roundpress/)
