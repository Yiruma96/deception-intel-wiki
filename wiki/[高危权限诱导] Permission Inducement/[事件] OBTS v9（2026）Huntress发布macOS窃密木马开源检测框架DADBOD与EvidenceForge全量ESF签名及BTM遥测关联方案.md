---
title: "[事件] OBTS v9（2026）Huntress发布macOS窃密木马开源检测框架DADBOD与EvidenceForge全量ESF签名及BTM遥测关联方案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-125B"
ui_self_check: "针对传统人工构造规则漏掉代码签名身份、BTM持久化项与完整进程谱系的痛点，Huntress在OBTS v9推出DADBOD与EvidenceForge，将ESF代码签名、Audit Token、BTM事件与Zeek网络流全量关联以精准捕获macOS窃密木马。"
---

# [事件] OBTS v9（2026）Huntress发布macOS窃密木马开源检测框架DADBOD与EvidenceForge全量ESF签名及BTM遥测关联方案

## 0. §四.4 界面诱骗一句话自检
> 针对传统人工构造规则漏掉代码签名身份、BTM持久化项与完整进程谱系的痛点，Huntress在OBTS v9推出DADBOD与EvidenceForge，将ESF代码签名、Audit Token、BTM事件与Zeek网络流全量关联以精准捕获macOS窃密木马。

## 1. 事件摘要与核心载体
在2026年Objective by the Sea v9（OBTS v9）大会上，Huntress首席macOS研究员Stuart Ashenbrenner发布面向macOS信息窃取器（Infostealer）的开源检测框架（DADBOD）与确定性ESF遥测生成工具EvidenceForge：直指当前AI狩猎与手工样本分析普遍缺失代码签名身份（signing_id、team_id、cdhash、is_platform_binary）、BTM后台启动项及完整进程血缘（Process Ancestry）等关键字段，提出将实时命令行参数（argv）、Audit Token、签名属性、BTM事件与Zeek网络流量深度关联的持久化跨会话检测范式，显著提升对新型变种macOS窃密木马的检出率。

## 2. 端侧交互行为链（4 阶段）
1. 新型macOS窃密木马持续通过假安装器、ClickFix与假密码框变换载荷外观规避静态查杀 → 2. 传统单次无状态检测缺乏完整进程血缘、代码签名属性与BTM持久化上下文关联 → 3. OBTS v9开源框架将ESF全量字段（argv/audit_token/signing_id/team_id/cdhash/BTM）与网络外联流统一关联 → 4. 形成跨会话记忆的端侧行为图谱，精准锁定窃密木马从诱骗落地到钥匙串外传的完整链条

## 3. 权威披露核心信号与界面诱骗机制
> OBTS v9强调捕获新型macOS窃密木马必须将ESF代码签名身份（signing_id/team_id/cdhash）、Audit Token、BTM持久化与进程谱系及网络外联全量关联。

## 4. 3B Agent 端侧防御与检测要点
端侧SG + HSDR可对齐EvidenceForge字段规范，在macOS侧持久化记录进程血缘、代码签名属性、BTM注册与出站外联关联图谱，提升跨阶段窃密行为识别精度。

## 5. 权威一手信源
- [#OBTS v9.0: Talks (DADBOD & EvidenceForge for macOS Infostealer Detection) - Objective by the Sea](https://objectivebythesea.org/v9/talks.html)
