---
title: "[事件] 新加坡CSA（SingCERT）安全公告SB-2024-038归档macOS快捷指令（Shortcuts）界面展示数据遭本地应用静默窥视漏洞"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "新加坡与全球"
date: "2024-09"
hop: "Hop-133B"
ui_self_check: "新加坡网络安全局（CSA / SingCERT）安全公告SB-2024-038披露影响macOS Ventura 13.7、Sonoma 14.7与Sequoia 15的Shortcuts隐私边界缺陷，本地恶意应用可免录屏TCC授权静默窥视快捷指令向用户展示的数据。"
---

# [事件] 新加坡CSA（SingCERT）安全公告SB-2024-038归档macOS快捷指令（Shortcuts）界面展示数据遭本地应用静默窥视漏洞

## 0. §四.4 界面诱骗一句话自检
> 新加坡网络安全局（CSA / SingCERT）安全公告SB-2024-038披露影响macOS Ventura 13.7、Sonoma 14.7与Sequoia 15的Shortcuts隐私边界缺陷，本地恶意应用可免录屏TCC授权静默窥视快捷指令向用户展示的数据。

## 1. 事件摘要与核心载体
新加坡网络安全局（CSA / SingCERT）在2024年9月18日发布的安全公告SB-2024-038中，重点归档了横跨macOS Ventura 13.7、macOS Sonoma 14.7与macOS Sequoia 15的Apple快捷指令（Shortcuts）隐私边界漏洞：本地普通恶意应用无需申请屏幕录制（Screen Recording）或辅助功能（Accessibility）TCC权限，即可静默观察Shortcuts向用户界面展示的敏感内容，为低权诱导应用在macOS上绕过TCC弹窗窥探用户自动化工作流数据提供了隐蔽侧信道。

## 2. 端侧交互行为链（4 阶段）
1. 低权限恶意应用伪装效率工具落地未修补的macOS终端，刻意不请求屏幕录制或完全磁盘访问TCC权限 → 2. 持续监测受害者运行包含敏感凭据、OTP或内部文档预览的macOS Shortcuts快捷指令 → 3. 利用Shortcuts隐私隔离漏洞免TCC弹窗静默读取快捷指令向用户展示的数据内容 → 4. 后台外泄敏感业务或个人凭据数据

## 3. 权威披露核心信号与界面诱骗机制
> 新加坡CSA安全公告SB-2024-038确认macOS Ventura/Sonoma/Sequoia曾存在允许本地应用免录屏授权观察Shortcuts向用户展示数据的隐私缺陷。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需审计macOS系统补丁基线，并监控未获TCC屏幕录制授权的低权进程异常监听Shortcuts相关XPC与窗口渲染数据的越界行为。

## 5. 权威一手信源
- [Security Bulletin 18 September 2024 (SB-2024-038) - CSA Singapore](https://www.csa.gov.sg/alerts-advisories/security-bulletins/2024/sb-2024-038)
