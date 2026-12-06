---
title: "[事件] Red Canary谱系溯源揭示Poseidon转售改名Odyssey并与Atomic Stealer共享内置AppleScript绕检索密架构案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球macOS用户与Web3从业者"
date: "2025-10"
hop: "Hop-105B"
ui_self_check: "受害者在Mac上遭遇不同品牌伪装下载包或终端粘贴指令触发密码框索密时，尽管外层C2协议与打包壳各异（分属Atomic、Poseidon或改头换面的Odyssey），底层均利用macOS系统预装AppleScript解释器的原生信任身份绕过常规安全检查弹出高度同构的系统密码框。"
---

# [事件] Red Canary谱系溯源揭示Poseidon转售改名Odyssey并与Atomic Stealer共享内置AppleScript绕检索密架构案

## 0. §四.4 界面诱骗一句话自检
> 受害者在Mac上遭遇不同品牌伪装下载包或终端粘贴指令触发密码框索密时，尽管外层C2协议与打包壳各异（分属Atomic、Poseidon或改头换面的Odyssey），底层均利用macOS系统预装AppleScript解释器的原生信任身份绕过常规安全检查弹出高度同构的系统密码框。

## 1. 事件摘要与核心载体
Red Canary威胁情报团队发表针对统治当代macOS窃密市场的三大主力家族——`Atomic Stealer (AMOS)`、`Poseidon Stealer`与`Odyssey Stealer`长达十个月的基因谱系追踪与技术对比报告：研究证实2024至2025年初极其活跃的`Poseidon Stealer`在经历转售后正式重塑品牌为**`Odyssey Stealer`**，且三者在核心交互诱骗层呈现出惊人的收敛性——全部将macOS内置的**`AppleScript`作为“通用妥协语言（Universal Language of Compromise）”**；由于AppleScript作为系统原生预装自动化组件天然享受操作系统内部组件信任，三大窃密家族通过内联或动态下发AppleScript操控应用、读取受控路径并弹出仿真系统密码输入框（配合各自的反分析检查、Ledger/Trezor桌面钱包篡改与LaunchAgent驻留微调），得以持续低成本绕过面向未知第三方二进制的传统安全防线。

## 2. 端侧交互行为链（4 阶段）
1. 黑产租户按目标场景选用AMOS、Poseidon或转售重塑后的Odyssey构建器生成伪装DMG安装器或伪验证粘贴脚本 → 2. 落地后统一调用macOS系统内置原生脚本引擎`AppleScript`执行核心交互，规避针对外部未签名ELF/Mach-O的静态拦截 → 3. 依托AppleScript原生UI桥接能力循环弹出伪装系统设置或更新校验的密码对话框，结合`dscl`实时核验口令真伪 → 4. 凭借骗取的明文开机密码解锁导出Keychain凭据，并按家族分支差异化搜刮Chromium/Safari扩展、硬件钱包目录与备忘录

## 3. 权威披露原话与界面诱骗信号
> Red Canary谱系对比研究指出，Poseidon在转售改名为Odyssey后与Atomic Stealer（AMOS）共享大量核心特征，三大主力macOS窃密家族均高度依赖系统原生内置的AppleScript作为“通用妥协语言”以绕过常规安全检查、操纵系统组件并诱导密码与钱包窃取。

## 4. 3B Agent 端侧防御与检测要点
面对SaaS窃密器频繁改名换壳（Poseidon → Odyssey → 新变种）的对抗态势，端侧HSDR应放弃追逐易变家族名与C2哈希，直接锁定三大家族不可替代的共性咽喉——“`osascript`非交互父进程调用 + `display dialog ... hidden answer`索密 + 紧随读取`login.keychain-db`与浏览器`Local Extension Settings`”。

## 5. 权威一手信源
- [Distinguishing Atomic, Odyssey (Rebranded Poseidon), and Poseidon Stealers on macOS: AppleScript as Universal Language of Compromise - Red Canary](https://redcanary.com/blog/threat-intelligence/atomic-odyssey-poseidon-stealers/)
