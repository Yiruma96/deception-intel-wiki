---
title: "[APT] TA456虚构健身网红社交账号长线建信诱导防务员工启用饮食表格宏植入Lempo案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "美国与中东防务行业"
date: "2021-07"
hop: "Hop-78B"
ui_self_check: "航空防务承包商员工在长期私聊建立信任的网盘与表格交互界面中，轻信虚构健身网红查看营养饮食调查表需解锁受保护内容的提示，点击启用宏导致侦察后门植入。"
---

# [APT] TA456虚构健身网红社交账号长线建信诱导防务员工启用饮食表格宏植入Lempo案

## 0. §四.4 界面诱骗一句话自检
> 航空防务承包商员工在长期私聊建立信任的网盘与表格交互界面中，轻信虚构健身网红查看营养饮食调查表需解锁受保护内容的提示，点击启用宏导致侦察后门植入。

## 1. 事件摘要与核心载体
伊朗关联组织运营虚构女性健身网红社交账号与防务承包商员工数月私聊建信，发送网盘链接投递定制营养调查电子表格，诱导点击启用宏按钮释放侦察脚本后门。

## 2. 端侧交互行为链（4 阶段）
1. 虚构健身与航空网红社交账号与防务员工数月私聊建信 → 2. 发送云网盘链接投递定制个人营养饮食调查表格 → 3. 表格界面提示启用内容以解锁宏功能诱使用户点击确认 → 4. 释放模块化脚本后门搜集主机与企业网络情报外传

## 3. 权威披露原话与界面诱骗信号
> TA456, an Iranian-state aligned actor, spent years masquerading as the persona “Marcella Flores” in an attempt to infect the machine of an employee of an aerospace defense contractor with malware.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体结合外部社交网盘来源标记与启用宏诱导画面，拦截办公表格进程写入持久化脚本任务。

## 5. 权威一手信源
- [I Knew You Were Trouble: TA456 Targets Defense Contractor with Alluring Social Media Persona - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/i-knew-you-were-trouble-ta456-targets-defense-contractor-alluring-social-media)
