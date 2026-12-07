---
title: "[事件] Android官方AI风险规范（Excessive Agency，2026-04）确立端侧LLM智能体最小工具权限与关键操作人工二次确认防线"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-04"
hop: "Hop-139A"
ui_self_check: "Google官方2026年4月Android AI安全规范直指“过度代理（Excessive Agency）”风险：向端侧LLM暴露宽泛API、开放式Intent或Runtime.getRuntime().exec()将使恶意提示词直接驱使智能体越权执行系统级高危操作。"
---

# [事件] Android官方AI风险规范（Excessive Agency，2026-04）确立端侧LLM智能体最小工具权限与关键操作人工二次确认防线

## 0. §四.4 界面诱骗一句话自检
> Google官方2026年4月Android AI安全规范直指“过度代理（Excessive Agency）”风险：向端侧LLM暴露宽泛API、开放式Intent或Runtime.getRuntime().exec()将使恶意提示词直接驱使智能体越权执行系统级高危操作。

## 1. 事件摘要与核心载体
Android Developers官方AI安全指南《Mitigate excessive agency vulnerabilities》（2026年4月发布）针对集成大模型与工具调用（Function Calling）的Android应用制定了端侧最小权限规范：攻击者可通过间接提示词注入诱骗拥有宽泛工具权限的LLM滥用其代理能力（如反复触发数据库/网络请求造成资源耗尽，或调用高危系统接口）；官方确立四大端侧防线——最小化工具箱与单一职责工具、严禁向LLM暴露Runtime.getRuntime().exec()等强系统API、对高敏动作强制保留人工知情确认（Keep a human in charge），以及严格的输入输出与后端校验。

## 2. 端侧交互行为链（4 阶段）
1. 集成端侧AI智能体功能的Android应用被授予广泛系统API、开放Intent或Shell命令执行权限 → 2. 攻击者通过外部网页、通知或文档向该AI智能体植入间接提示词注入载荷 → 3. 载荷利用智能体过度代理（Excessive Agency）缺陷，驱动其调用未受限的敏感工具或Runtime.getRuntime().exec() → 4. 绕过用户知情同意静默完成越权数据外泄、改设配置或资源耗尽攻击

## 3. 权威披露核心信号与界面诱骗机制
> Android 2026年4月官方AI规范强调必须对端侧LLM工具箱实施最小权限隔离，严禁暴露Runtime.getRuntime().exec()，关键操作须强制人工二次确认。

## 4. 3B Agent 端侧防御与检测要点
端侧3B Agent与HSDR应对所有集成LLM Function Calling的应用实施高敏API调用白名单与人工显式确认弹窗门控，阻断提示词注入驱动的无确认越权执行。

## 5. 权威一手信源
- [Mitigate excessive agency vulnerabilities | AI Risks - Android Developers](https://developer.android.com/privacy-and-security/risks/ai-risks/excessive-agency)
