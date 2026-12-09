# [事件] 假冒 Meta 版权违规封禁申诉页叠加认证表单盗取企业与创作者账号

* **攻击类型**：凭据钓鱼（Credential Phishing）/ 品牌冒充（Meta / Facebook）/ 分阶段身份与凭据诱骗及商业主页劫持
* **活跃时间与地区**：2024 年 12 月 20 日前后至 2025 年 5 月 · 全球多波次扩散；Check Point 监测波次已向逾 12,279 个邮箱地址投递，目标覆盖数百家企业，主要集中于欧盟（45.5%）、美国（45.0%）与澳大利亚（9.5%），并发现中文及阿拉伯语版本；Bitdefender 于 2025 年 5 月披露的后续波次波及美国、英国、爱尔兰、德国、法国、意大利、日本、澳大利亚、罗马尼亚、加拿大等地小微企业主
* **涉事软件与样本**：冒充平台为 Meta、Facebook、Facebook Business Page 与 Meta Privacy Center（隐私中心）；滥用 Salesforce 自动化邮件营销服务投递邮件（保留发件人地址 `noreply@salesforce.com`）；仿冒组件包括假冒 Facebook 徽标邮件模板、克隆版 Meta Privacy Center 页面、`Policy Violation Confirmation`（政策违规确认）表单及仿冒 Meta 仪表板风格的核验页；原文未披露具体恶意域名或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（滥用合法营销邮件渠道投递版权侵权/品牌违规告警）

* **行为序列与强迫交互**：
  1. **波次一（Check Point 披露，2024 年 12 月起）**：攻击者正常使用 Salesforce 自动化邮件营销服务发送钓鱼邮件，并未突破 Salesforce 系统或更改发件人标识，从而使恶意邮件得以携带可信的 `noreply@salesforce.com` 发件人地址向超过 12,279 个邮箱投递；邮件内嵌伪造的 Facebook 徽标，谎称收件人近期活动涉嫌违反版权法律。
  2. **波次二（Bitdefender 披露，2025 年 5 月）**：攻击者使用语法考究、排版高度贴近 Meta 官方风格的邮件模板，面向缺乏专职安全团队的小微企业主页管理员群发“品牌或广告政策违规”审查通知，并附带与目标所在地区或商业主页对应的个性化链接。
  3. 邮件以极具紧迫感的标题声称受害者的 Facebook 主页或广告账户因视觉元素与已注册品牌相似而被标记审查，敦促收件人立即点击邮件中的蓝底白字 `"Verify Content"` 按钮进行确认，否则将面临后续处理。
* **真实诱骗原话 / 界面文案**：

> **【版权侵权钓鱼邮件原话（Check Point 披露）】**
> * `"It has been reported that your recent activity might be in violation of copyright laws,"`（“据举报，您近期的活动可能违反了版权法律。”）
>
> **【品牌政策违规钓鱼邮件主题（Bitdefender 披露）】**
> * `"Please verify whether the name and branding elements displayed meet our current ad policy requirements."`（“请核实所展示的名称与品牌元素是否符合我们当前的广告政策要求。”）
> * `"Confirm that your business name and profile visuals are officially approved or licensed."`（“请确认您的企业名称及主页视觉素材已获得正式批准或授权。”）
> * `"Your Page’s Visual Language Is Under Formal Review."`（“您的主页视觉语言正在接受正式审查。”）
>
> **【钓鱼邮件正文实景文案（Bitdefender 报告原图提取）】**
> * `"Please Confirm the Content on Your Page"`（“请确认您主页上的内容”）
> * `"We're reaching out to confirm whether some of the content featured on your page was shared with proper permission. Certain design elements appear similar to those used by registered brands or organizations."`（“我们联系您是为了确认您主页上展示的部分内容是否在获得适当许可的情况下分享。某些设计元素似乎与已注册品牌或组织使用的元素相似。”）
> * `"Why we're contacting you:"` / `"- Visual assets that look like existing brand materials"` / `"- Text or layout resembling a known company"` / `"- Use of icons or style guides commonly associated with official entities"`（“我们联系您的原因：- 与现有品牌材料相似的视觉资产；- 类似知名公司的文本或版式；- 使用通常与官方实体关联的图标或风格指南”）
> * `"If you're authorized to use these assets, a quick confirmation will ensure no further issues. If not, adjustments may be required to avoid misunderstandings."`（“如果您获得授权使用这些资产，快速确认即可确保不再出现后续问题。若未获授权，则可能需要进行调整以避免误解。”）
> * `"Verify Content"`（“核验内容”）
> * `"This message was generated in accordance with Meta's brand policy framework."`（“本消息依据 Meta 品牌政策框架生成。”）

![阶段 1 实景（报告原图）：假冒 Meta 品牌政策违规核验邮件截图](../../assets/report_screenshots/p2_cred/www-bitdefender-com-93bd2275fe_5f1d8a84.png)

#### 阶段 2：诱导进入与克隆页面渲染（跳转高仿 Meta 隐私中心申诉页）

* **行为序列与强迫交互**：
  1. 受害企业主或主页管理员点击邮件中的 `"Verify Content"` 按钮或个性化链接后，浏览器跳转至攻击者搭建的伪造 Facebook 支持页面或克隆版 Meta Privacy Center（隐私中心）。
  2. 该克隆页面完整复刻了 Meta 官方徽标、法律免责声明以及真实 Meta 仪表板界面样式，并呈现名为 `"Policy Violation Confirmation"`（政策违规确认）的申诉表单。
  3. 表单正文以“若不配合提交申诉确认，将导致申诉处理延迟并最终永久删除主页与账号”作为高压威慑，迫使依赖 Facebook 获客与投放广告的商家放弃冷静核查。
* **真实诱骗原话 / 界面文案**：

> **【克隆隐私中心表单标题与永久删号威慑原话（Bitdefender 披露）】**
> * `"Policy Violation Confirmation"`（“政策违规确认”）
> * `"Failure to do so may result in delays in processing your appeal, which could lead to your page and account being permanently deleted."`（“未能按要求操作可能导致您的申诉处理延误，进而使您的主页与账号被永久删除。”）

#### 阶段 3：分阶段表单套取 PII 与账号凭据收割

* **行为序列与强迫交互**：
  1. **分阶段 PII 采集路径（Bitdefender 披露）**：与直接索要密码的传统钓鱼页不同，该变体采用分阶段诱导策略（staggered approach）以制造安全假象——首屏表单不直接索取 Facebook 密码，而是要求填写看似无害的“身份确认”字段，包括全名（Full name）、个人邮箱（Personal email）、企业邮箱（Business email）、手机号码（Phone number）与出生日期（Date of birth）。
  2. 一旦获取上述个人及企业联络信息，攻击者即可在后续阶段冒充 Meta 官方代表通过邮件或电话定向联系受害者，进一步诱骗其交出账号登录凭据，或直接利用账号恢复机制推进接管。
  3. **直接凭据核验路径（Check Point 披露）**：在版权侵权变体中，假冒 Facebook 支持页面则引导受害者直接输入账户详细凭据，并借页面文案暗示提供这些凭据详情是让账号进入“复核（reviewed）”流程而非被立即封禁的必要条件。
* **真实诱骗原话 / 界面文案**：

> **【克隆表单索取字段（Bitdefender 披露）】**
> * `"Full name"` / `"Personal email"` / `"Business email"` / `"Phone number"` / `"Date of birth"`（“全名 / 个人邮箱 / 企业邮箱 / 手机号码 / 出生日期”）
>
> **【原文转述话术（Check Point 披露）】**
> * 伪造 Facebook 支持页面通过提示文案向受害者暗示，填写并提交账户凭据信息对于使账号获得 `"reviewed"`（人工复核）而非被禁用至关重要。

#### 阶段 4：账户接管、主页篡改与广告账户盗刷

* **行为序列与强迫交互**：
  1. 攻击者利用套取的管理员登录凭据，或结合阶段 3 收集的 PII 通过二次社工跟进与账号恢复工具，夺取受害企业 Facebook 商业主页及管理员账户控制权。
  2. 进入后台后，攻击者迅速修改账户安全设置，阻止真实管理员重新取回访问权限，实现商业主页的永久性劫持。
  3. 攻击者随后可篡改主页内容、操控消息回复、删除原有帖文、借助主页既有的客户信任关系发布虚假帖文或钓鱼链接欺骗粉丝，并盗用关联的广告账户投放未授权欺诈广告，令企业遭受直接广告资金损失、客户信任流失及监管行业（如医疗、金融领域）合规与法律风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Facebook Copyright Infringement Phishing Campaign - Check Point Blog](https://blog.checkpoint.com/security/new-facebook-copyright-infringement-phishing-campaign)
  * [Facebook Business Page Phishing Scam Targets Small Businesses with Convincing 'Policy Violation' Emails - Bitdefender](https://www.bitdefender.com/en-gb/blog/hotforsecurity/facebook-business-page-phishing-scam-targets-small-businesses-with-convincing-policy-violation-emails)
