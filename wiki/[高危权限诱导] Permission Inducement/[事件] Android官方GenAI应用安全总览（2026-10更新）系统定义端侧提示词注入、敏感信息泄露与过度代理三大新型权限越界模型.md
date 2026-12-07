---
title: "[事件] Android官方GenAI应用安全总览（2026-10更新）系统定义端侧提示词注入、敏感信息泄露与过度代理三大新型权限越界模型"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-139A"
ui_self_check: "Google于2026年10月更新Android GenAI安全总览，将提示词注入（Prompt Injection）、敏感上下文泄露与过度代理列为移动AI应用三大核心威胁，明确要求开发方为AI函数调用补齐用户同意与访问控制。"
---

# [事件] Android官方GenAI应用安全总览（2026-10更新）系统定义端侧提示词注入、敏感信息泄露与过度代理三大新型权限越界模型

## 0. §四.4 界面诱骗一句话自检
> Google于2026年10月更新Android GenAI安全总览，将提示词注入（Prompt Injection）、敏感上下文泄露与过度代理列为移动AI应用三大核心威胁，明确要求开发方为AI函数调用补齐用户同意与访问控制。

## 1. 事件摘要与核心载体
Android Developers于2026年10月2日更新官方指南《Mitigate AI risks in your app》，将OWASP LLM核心风险正式映射至Android端侧应用架构：涵盖（1）Prompt Injection（恶意输入诱导模型绕过安全策略并执行非预期操作）、（2）Sensitive Information Disclosure（模型输出或MLaaS上下文泄露机密用户数据引发合规与信任风险）、（3）Excessive Agency（恶意提示词滥用LLM绑定的函数调用导致未授权数据损毁或越权操作），并明确要求应用在端侧为所有AI触发动作落实用户同意（User Consent）、输入验证与访问控制。

## 2. 端侧交互行为链（4 阶段）
1. 终端用户安装并授权集成了生成式AI助手与跨应用上下文读取能力的Android应用 → 2. 攻击者借助外部消息、网页或文档投递对抗提示词触发Prompt Injection → 3. 模型突破系统安全边界，在回复中泄露应用上下文机密数据或滥用Function Calling发起未授权跨应用动作 → 4. 在不触发传统恶意软件静态特征的前提下完成新型语义级权限越界

## 3. 权威披露核心信号与界面诱骗机制
> Android 2026年10月GenAI安全总览将提示词注入、敏感信息泄露与过度代理确立为移动AI应用三大核心威胁，要求对AI函数调用强制落实用户同意与访问控制。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger与3B Agent应建立面向外部输入文本的提示词注入检测过滤层，并对AI助手跨应用访问敏感数据或触发敏感Intent实施显式权限隔离。

## 5. 权威一手信源
- [Mitigate AI risks in your app | AI Risks - Android Developers](https://developer.android.com/privacy-and-security/risks/ai-risks/risks-mitigations)
