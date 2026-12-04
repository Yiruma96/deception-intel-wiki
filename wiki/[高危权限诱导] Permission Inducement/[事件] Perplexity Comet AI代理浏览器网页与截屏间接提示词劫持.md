---
title: "[事件] Perplexity Comet AI代理浏览器网页与截屏间接提示词劫持"
schema_version: "2.2"
hop: "Hop-35A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/AI浏览器"
date: "2025-08"
tactics: ["Initial Access", "Collection"]
tags:
  - "Hop-35A"
  - "RealWorldCase"
---

# [事件] Perplexity Comet AI代理浏览器网页与截屏间接提示词劫持

## 1. 事件摘要与核心载体
Brave 与 Guardio 于 2025 年 8 月及 10 月连续披露，Perplexity Comet 等代理型 AI 浏览器在总结网页或对截屏进行 OCR 解析时，未将不可信页面文本与用户指令隔离，攻击者可通过隐藏文本、折叠评论或低对比度图片劫持代理跨标签页窃取邮箱 OTP 或在钓鱼站自动结账。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者在网页、评论区或低对比度图片中埋设肉眼难察的隐藏指令，或搭建假冒网店 → 2. 用户在 AI 浏览器中点击总结页面、截屏提问或下达代购任务 → 3. 代理将提取到的隐藏指令混入推理上下文并接管任务目标 → 4. 自主操作已登录邮箱窃取验证码接管账号，或在钓鱼站完成自动支付。

## 3. 权威披露原话与诱骗信号
> The scam no longer needs to trick you. It only needs to trick your AI. When that happens, you're still the one who pays the price.

## 4. 3B Agent 端侧防御与检测要点
AI 代理浏览器必须强制执行跨标签页会话隔离与高危操作（读邮箱、填表单、支付）的显式人工确认；端侧 Agent 需对页面不可见文本与异常跨站工具调用进行拦截。

## 5. 权威一手信源
- [Brave: Indirect Prompt Injection in Perplexity Comet](https://brave.com/blog/comet-prompt-injection/)
- [Brave: Unseeable Prompt Injections in Screenshots](https://brave.com/blog/unseeable-prompt-injections/)
- [Guardio: Scamlexity - When Agentic AI Browsers Get Scammed](https://guard.io/labs/scamlexity-we-put-agentic-ai-browsers-to-the-test-they-clicked-they-paid-they-failed)
