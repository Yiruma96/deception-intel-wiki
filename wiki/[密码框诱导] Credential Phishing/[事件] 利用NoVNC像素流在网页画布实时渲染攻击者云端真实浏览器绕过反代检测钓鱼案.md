---
title: "[事件] 利用NoVNC像素流在网页画布实时渲染攻击者云端真实浏览器绕过反代检测钓鱼案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2026-11"
hop: "Hop-77B"
ui_self_check: "受害者在钓鱼网页全屏画布渲染的远程真实浏览器登录界面中，被与官方完全一致的实时交互画面迷惑，输入单点登录密码与多因素验证码导致攻击者云端容器直接完成登录。"
---

# [事件] 利用NoVNC像素流在网页画布实时渲染攻击者云端真实浏览器绕过反代检测钓鱼案

## 0. §四.4 界面诱骗一句话自检
> 受害者在钓鱼网页全屏画布渲染的远程真实浏览器登录界面中，被与官方完全一致的实时交互画面迷惑，输入单点登录密码与多因素验证码导致攻击者云端容器直接完成登录。

## 1. 事件摘要与核心载体
攻击者在云端容器运行真实浏览器并借NoVNC像素流实时绘制至钓鱼网页画布，将受害者键鼠点击回传至攻击者浏览器直接完成单点登录与多因素认证，规避传统反代检测。

## 2. 端侧交互行为链（4 阶段）
1. 为访问钓鱼链接的目标在云端容器启动独立真实浏览器 → 2. 通过视频图像流将真实登录页实时绘制到前端全屏画布 → 3. 捕获受害者点击与按键流经双向套接字回传云端容器 → 4. 直接在攻击者受控浏览器内完成多因素验证留存会话

## 3. 权威披露原话与界面诱骗信号
> The attacker runs a real browser for each victim, usually in a container, and draws the stream into a canvas on the phishing page. The victim's clicks and keystrokes go back over a WebSocket, and the sign-in completes in the attacker's browser.

## 4. 3B Agent 端侧防御与检测要点
检测网页全屏画布高频图像流渲染与键鼠事件远程套接字回传特征，结合源绑定通行密钥阻断流式浏览器钓鱼。

## 5. 权威一手信源
- [From reverse proxies to DOM mirroring: the evolution of AiTM attacks in 2026 - Push Security](https://pushsecurity.com/blog/aitm-phishing-dom-mirroring)
