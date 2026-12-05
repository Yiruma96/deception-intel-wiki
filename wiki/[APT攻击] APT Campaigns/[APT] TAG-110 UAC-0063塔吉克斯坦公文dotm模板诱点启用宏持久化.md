---
title: "[APT] TAG-110 UAC-0063塔吉克斯坦公文dotm模板诱点启用宏持久化"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-51A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "塔吉克斯坦政研"
date: "2025-02"
ui_self_check: "受害者在 Word 界面，被辐射安全或选举公文诱饵诱导点击启用宏，触发全局模板持久化后门。"
tags:
  - "Hop-51A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] TAG-110 UAC-0063塔吉克斯坦公文dotm模板诱点启用宏持久化

## 0. §四.4 界面诱骗一句话自检
> 受害者在 Word 界面，被辐射安全或选举公文诱饵诱导点击启用宏，触发全局模板持久化后门。

## 1. 事件摘要与核心载体
Recorded Future 2025 年披露俄关联组织 TAG-110（UAC-0063）向塔吉克斯坦政府与科研机构发送辐射安全与选举主题 `.dotm` 模板附件，诱骗在 Word 界面点击“启用宏”后写入 STARTUP 目录实现重启持久回连。

## 2. 端侧交互行为链（4 阶段）
1. 收到辐射安全/选举主题政务 `.dotm` 邮件附件 → 2. Word 打开文档后点击“启用内容/启用宏” → 3. 恶意宏向 Word STARTUP 全局模板目录写入载荷 → 4. 每次启动办公软件自动静默回连 C2。

## 3. 权威披露原话与界面诱骗信号
> shifted to using macro-enabled Word template files (.dotm files) rather than HATVIBE for the initial payload

## 4. 3B Agent 端侧防御与检测要点
默认禁用所有来自互联网的 Office `.dotm` 宏执行，并监控 Word STARTUP 目录的非授权模板写入。

## 5. 权威一手信源
- [Recorded Future: TAG-110 Targets Tajikistan With Macro-Enabled Docs](https://www.recordedfuture.com/research/russia-aligned-tag-110-targets-tajikistan-with-macro-enabled)
