---
title: "[事件] OBTS v7揭秘macOS窃密木马借Terminal继承TCC、利用弹窗疲劳骗权及Poseidon借xpc_pipe_routine无Plist断链执行"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-10"
hop: "Hop-124B"
ui_self_check: "macOS信息窃取器普遍通过派生在Terminal等已获授权进程上下文中直接继承TCC权限，或借助用户弹窗疲劳骗点允许，并可调用未公开xpc_pipe_routine/ROUTINE_SUBMIT无Plist让launchd代执行任意二进制断裂进程树。"
---

# [事件] OBTS v7揭秘macOS窃密木马借Terminal继承TCC、利用弹窗疲劳骗权及Poseidon借xpc_pipe_routine无Plist断链执行

## 0. §四.4 界面诱骗一句话自检
> macOS信息窃取器普遍通过派生在Terminal等已获授权进程上下文中直接继承TCC权限，或借助用户弹窗疲劳骗点允许，并可调用未公开xpc_pipe_routine/ROUTINE_SUBMIT无Plist让launchd代执行任意二进制断裂进程树。

## 1. 事件摘要与核心载体
Objective by the Sea v7演讲《TripWires in the Dark》（C. Wilhoit）系统总结macOS窃密木马（InfoStealers）与高阶代理（如Poseidon）规避TCC与行为审计的实战手法：面对TCC隐私框架，攻击者主要采取两条高成功率路线——一是直接在Terminal或已获授权宿主应用进程上下文中启动窃密载荷以零弹窗继承既有TCC权限，二是利用普通用户面对高频授权提示产生的“弹窗疲劳（Prompt Fatigue）”及急于使用软件的心理直接诱点批准；而在执行链隐藏侧，Poseidon代理利用鲜为人知的xpc_pipe_routine函数与ROUTINE_SUBMIT向launchd直接提交任务，无需落地任何Plist文件即可由launchd代为执行任意二进制，彻底打断传统父子进程溯源链。

## 2. 端侧交互行为链（4 阶段）
1. 窃密木马借ClickFix终端粘贴或宿主劫持切入已获TCC授权的Terminal/可信应用上下文，或反复触发授权框制造弹窗疲劳 → 2. 零新增告警继承或骗取目标目录与隐私资源的TCC访问权 → 3. 高阶载荷调用xpc_pipe_routine（ROUTINE_SUBMIT）无Plist直接向launchd提交执行任务以断裂父子进程链 → 4. 依托与载荷无关的Endpoint Security跨阶段行为规则（Payload-Agnostic Behavior Rules）方可稳定捕获完整窃密链

## 3. 权威披露核心信号与界面诱骗机制
> OBTS v7指出Terminal上下文TCC继承、用户弹窗疲劳与xpc_pipe_routine无Plist断链执行构成macOS窃密木马规避防线的三大核心手法。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需构建载荷无关的Endpoint Security行为链检测，重点关联Terminal非交互子进程批量访问敏感隐私目录及无对应Plist文件却经launchd新启动未知二进制的断链异常。

## 5. 权威一手信源
- [TripWires in the Dark - OBTS v7](https://objectivebythesea.org/v7/talks/OBTS_v7_cWilhoit.pdf)
