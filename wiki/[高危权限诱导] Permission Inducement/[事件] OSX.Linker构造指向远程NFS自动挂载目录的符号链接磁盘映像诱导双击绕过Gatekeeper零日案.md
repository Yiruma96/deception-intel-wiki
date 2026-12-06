---
title: "[事件] OSX.Linker构造指向远程NFS自动挂载目录的符号链接磁盘映像诱导双击绕过Gatekeeper零日案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2019-06"
hop: "Hop-86B"
ui_self_check: "受害者解压压缩包或挂载磁盘映像看到带正常应用图标的快捷入口，双击打开瞬间系统自动静默挂载远程NFS共享目录且未弹出任何Gatekeeper未公证拦截窗。"
---

# [事件] OSX.Linker构造指向远程NFS自动挂载目录的符号链接磁盘映像诱导双击绕过Gatekeeper零日案

## 0. §四.4 界面诱骗一句话自检
> 受害者解压压缩包或挂载磁盘映像看到带正常应用图标的快捷入口，双击打开瞬间系统自动静默挂载远程NFS共享目录且未弹出任何Gatekeeper未公证拦截窗。

## 1. 事件摘要与核心载体
安全研究员Filippo Cavallarin与Intego披露OSX.Linker样本实战化利用macOS未修补Gatekeeper绕过零日漏洞：攻击者在带开发者签名的磁盘映像或ZIP包内放入指向/net/远程服务器路径的符号链接并赋予逼真应用图标，由于macOS automount机制自动通过NFS挂载外部共享目录且不附加com.apple.quarantine隔离属性，用户双击图标时完全跳过Gatekeeper检查直接执行远程载荷。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者构造包含指向/net/远程主机共享目录符号链接的ZIP压缩包或签名磁盘映像 → 2. 为符号链接配置伪装实用软件或文档图标诱导macOS终端用户在访达窗口双击 → 3. 触发macOS底层automount服务通过NFS协议静默挂载远程恶意应用目录且无quarantine隔离标记 → 4. 完全绕过Gatekeeper公证与首次打开拦截弹窗直接在本机拉起远程可执行木马

## 3. 权威披露原话与界面诱骗信号
> Zip archives can contain symbolic links pointing to automount endpoints beginning with /net/, making macOS automatically mount a network share from a remote server using NFS and completely bypassing Gatekeeper.

## 4. 3B Agent 端侧防御与检测要点
在端侧结合SG + HSDR监控访达双击解析指向/net/自动挂载端点的符号链接行为，并对NFS外部挂载卷上的无隔离属性可执行文件强制补齐Gatekeeper校验。

## 5. 权威一手信源
- [New Mac Malware OSX/Linker Exploits Gatekeeper Bypass Bug that Apple Left Unpatched](https://thehackernews.com/2019/06/macos-malware-gatekeeper.html)
