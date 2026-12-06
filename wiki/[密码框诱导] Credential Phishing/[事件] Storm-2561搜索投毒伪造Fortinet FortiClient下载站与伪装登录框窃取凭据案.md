---
title: "[事件] Storm-2561搜索投毒伪造Fortinet FortiClient下载站与伪装登录框窃取凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2026-03"
hop: "Hop-77B"
ui_self_check: "运维与办公人员在仿冒FortiClient下载门户及伪装客户端弹出的图形登录对话框中，被官方品牌外观与连接认证提示诱导，运行木马安装包并输入虚拟专网账号口令。"
---

# [事件] Storm-2561搜索投毒伪造Fortinet FortiClient下载站与伪装登录框窃取凭据案

## 0. §四.4 界面诱骗一句话自检
> 运维与办公人员在仿冒FortiClient下载门户及伪装客户端弹出的图形登录对话框中，被官方品牌外观与连接认证提示诱导，运行木马安装包并输入虚拟专网账号口令。

## 1. 事件摘要与核心载体
威胁团伙利用搜索排名投毒搭建高仿FortiClient下载门户，诱导用户运行滥用数字签名的伪装安装包，弹出逼真的图形登录框窃取虚拟专网凭据并跳转官网掩护。

## 2. 端侧交互行为链（4 阶段）
1. 利用搜索优化将仿冒FortiClient下载站推至结果前列 → 2. 诱导用户下载运行伪装虚拟专网客户端安装包 → 3. 弹出像素级模仿正版客户端的登录窗口套取接入凭据 → 4. 窃取凭据与配置后提示错误并跳转官方网站消除怀疑

## 3. 权威披露原话与界面诱骗信号
> The fake VPN client presents a graphical user interface that closely mimics the legitimate VPN client, prompting the user to enter their credentials.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体拦截非官方发布者签名进程弹出的仿冒虚拟专网登录窗体，阻断未知安装包读取本地网关配置。

## 5. 权威一手信源
- [Storm-2561 uses SEO poisoning to distribute fake VPN clients for credential theft - Microsoft Security](https://www.microsoft.com/en-us/security/blog/2026/03/12/storm-2561-uses-seo-poisoning-to-distribute-fake-vpn-clients-for-credential-theft/)
