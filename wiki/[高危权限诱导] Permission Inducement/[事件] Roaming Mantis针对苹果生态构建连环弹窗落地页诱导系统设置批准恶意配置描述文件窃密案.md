---
title: "[事件] Roaming Mantis针对苹果生态构建连环弹窗落地页诱导系统设置批准恶意配置描述文件窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "日本与亚太"
date: "2019-04"
hop: "Hop-86B"
ui_self_check: "苹果终端用户点击物流短信或被劫持网页时收到连续引导弹窗，按指示前往系统设置描述文件面板手动点击安装第三方签名配置后自动跳出高仿Apple ID登录页。"
---

# [事件] Roaming Mantis针对苹果生态构建连环弹窗落地页诱导系统设置批准恶意配置描述文件窃密案

## 0. §四.4 界面诱骗一句话自检
> 苹果终端用户点击物流短信或被劫持网页时收到连续引导弹窗，按指示前往系统设置描述文件面板手动点击安装第三方签名配置后自动跳出高仿Apple ID登录页。

## 1. 事件摘要与核心载体
卡巴斯基披露Roaming Mantis团伙专门针对苹果iOS与macOS生态上线配置描述文件钓鱼落地页，用户访问被DNS劫持或短信引导的链接时，网页连续弹出提示框指导用户下载带第三方开发者证书签名的mobileconfig配置描述文件并在系统设置中点击安装批准，生效后立即收集上传设备硬件信息并自动唤起高仿Apple ID与双重认证码钓鱼页。

## 2. 端侧交互行为链（4 阶段）
1. 通过路由器DNS劫持或快递短信将苹果生态终端引流至定制化描述文件诱导网页 → 2. 网页弹出分步消息框引导用户允许下载附带可疑开发者签名的配置描述文件 → 3. 诱导用户打开系统设置描述文件面板手动点击安装并确认信任第三方配置 → 4. 描述文件回传设备唯一标识并自动在浏览器拉起高仿Apple ID账密与2FA钓鱼表单

## 3. 权威披露原话与界面诱骗信号
> When an iPhone user visits this landing page, they sees pop-up messages guiding them to the malicious iOS mobile config installation. After installation of this mobile config, the phishing site automatically opens in a web browser.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger拦截网页连环弹窗分发的外部mobileconfig描述文件下载引导，并对含可疑WebClip或设备信息回传载荷的描述文件执行端侧阻断。

## 5. 权威一手信源
- [Roaming Mantis, part IV: Apple mobileconfig phishing](https://securelist.com/roaming-mantis-part-iv/90332/)
