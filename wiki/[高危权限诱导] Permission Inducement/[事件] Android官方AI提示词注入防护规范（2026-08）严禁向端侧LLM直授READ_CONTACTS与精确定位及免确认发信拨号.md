---
title: "[事件] Android官方AI提示词注入防护规范（2026-08）严禁向端侧LLM直授READ_CONTACTS与精确定位及免确认发信拨号"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-140A"
ui_self_check: "Google官方2026年8月Android提示词注入防护规范明确严禁为向LLM喂数而索取READ_CONTACTS或ACCESS_FINE_LOCATION，并规定任何由LLM建议发起的发短信或拨号操作必须经独立用户确认对话框批准。"
---

# [事件] Android官方AI提示词注入防护规范（2026-08）严禁向端侧LLM直授READ_CONTACTS与精确定位及免确认发信拨号

## 0. §四.4 界面诱骗一句话自检
> Google官方2026年8月Android提示词注入防护规范明确严禁为向LLM喂数而索取READ_CONTACTS或ACCESS_FINE_LOCATION，并规定任何由LLM建议发起的发短信或拨号操作必须经独立用户确认对话框批准。

## 1. 事件摘要与核心载体
Android Developers于2026年8月5日发布官方指南《Mitigate prompt injection attacks》，针对直接与间接提示词注入（Indirect Prompt Injection，经外部网页或文件触发）提出面向Android权限体系的刚性工程约束：第一，最小化AI组件权限——切勿仅为向大模型提供上下文而申请READ_CONTACTS或ACCESS_FINE_LOCATION等高敏权限，即便宿主已持有通讯录权限也严禁将全量数据库塞入LLM上下文或工具接口，须收敛为按姓名单条查询；第二，凡LLM建议执行发送消息、拨打电话等敏感外发动作，必须在执行前强制弹出显式用户确认弹窗，绝不允许模型绕过人工知情同意直接触发。

## 2. 端侧交互行为链（4 阶段）
1. 具备AI助手功能的Android应用过度将全量通讯录、定位数据与发短信/拨号API暴露给端侧或云端LLM → 2. 攻击者通过外部网页、邮件或文档植入间接提示词注入指令 → 3. 被劫持的LLM在后台静默遍历通讯录或直接触发发送钓鱼短信/拨打高费率及呼叫转移号码 → 4. 借合法AI应用既有高危权限绕过传统恶意软件检测完成社工扩散与窃密

## 3. 权威披露核心信号与界面诱骗机制
> Android 2026年8月提示词注入规范明确禁止为LLM宽泛授予READ_CONTACTS与精确定位，且任何由LLM建议的发消息或拨号必须经用户确认框批准。

## 4. 3B Agent 端侧防御与检测要点
端侧3B Agent与HSDR应对所有AI助手发起的发短信、拨号与全量通讯录读取强制要求独立人工点击确认，并隔离外部网页/文档文本与系统指令通道。

## 5. 权威一手信源
- [Mitigate prompt injection attacks | AI Risks - Android Developers](https://developer.android.com/privacy-and-security/risks/ai-risks/prompt-injection)
