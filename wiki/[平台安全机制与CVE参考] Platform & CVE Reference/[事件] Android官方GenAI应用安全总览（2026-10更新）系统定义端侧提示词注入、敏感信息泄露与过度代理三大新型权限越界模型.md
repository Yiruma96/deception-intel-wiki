# [事件] Android官方GenAI应用安全总览（2026-10更新）系统定义端侧提示词注入、敏感信息泄露与过度代理三大新型权限越界模型

* **攻击类型**：生成式 AI 集成应用安全风险（Android GenAI App Risks）—— 提示词注入（Prompt Injection）、敏感信息泄露（Sensitive Information Disclosure）与过度代理（Excessive Agency）
* **活跃时间与地区**：2026-10 更新（官方指南标注持续更新以反映演进中的 AI 风险） · 全球 · 适用于所有在端侧集成生成式 AI（GenAI）能力的 Android 应用（原文未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：Android 端侧集成 GenAI / LLM 能力的第三方应用、机器学习即服务（MLaaS）提供方、LLM 代理绑定的函数与工具调用接口（Function Calling / Tools）；无特定恶意家族、包名、域名或哈希披露

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：端侧 GenAI 能力集成与功能授权（前置条件）

* **行为序列与强迫交互**：
  1. 开发者在 Android 应用中集成生成式 AI（GenAI）与大语言模型（LLM）能力，并将其接入应用上下文、敏感数据或机器学习即服务（MLaaS）后端。
  2. 应用为 LLM Agent 绑定函数调用（Functions）或工具（Tools），使模型具备在端侧或业务系统中代表用户/应用执行操作的能力，但未完善用户同意（User Consent）、输入校验（Validation）与访问控制（Access Controls）等防护机制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：投递对抗性输入触发提示词注入（Prompt Injection）

* **行为序列与强迫交互**：
  1. 攻击者构造恶意输入内容（Malicious Prompts），经由应用处理的用户或外部输入通道提交至端侧或云端关联的 GenAI 模型。
  2. 恶意提示词诱导模型绕过既定的安全策略（Security and Safety Policies），使其偏离原始指令边界并准备执行非预期行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：突破上下文隔离或劫持函数调用链

* **行为序列与强迫交互**：
  1. **敏感信息泄露路径**：模型在生成响应时将 LLM 自身或应用上下文中的机密数据输出给其他用户，或恶意攻击者利用系统缺陷套取内部逻辑；此外，若 MLaaS 服务商不安全地存储历史提示词，也会造成上下文机密数据暴露。
  2. **过度代理（Excessive Agency）越界路径**：针对绑定了函数调用（Function Calling）或工具的 LLM Agent，恶意提示词诱使模型触发非预期的函数/工具执行，在缺乏用户确认、参数校验和访问控制的情况下越权调用应用功能。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：数据泄露、未授权损毁与信任/合规冲击

* **行为序列与强迫交互**：
  1. 敏感信息泄露导致知识产权外泄、系统内部逻辑暴露及用户机密数据受损，并引发 GDPR、CCPA 等隐私法规合规处罚风险以及用户信任丧失与系统失陷（System Compromise）。
  2. 过度代理引发的函数滥用直接导致非预期数据损毁（Unintended Data Loss）或越权动作落地，损害用户对应用的信任。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mitigate AI risks in your app | AI Risks - Android Developers](https://developer.android.com/privacy-and-security/risks/ai-risks/risks-mitigations)
