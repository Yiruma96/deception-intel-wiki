---
title: "[事件] 伪造主机服务器磁盘配额已满告警邮件诱导管理员在克隆cPanel登录框输入根凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2026-05"
hop: "Hop-79B"
ui_self_check: "网站管理员在收到伪装自有服务器发出的磁盘配额已满或证书异常紧急告警后被引导至高仿cPanel管理后台登录框并输入服务器管理账号与密码。"
---

# [事件] 伪造主机服务器磁盘配额已满告警邮件诱导管理员在克隆cPanel登录框输入根凭据案

## 0. §四.4 界面诱骗一句话自检
> 网站管理员在收到伪装自有服务器发出的磁盘配额已满或证书异常紧急告警后被引导至高仿cPanel管理后台登录框并输入服务器管理账号与密码。

## 1. 事件摘要与核心载体
攻击者伪造源自目标自有域名的系统告警邮件，谎称网站磁盘空间配额已满或邮箱存储即将耗尽，诱导运维管理员点击扩容核查链接进入像素级克隆的cPanel控制面板登录界面并提交高权限主机管理凭据。

## 2. 端侧交互行为链（4 阶段）
1. 伪造发件人头投递域名磁盘配额已满或存储超限紧急系统邮件 → 2. 诱导网站管理员点击清理空间或核查配额操作链接 → 3. 浏览器渲染像素级克隆的cPanel服务器管理登录表单 → 4. 窃取管理员输入的服务器账号密码以接管主机与篡改站点

## 3. 权威披露原话与界面诱骗信号
> hoping that you will enter your cPanel login credentials

## 4. 3B Agent 端侧防御与检测要点
严格校验系统告警邮件原始发件服务器地址与身份认证记录，结合浏览器端高权限主机控制面板视觉指纹与真实托管域名比对阻断凭据提交。

## 5. 权威一手信源
- [cPanel Support - Receiving disk quota warning phishing emails](https://support.cpanel.net/hc/en-us/articles/1500008320082-Receiving-WARNING-The-domain-yourdomain-com-has-reached-their-disk-quota-or-the-email-account-yourmail-yourdomain-com-storage-is-almost-full-emails)
- [cPanel Support - Distinguishing legitimate cPanel emails from spoofed emails](https://support.cpanel.net/hc/en-us/articles/4405224429591-I-received-a-suspicious-email-claiming-to-be-from-cPanel-is-it-legitimate)
