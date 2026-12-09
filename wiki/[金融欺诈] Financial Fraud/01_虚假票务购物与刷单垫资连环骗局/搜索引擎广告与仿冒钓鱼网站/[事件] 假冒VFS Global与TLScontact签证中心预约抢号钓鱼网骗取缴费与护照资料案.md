# [事件] 假冒VFS Global与TLScontact签证中心售卖预约名额及仿冒链接骗取预付款与个人信息案

* **攻击类型**：官方服务仿冒与钓鱼欺诈（Visa Appointment Scam / Brand Impersonation & Advance-Fee Fraud）
* **活跃时间与地区**：2025 年 9 月归档（官方反诈警示长期持续有效；TLScontact 公告页亦含 2026 年更新动态） · 全球范围（VFS Global 面向全球签证申请人发布警示，TLScontact 针对马达加斯加塔马塔夫 Toamasina 法国签证受理中心发布中介售号警示；原文未披露具体受害人数与涉案金额）
* **涉事软件与样本**：
  * **假冒官方机构与正版锚点域名**：
    * **VFS Global**：官方唯一签证预约网址为 `www.vfsglobal.com`；不法分子使用与 VFS Global 官方网站相似的仿冒钓鱼链接（fake website links similar to those of VFS Global），或假借 VFS Global 关联方/合作第三方身份行骗
    * **TLScontact**：法国驻马达加斯加领事馆官方授权签证代办机构（马达加斯加塔马塔夫中心 `Boulevard Ratsimilaho / Salazamay North, Toamasina, 501, Madagascar`，官方预约入口为 `app.visas-fr.tlscontact.com/onboarding/application-centre?country=mg`）
  * **欺诈接触渠道与载体**：仿冒官方链接与商标的钓鱼网站、社交媒体账号、电子邮件、短信（SMS）、电话以及声称代抢/转售签证预约名额的第三方中介（intermediaries）
  * **受窃信息与财产标的**：预先支付的虚假签证预约费、虚假增值服务费、虚假工作/移民安置费用，以及签证申请人的个人隐私信息（personal information / personal details）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（构建高仿官方链接与中介售号渠道）

* **行为序列与强迫交互**：
  1. **案例一（假冒 VFS Global 多渠道引流，VFS Global 官方反诈公告披露）**：不法分子利用签证申请人急于预约递签及获批的心理，在网页端架设外观及链接结构与 `www.vfsglobal.com` 高度相似的仿冒网站，同时通过社交媒体、电子邮件、短信（SMS）及电话主动接触潜在签证申请人、求职者或移民意向人士。
  2. **案例二（假冒或冒用 TLScontact 预约通道兜售号源，TLScontact 官方公告披露）**：针对马达加斯加塔马塔夫（Tamatave）法国签证中心的预约需求，非法第三方中介（intermediaries）在官方自主预约系统之外兜售所谓签证预约名额（selling visa appointments）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（假冒 VFS Global 与中介售号话术）】**
> * 施害方或虚假中介声称自己是 VFS Global 的关联/合作第三方机构或直接冒充 VFS Global，向签证申请人兜售签证预约名额（sell visa appointments）。
> * 施害方声称购买其所谓的“增值服务（value-added services）”或额外付费渠道可以加快签证审理速度、影响使领馆作出更快或正面的签证决定。
> * 针对求职或移民人群，施害方假借 VFS Global 名义提供虚假的工作安置（job placement）或移民服务机会，要求受害人支付相应费用。

#### 阶段 2：诱导进入仿冒官网与非官方沟通过程

* **行为序列与强迫交互**：
  1. 签证申请人点击与 `www.vfsglobal.com` 相似的仿冒网站链接，或脱离官方门户进入社交媒体、电子邮件、短信及电话沟通链路。
  2. 在访客进入仿冒网站或对接第三方中介后，页面或话术持续强化“通过非官方渠道付费可锁定预约名额或保障后续办理”的错觉（而官方实际规定预约完全免费、先到先得且仅可通过官方网站自助办理，第三方购得的预约名额亦无法获得官方承认）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（诱导提交信息与预付款话术）】**
> * 施害方通过电子邮件、短信或电话要求申请人提前支付预付款（upfront payments）。
> * 施害方在社交媒体、电子邮件、短信或电话中要求申请人提供并分享个人详细信息（personal information / personal details）。

#### 阶段 3：套取个人信息与收取虚假预付款

* **行为序列与强迫交互**：
  1. 在仿冒网站表单或社交媒体/邮件/短信/电话交互中，受害者按施害方要求提交个人身份与申请相关敏感信息（personal details）。
  2. 施害方诱导受害者向非官方收款渠道（而非 `www.vfsglobal.com` 仅针对特定国家收取的合规服务费或在签证申请中心现场缴费）支付“预约费”“加急增值服务费”或“虚假工作/移民安置费”。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：资金吞没、个人资料滥用与预约失效

* **行为序列与强迫交互**：
  1. 施害方卷走受害者预先支付的买号费、虚假服务费或工作/移民安置费，并将收集到的个人详细信息（personal details）用于后续恶意图谋（wrong intentions）。
  2. 受害者通过第三方中介付费购得的所谓签证预约无法得到 TLScontact 等官方签证中心承兑（unable to guarantee that any appointments procured via a third party will be honoured），且对使领馆的签证审批结果与时效没有任何实质加速作用，导致钱财损失与签证行程延误双重受损。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [VFS Global | #DoNotFallForFraud Official Advisory](https://www.vfsglobal.com/en/donotfallforfraud)
  * [Appointment booking scam alert - TLScontact Official](https://visas-fr.tlscontact.com/en-us/country/mg/vac/mgTMM2fr/scam-alert)
