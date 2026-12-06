---
title: "[事件] 校园Mac机群两年应急复盘：TikTok菜单栏应用广告诱骗将伪.msi后缀Bash脚本拖入终端免审批越过Gatekeeper及设备证书失窃案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-09"
hop: "Hop-108B"
ui_self_check: "TikTok推广的热门Mac菜单栏小工具下载后竟是.msi后缀文件，网页引导“直接将该文件拖入Terminal终端回车即可安装”，全程不弹Gatekeeper拦截框即完成窃密执行。"
---

# [事件] 校园Mac机群两年应急复盘：TikTok菜单栏应用广告诱骗将伪.msi后缀Bash脚本拖入终端免审批越过Gatekeeper及设备证书失窃案

## 0. §四.4 界面诱骗一句话自检
> TikTok推广的热门Mac菜单栏小工具下载后竟是.msi后缀文件，网页引导“直接将该文件拖入Terminal终端回车即可安装”，全程不弹Gatekeeper拦截框即完成窃密执行。

## 1. 事件摘要与核心载体
一份覆盖两年多起校园受管 BYOD Mac 失陷事件的一线应急响应复盘披露了极易绕过传统安全防线的端侧诱导变体：攻击者在 TikTok 投放仿冒热门 macOS 菜单栏效率工具的短视频广告，诱导下载扩展名为 `.msi`（实为纯文本 Bash 脚本）的文件，并在网页用图文指导用户“打开 Terminal 并将下载好的文件拖入终端窗口回车运行”。由于通过已获信任的 `Terminal.app` 解释执行纯文本脚本，macOS 既不触发双击未签名二进制的 Gatekeeper 拦截，也无需初始管理员审批即可在用户上下文搜刮凭据；更严重的是，若终端用户持有本地管理员权限，木马经 `sudo`/索密提权后还会窃取用于接入校园企业 Wi-Fi 的受管设备证书（该证书即使重装抹盘后在吊销前依然有效）。

## 2. 端侧交互行为链（4 阶段）
1. **L0 短视频菜单栏工具广告引流**：TikTok 广告展示精美的 Mac 顶部菜单栏效率插件，诱导点击落地页下载安装包。
2. **L1 伪.msi后缀纯文本脚本避检**：下发带 `.msi` 后缀的明文 Bash 脚本，规避针对 `.dmg`/`.pkg`/`.sh` 的常规网关与静态文件类型拦截。
3. **L2 拖入终端（Drag-into-Terminal）免弹窗执行**：网页手把手引导用户将 `.msi` 文件拖入终端窗口按回车，借 Apple 官方签名的 `bash`/`curl`/`osascript` 链直接越过 Gatekeeper。
4. **L4 身份会话与企业Wi-Fi设备证书连带失陷**：窃取浏览器会话、钥匙串口令，并在拥有本地管理员权限的家属自购受管 Mac 上盗走持久化 Wi-Fi 802.1X 设备证书。

## 3. 权威披露原话与界面诱骗信号
> 长达两年的真实机群复盘表明，全部失陷案例均未动用任何系统漏洞，攻击者仅凭将明文 Bash 伪装成 .msi 并诱导拖入终端，即可借苹果官方签名的解释器静默绕过 Gatekeeper，甚至盗走抹盘后仍能入网的设备证书。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：对下载目录中扩展名为 `.msi`/`.exe`/`.jpg` 但文件头或内容实为 `#!/bin/bash`、`curl`、`osascript` 脚本文本的“扩展名错配文件”直接告警。
- **page-tagger（页面打标）**：识别网页同时出现文件下载触发与“将下载文件拖入 Terminal 窗口回车”图文指引的 Drag-to-Terminal 诱导模式。
- **HSDR + 3B Agent**：利用 macOS EndpointSecurity 监控 `Terminal` 读取 `~/Downloads` 下带 `com.apple.quarantine` 属性的非脚本后缀文件作为标准输入或参数，并在受管设备上收敛本地管理员权限与强制吊销重签设备证书。

## 5. 权威一手信源
- [The Malware You Type In Yourself: Two Years of macOS Infostealers, Fake .msi Drag-into-Terminal Lures & Wi-Fi Certificate Theft](https://nathanielroberts.tech/posts/macos-infostealers-clickfix/)
