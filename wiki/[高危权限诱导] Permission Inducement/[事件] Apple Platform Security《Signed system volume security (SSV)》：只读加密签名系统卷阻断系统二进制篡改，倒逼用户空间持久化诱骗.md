---
title: "[事件] Apple Platform Security《Signed system volume security (SSV)》：只读加密签名系统卷阻断系统二进制篡改，倒逼用户空间持久化诱骗"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-05"
hop: "Hop-146B"
ui_self_check: "Apple官方签名系统卷（SSV）安全文档明确macOS 11+在内核层对系统卷全部代码与非代码数据执行实时密码学签名校验并拒绝任何无Apple有效签名的修改，解释为何现代macOS恶意软件全面转向LaunchAgents/Login Items与恶意描述文件持久化。"
---

# [事件] Apple Platform Security《Signed system volume security (SSV)》：只读加密签名系统卷阻断系统二进制篡改，倒逼用户空间持久化诱骗

## 0. §四.4 界面诱骗一句话自检
> Apple官方签名系统卷（SSV）安全文档明确macOS 11+在内核层对系统卷全部代码与非代码数据执行实时密码学签名校验并拒绝任何无Apple有效签名的修改，解释为何现代macOS恶意软件全面转向LaunchAgents/Login Items与恶意描述文件持久化。

## 1. 事件摘要与核心载体
Apple官方《Signed system volume security》阐明了自macOS 11起落地的签名系统卷（SSV）防篡改机制：操作系统核心内容存放于独立的只读加密签名卷，内核在运行时实时校验每一个代码与非代码数据块的Apple密码学签名，任何未经Apple签名的篡改都将被直接拒绝。由于攻击者无法再通过替换系统核心二进制或注入系统卷实现隐蔽驻留，现代macOS恶意软件（AMOS、Poseidon、Cthulhu、Banshee等）全面转向用户可写空间（~/Library/LaunchAgents、Login Items、浏览器扩展与.mobileconfig描述文件）并通过社会工程学诱导用户亲手放行。

## 2. 端侧交互行为链（4 阶段）
1. macOS 11+ SSV在内核层实时校验系统卷密码学签名，彻底封堵传统篡改系统核心二进制的持久化手段 → 2. 攻击者被迫将持久化驻留全面迁移至用户目录LaunchAgents、登录项（Login Items）、Safari扩展与配置描述文件等用户态边界 → 3. 结合macOS 13+登录项变更强通知，黑产进一步配套伪装系统更新/驱动提示话术以安抚受害者不要清理异常后台项 → 4. 端侧防线据此可高精准聚焦于用户态LaunchAgents/Login Items、浏览器扩展与描述文件的异常新增监控

## 3. 权威披露核心信号与界面诱骗机制
> macOS签名系统卷（SSV）在内核运行时拒绝任何无Apple签名的系统数据篡改，将恶意软件持久化全面收敛至LaunchAgents、登录项与描述文件等用户态入口。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应重点盯防非公证或刚经Terminal/DMG落地的程序写入~/Library/LaunchAgents、注册Login Items或安装描述文件的用户态持久化链条。

## 5. 权威一手信源
- [Signed system volume security - Apple Support](https://support.apple.com/guide/security/signed-system-volume-security-secd698747c9/web)
