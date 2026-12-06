---
title: "[事件] Adload伪造音视频工具官网下发定制磁盘映像诱导手动放行并驻留本地代理案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-01"
hop: "Hop-84B"
ui_self_check: "受害者在仿冒音视频软件下载页及定制磁盘映像挂载画布中，被图文操作指南诱导手动右键打开未签名程序以绕过公证拦截并在授权弹窗输入管理员密码。"
---

# [事件] Adload伪造音视频工具官网下发定制磁盘映像诱导手动放行并驻留本地代理案

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒音视频软件下载页及定制磁盘映像挂载画布中，被图文操作指南诱导手动右键打开未签名程序以绕过公证拦截并在授权弹窗输入管理员密码。

## 1. 事件摘要与核心载体
Adload团伙通过恶意广告伪造音视频软件官网，利用定制磁盘映像指引用户右键放行公证拦截并输入密码，在后台驻留本地中间人代理持续劫持搜索流量。

## 2. 端侧交互行为链（4 阶段）
1. 恶意搜索广告引流至伪造音视频工具官网下发磁盘映像 → 2. 定制挂载窗口背景指导用户右键打开绕过系统公证与门禁 → 3. 弹出权限认证框获取管理员密码写入多层守护进程与定时任务 → 4. 部署隐藏中间人证书与本地代理服务持续劫持浏览器流量

## 3. 权威披露原话与界面诱骗信号
> These are typically unsigned and the user is provided instructions on how to open the application by bypassing Apple's built-in Gatekeeper and XProtect safeguards.

## 4. 3B Agent 端侧防御与检测要点
对未经公证磁盘映像的手动放行链实施终端行为监测，重点识别异常本地代理服务与多路径定时持久化任务。

## 5. 权威一手信源
- [How AdLoad macOS Malware Continues to Adapt & Evade - SentinelOne](https://www.sentinelone.com/labs/how-adload-macos-malware-continues-to-adapt-evade/)
- [A Threat Hunter's Guide to the Mac's Most Prevalent Adware Infections 2022 - SentinelOne](https://www.sentinelone.com/labs/a-threat-hunters-guide-to-the-macs-most-prevalent-adware-infections-2022/)
