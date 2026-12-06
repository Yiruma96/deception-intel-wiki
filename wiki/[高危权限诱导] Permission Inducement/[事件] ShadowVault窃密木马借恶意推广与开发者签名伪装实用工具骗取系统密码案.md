---
title: "[事件] ShadowVault窃密木马借恶意推广与开发者签名伪装实用工具骗取系统密码案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-07"
hop: "Hop-82A"
ui_self_check: "受害者在带有效开发者签名的伪装实用工具弹出的高仿系统权限密码窗口界面，被初始化软件需验证本机权限的话术欺骗，诱导输入macOS登录密码并交出钥匙串读取权。"
---

# [事件] ShadowVault窃密木马借恶意推广与开发者签名伪装实用工具骗取系统密码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在带有效开发者签名的伪装实用工具弹出的高仿系统权限密码窗口界面，被初始化软件需验证本机权限的话术欺骗，诱导输入macOS登录密码并交出钥匙串读取权。

## 1. 事件摘要与核心载体
暗网租售的ShadowVault伪装实用软件磁盘映像并滥用付费苹果开发者签名过审，诱导在高仿权限弹窗输入开机密码，迅速窃取钥匙串与加密钱包。

## 2. 端侧交互行为链（4 阶段）
1. 通过恶意广告与钓鱼站点分发携带有效开发者签名的伪装实用程序 → 2. 借助合法代码签名顺利通过系统门禁检查消除受害者安装戒心 → 3. 启动后弹出高仿系统权限认证对话框诱导用户输入本机开机密码 → 4. 一分钟内静默提取登录钥匙串、浏览器凭据与钱包助记词回传控制端

## 3. 权威披露原话与界面诱骗信号
> ShadowVault's developers offer a build signed with a legitimate Apple Developer signature for an additional fee. Using a valid signature enables threat actors to mimic legitimate software.

## 4. 3B Agent 端侧防御与检测要点
不唯开发者签名放行，结合行为基线拦截新近落地应用程序弹出伪造密码窗并批量读取钥匙串与钱包目录。

## 5. 权威一手信源
- [Guardz Uncovers A New Threat Targeting macOS – ShadowVault - Guardz](https://guardz.com/blog/guardz-uncovers-a-new-threat-targeting-macos-shadowvault/)
- [5 macOS Infostealers Making Waves Right Now - ReliaQuest](https://reliaquest.com/blog/5-macos-infostealers/)
