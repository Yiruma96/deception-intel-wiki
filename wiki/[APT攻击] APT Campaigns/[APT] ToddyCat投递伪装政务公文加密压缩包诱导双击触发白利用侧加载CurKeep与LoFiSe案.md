---
title: "[APT] ToddyCat投递伪装政务公文加密压缩包诱导双击触发白利用侧加载CurKeep与LoFiSe案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "中亚 / 东南亚 / 欧洲"
date: "2023-10"
hop: "Hop-72B"
ui_self_check: "亚欧政务与电信机构人员在解压密码保护的公文归档界面时，被伪装成峰会通知或行政命令标题的可执行文件与配套公文欺骗，双击运行重命名的合法签名程序从而触发恶意动态库侧加载。"
---

# [APT] ToddyCat投递伪装政务公文加密压缩包诱导双击触发白利用侧加载CurKeep与LoFiSe案

## 0. §四.4 界面诱骗一句话自检
> 亚欧政务与电信机构人员在解压密码保护的公文归档界面时，被伪装成峰会通知或行政命令标题的可执行文件与配套公文欺骗，双击运行重命名的合法签名程序从而触发恶意动态库侧加载。

## 1. 事件摘要与核心载体
Check Point与卡巴斯基披露ToddyCat向亚欧多国政府与电信部委发送加密归档鱼叉邮件，将带合法签名的白程序重命名为行政命令或峰会公文，诱导人员输入邮件密码解压双击，侧加载植入CurKeep后门与LoFiSe机密文件搜集器。

## 2. 端侧交互行为链（4 阶段）
1. 发送伪装行政命令或国际峰会通知的密码保护归档鱼叉邮件 → 2. 诱导政务人员输入正文密码解压并双击同名伪装公文可执行文件 → 3. 合法签名宿主程序启动并侧加载同目录恶意动态库规避查杀 → 4. 驻留CurKeep后门与LoFiSe搜集器周期性打包外传涉密办公文档

## 3. 权威披露原话与界面诱骗信号
> The threat actors behind the Stayin' Alive campaign utilize multiple unique loaders and downloaders, all connected to the same set of infrastructure, linked to ToddyCat.

## 4. 3B Agent 端侧防御与检测要点
端侧检测智能体应对加密归档解压目录内重命名合法签名程序侧加载未签名DLL的行为实施实时阻断，监控针对办公文档的全盘遍历行为。

## 5. 权威一手信源
- [Stayin' Alive - Targeted Attacks Against Telecoms and Government Ministries in Asia - Check Point Research](https://research.checkpoint.com/2023/stayin-alive-targeted-attacks-against-telecoms-and-government-ministries-in-asia/)
- [ToddyCat: Keep calm and check logs | Kaspersky Securelist](https://securelist.com/toddycat-keep-calm-and-check-logs/110696/)
