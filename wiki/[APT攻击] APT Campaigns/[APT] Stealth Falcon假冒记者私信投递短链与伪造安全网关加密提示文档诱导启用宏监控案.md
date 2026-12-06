---
title: "[APT] Stealth Falcon假冒记者私信投递短链与伪造安全网关加密提示文档诱导启用宏监控案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "中东地区"
date: "2016-05"
hop: "Hop-78B"
ui_self_check: "记者与公众人物在社交私信收到的加密访谈文档界面中看到冒充知名邮件安全厂商的受保护提示横幅，按界面指引点击启用宏按钮以解锁正文，触发后台监控脚本驻留。"
---

# [APT] Stealth Falcon假冒记者私信投递短链与伪造安全网关加密提示文档诱导启用宏监控案

## 0. §四.4 界面诱骗一句话自检
> 记者与公众人物在社交私信收到的加密访谈文档界面中看到冒充知名邮件安全厂商的受保护提示横幅，按界面指引点击启用宏按钮以解锁正文，触发后台监控脚本驻留。

## 1. 事件摘要与核心载体
定向攻击组织在社交平台假冒记者私信目标点击采访短链侧写环境，并发送内嵌伪造邮件安全厂商保护横幅的文档，诱导目标点击启用宏以阅读访谈提纲从而植入远控脚本。

## 2. 端侧交互行为链（4 阶段）
1. 虚构记者社交账号私信目标发送媒体访谈邀约与短链 → 2. 投递带有伪造知名邮件安全厂商受保护提示图的办公文档 → 3. 界面提示文档已加密保护请启用宏继续阅读诱使用户点击 → 4. 后台拉起编码脚本建立计划任务窃取浏览器与系统凭据

## 3. 权威披露原话与界面诱骗信号
> The image claims that “This Document Is Secured” and requests that the user “Please enable macros to continue.”

## 4. 3B Agent 端侧防御与检测要点
端侧智能体利用页面视觉模型识别办公文档内伪造安全厂商解密提示图，阻断启用宏后拉起后台脚本任务。

## 5. 权威一手信源
- [Keep Calm and Don't Enable Macros: Stealth Falcon Targets UAE Dissidents - Citizen Lab](https://citizenlab.ca/research/stealth-falcon/)
