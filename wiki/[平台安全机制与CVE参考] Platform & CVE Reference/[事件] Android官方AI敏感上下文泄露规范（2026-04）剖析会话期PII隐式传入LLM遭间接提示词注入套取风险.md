# [事件] Android官方AI敏感上下文泄露规范（2026-04）剖析会话期PII隐式传入LLM遭间接提示词注入套取风险

* **攻击类型**：AI 应用敏感信息泄露与间接提示词注入套取 / 训练数据记忆泄露（Training data leakage）与会话期上下文敏感数据泄露（Contextual data disclosure）
* **活跃时间与地区**：2026-04（Android Developers AI Risks 官方安全规范） · 全球 · 原文未披露具体在野发案数或涉案金额；涉及 GDPR 与 CCPA 等隐私合规风险及所有集成端侧模型或云端大模型 API 的 Android 应用
* **涉事软件与样本**：涉及 Android 端侧与云端 LLM 集成组件、应用隐私文件/偏好设置/敏感数据库、Firebase App Check、端侧机器学习（On-Device ML）以及差分隐私（differential privacy）/ 联邦学习（federated learning）技术栈；参考威胁框架为 OWASP Sensitive Information Disclosure、Google SAIF Sensitive Data Disclosure 与 SAIF Inferred Sensitive Data；本篇为 Android Developers 官方安全规范，无关联恶意样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高敏隐私数据进入模型训练集或应用会话上下文

* **行为序列与强迫交互**：
  1. **路径 A（训练数据记忆残留）**：若 Android 应用内打包的预训练模型或通过云端 API 调用的模型的训练集中包含个人身份信息（PII）、专有代码或内部文档，模型可能在后续推理中受特定提示词触发而原样复述（regurgitate）训练片段。
  2. **路径 B（会话期上下文暴露——Android 应用更紧迫的现实风险）**：在用户正常使用应用会话期间，应用允许用户主动向 LLM 输入个人身份信息（PII）以生成摘要，或者**在后台隐式（implicitly）将敏感数据传入 LLM 上下文**——包括用户姓名、电子邮箱、手机号码、位置数据、专有算法、财务数据、内部业务信息，乃至 API 密钥、认证令牌（authentication tokens）与系统配置细节。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

#### 阶段 2：恶意查询或提示词注入进入同一会话窗口

* **行为序列与强迫交互**：
  1. 攻击者通过构造特定查询语句（specific queries）或结合提示词注入手法（prompt injection techniques）介入与该 LLM 的交互。
  2. 由于大语言模型本身在语义机制上存在根本缺陷——**无法区分其处理过的公开数据与机密信息（inability to distinguish between public data and confidential information it has processed）**——一旦会话上下文中混入了未脱敏的 PII 或凭证，模型便无法对敏感上下文实施强制访问隔离。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱导/注入话术。

#### 阶段 3：LLM 响应吐出会话期 PII、商业机密与系统凭证

* **行为序列与强迫交互**：
  1. 在注入提示词或诱导性查询的操纵下，LLM 在生成回复时直接泄露此前会话中被显式输入或隐式传入的个人身份信息（姓名、邮箱、电话、定位）、专有算法、财务数据或后端 API 密钥与认证令牌，或原样吐出训练集中记忆的敏感碎片。
  2. 整个外泄过程通过合法应用自身的 LLM 对话/摘要接口完成，无需恶意程序单独触发高敏系统运行时权限弹窗即可绕过常规权限感知。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗原话。

#### 阶段 4：隐私合规违约、后端安全失陷与客户端多层拦截防线

* **行为序列与强迫交互**：
  1. 数据泄露直接引发四大后果：用户 PII 遭窃导致身份盗用及 GDPR / CCPA 严厉监管处罚（Privacy violations）；企业专有算法与财务信息外流（Intellectual property theft）；API 密钥与令牌泄露危及后端及其他关联服务（Security breaches）；以及引发应用卸载、差评与品牌声誉不可逆受损（Reputational damage）。
  2. 为阻断该链路，Android 官方要求实施多层纵深防御：
     * **前置清洗与最小化（Data sanitization & minimization）**：在任何用户输入或应用数据送入 LLM 前严格擦除并匿名化非必需 PII 与专有信息；高度敏感数据优先采用 **端侧机器学习（On-Device ML）**，确保数据不离开用户设备。
     * **最小权限与访问控制（Control access）**：不为 AI 组件授予非必要 Android 权限，严禁 LLM 直接访问敏感数据库、用户偏好或隐私文件（模型无权读取则无法被诱骗泄露）。
     * **客户端输出脱敏（Client-side redaction）**：在应用内构建输出扫描安全层，于响应展示给用户前正则/模式匹配信用卡号、API 密钥、社会保障号、电子邮箱等敏感模式，命中即阻断或脱敏。
     * **系统提示词护栏、隐私增强技术与主动红队**：在系统提示词中加入严禁披露个人及机密信息的显式约束；对从用户交互学习的应用引入差分隐私或联邦学习；结合 Firebase App Check 与常态化红队审计（red teaming）主动测试泄露路径。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗原话。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Prevent sensitive information disclosure | AI Risks - Android Developers](https://developer.android.com/privacy-and-security/risks/ai-risks/sensitive-information-disclosure)
