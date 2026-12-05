---
title: "[事件] 邮件HTML附件伪造企业加密语音信箱声波播放器全页超链接诱输M365密码"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "美国/全球企业员工"
date: "2026-11"
ui_self_check: "受害者在浏览器打开邮件HTML附件渲染的“企业加密语音邮件播放器”声波界面及随后的高仿Microsoft 365登录框中，被“点击收听未接加密语音留言需验证企业身份”诱导点击并输入办公邮箱密码。"
tags:
  - "Hop-53B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 邮件HTML附件伪造企业加密语音信箱声波播放器全页超链接诱输M365密码

## 0. §四.4 界面诱骗一句话自检
> 受害者在浏览器打开邮件HTML附件渲染的“企业加密语音邮件播放器”声波界面及随后的高仿Microsoft 365登录框中，被“点击收听未接加密语音留言需验证企业身份”诱导点击并输入办公邮箱密码。

## 1. 事件摘要与核心载体
Barracuda 披露高隐蔽无脚本 HTML 语音信箱钓鱼波次：附件纯靠 HTML/CSS 渲染带加密徽章、时长与逼真音频声波图（waveform graphics）的企业安全语音门户，但底层用单一 `<a class="page-link">` 包裹整个页面，用户点击播放键或任意空白处均跳往攻击者服务器，经 CAPTCHA 后弹出预填邮箱的高仿 M365 登录框窃密。

## 2. 端侧交互行为链（4 阶段）
1. 发送常规业务语气的“未接加密语音留言”邮件诱导打开本地 `.html` 附件 → 2. 渲染带加密徽章与音频声波纹图的语音播放器界面，全页包裹单一 `<a>` 跳转链接 → 3. 点击播放图标或任意位置触发外跳并通过 CAPTCHA 拦截安全沙箱扫描 → 4. 弹出预填企业邮箱的高仿 Microsoft 365 登录框套取口令。

## 3. 权威披露原话与界面诱骗信号
> When opened, the attachment shows a convincing voicemail interface with security indicators and media controls... Rather than attaching hyperlinks to individual buttons, the attacker wrapped the entire page in a single <a> tag.

## 4. 3B Agent 端侧防御与检测要点
端侧将邮件落地的本地 `.html` 附件标记为不可信源，page-tagger 识别“全页包裹单一外跳链接的伪造媒体播放器 UI + 企业邮箱重登录框”组合并阻断输入。

## 5. 权威一手信源
- [Barracuda Networks: HTML Voicemail Phishing Scam Any Click Is a Trap](https://blog.barracuda.com/2026/11/23/html-voicemail-phishing-trap)
