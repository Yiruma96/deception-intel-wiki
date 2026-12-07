---
title: "[事件] Android官方AI敏感上下文泄露规范（2026-04）剖析会话期PII隐式传入LLM遭间接提示词注入套取风险"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-04"
hop: "Hop-140A"
ui_self_check: "Google官方2026年4月规范指出当Android应用在会话期将用户PII（姓名、手机号、邮箱、位置）显式或隐式传入LLM上下文时，因模型无法区分公开与机密数据，极易被后续提示词注入套取外泄。"
---

# [事件] Android官方AI敏感上下文泄露规范（2026-04）剖析会话期PII隐式传入LLM遭间接提示词注入套取风险

## 0. §四.4 界面诱骗一句话自检
> Google官方2026年4月规范指出当Android应用在会话期将用户PII（姓名、手机号、邮箱、位置）显式或隐式传入LLM上下文时，因模型无法区分公开与机密数据，极易被后续提示词注入套取外泄。

## 1. 事件摘要与核心载体
Android Developers于2026年4月21日发布《Prevent sensitive information disclosure》，系统剖析移动应用集成大模型时的两类敏感信息泄露路径——训练数据记忆回吐（Training data leakage）与更紧迫的会话上下文泄露（Contextual data disclosure）：当Android应用允许用户输入PII交由LLM摘要，或隐式将设备姓名、邮箱、手机号与实时位置拼入系统上下文时，模型本身缺乏机密与公开数据的语义隔离能力，一旦遭遇外部间接提示词注入即可将全部用户隐私数据直接吐出或借外部工具回传攻击者。

## 2. 端侧交互行为链（4 阶段）
1. Android应用在用户会话期间将姓名、手机号、位置或金融单据等PII显式/隐式拼入LLM上下文窗口 → 2. 攻击者经第三方网页、聊天消息或附件向同一会话注入对抗性提示词 → 3. LLM因无法区分机密上下文与外部不可信指令，在回复或工具调用中直接吐出用户敏感PII → 4. 导致身份盗用与隐私合规违约而全程不触发常规Android权限告警

## 3. 权威披露核心信号与界面诱骗机制
> Android 2026年4月规范警示LLM无法区分公开与机密数据，将用户PII隐式传入会话上下文后极易遭提示词注入套取引发隐私泄露。

## 4. 3B Agent 端侧防御与检测要点
端侧SG与3B Agent应对传给LLM上下文的文本实施前置PII脱敏与权限最小化裁剪，严禁在无显式授权下将剪贴板、位置或通讯录明细隐式注入提示词。

## 5. 权威一手信源
- [Prevent sensitive information disclosure | AI Risks - Android Developers](https://developer.android.com/privacy-and-security/risks/ai-risks/sensitive-information-disclosure)
