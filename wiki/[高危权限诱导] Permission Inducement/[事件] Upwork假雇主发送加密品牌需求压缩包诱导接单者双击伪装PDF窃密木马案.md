---
title: "[事件] Upwork假雇主发送加密品牌需求压缩包诱导接单者双击伪装PDF窃密木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-04"
hop: "Hop-70B"
ui_self_check: "受害者在Upwork面试沟通及本地解压目录界面中，被假雇主保密项目需求与品牌素材包需输入密码解压查阅的话术诱导，手动解压并双击运行伪装成PDF文档图标的窃密程序导致浏览器凭据与钱包被盗。"
---

# [事件] Upwork假雇主发送加密品牌需求压缩包诱导接单者双击伪装PDF窃密木马案

## 0. §四.4 界面诱骗一句话自检
> 受害者在Upwork面试沟通及本地解压目录界面中，被假雇主保密项目需求与品牌素材包需输入密码解压查阅的话术诱导，手动解压并双击运行伪装成PDF文档图标的窃密程序导致浏览器凭据与钱包被盗。

## 1. 事件摘要与核心载体
SentinelOne与WithSecure披露针对Upwork等自由职业者的招聘窃密行动，攻击者冒充品牌广告雇主发送带解压密码的项目需求压缩包或DMG镜像，接单者解压后双击顶着PDF图标的MetaStealer或Ducktail木马，导致广告账户与加密钱包被盗。

## 2. 端侧交互行为链（4 阶段）
1. 假雇主在Upwork发布高预算营销或设计岗位并私信接单者面试 → 2. 以商业保密为由发送附带解压密码的品牌需求与任务简报压缩包 → 3. 接单者手动输入密码解压后看到伪装成PDF图标的可执行载荷或镜像 → 4. 双击运行后静默执行MetaStealer或Ducktail窃取浏览器Cookie与钱包

## 3. 权威披露原话与界面诱骗信号
> The macOS MetaStealer campaign targeted victims with social engineering lures like Advertising terms of reference and Brief_Presentation-Task_Overview.

## 4. 3B Agent 端侧防御与检测要点
端侧安全智能体应在加密归档解压后实时核验文件真实魔数（Magic Bytes）与显示图标的一致性，对伪装PDF图标的可执行程序直接阻断。

## 5. 权威一手信源
- [macOS MetaStealer Spreads in Targeted Attacks - SentinelOne](https://www.sentinelone.com/blog/macos-metastealer-new-family-of-obfuscated-go-infostealers-spread-in-targeted-attacks/)
- [Official Guide: How To Identify Scams on Upwork - Upwork](https://www.upwork.com/resources/upwork-scams)
