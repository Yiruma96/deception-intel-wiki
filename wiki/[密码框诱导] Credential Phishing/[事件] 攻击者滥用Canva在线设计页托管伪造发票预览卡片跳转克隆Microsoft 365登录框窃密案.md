---
title: "[事件] 攻击者滥用Canva在线设计页托管伪造发票预览卡片跳转克隆Microsoft 365登录框窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2024-05"
hop: "Hop-72A"
ui_self_check: "受害者在Canva在线海报预览界面被未读供应商发票共享文件需立即查看的话术诱导，点击二次查看按钮并在跳转弹出的克隆微软企业登录框中输入账号密码。"
---

# [事件] 攻击者滥用Canva在线设计页托管伪造发票预览卡片跳转克隆Microsoft 365登录框窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者在Canva在线海报预览界面被未读供应商发票共享文件需立即查看的话术诱导，点击二次查看按钮并在跳转弹出的克隆微软企业登录框中输入账号密码。

## 1. 事件摘要与核心载体
Abnormal披露攻击者利用高信誉Canva在线设计画布托管伪造供应商发票预览卡片与查看按钮，绕过企业邮件安全网关域名信誉检查，经多层重定向诱导财务与办公人员在克隆Microsoft 365登录页交出企业凭据。

## 2. 端侧交互行为链（4 阶段）
1. 发送包含Canva官方域名链接的VIEW SHARED FILES未读发票提醒邮件 → 2. 打开Canva在线画布展示伪造账单预览卡片诱导点击二次查看按钮 → 3. 触发两层自动重定向绕过邮件沙箱静态扫描 → 4. 弹出克隆Microsoft 365登录框窃取企业邮箱账号与密码

## 3. 权威披露原话与界面诱骗信号
> they are redirected to a Canva page designed to appear as an invoice notification with a second link. Should the target click on this second link to view the shared documents, they will be automatically redirected twice and then prompted by a fake Microsoft login page

## 4. 3B Agent 端侧防御与检测要点
对高信誉云端设计协作平台（Canva/Adobe Express）画布内的外跳按钮启用端侧浏览器实时视觉防钓鱼检测与FIDO2通行密钥保护。

## 5. 权威一手信源
- [Multi-Step Credential Phishing and Malware Attack Utilizes Canva and Fake Microsoft Login Page - Abnormal AI](https://abnormal.ai/threat-intelligence/digest/multi-step-credential-phishing-malware-attack-utilizes-canva-fake-microsoft-login-page)
