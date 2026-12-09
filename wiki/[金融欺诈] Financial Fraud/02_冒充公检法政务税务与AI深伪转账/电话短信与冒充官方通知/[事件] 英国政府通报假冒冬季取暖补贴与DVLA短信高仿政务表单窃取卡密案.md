# [事件] 英国政府通报假冒冬季取暖补贴与DVLA短信高仿政务表单窃取卡密案

* **攻击类型**：凭据与支付信息钓鱼（Credential Phishing / Smishing & Search-Ad Impersonation）——冒充英国政务部门（DWP、HMRC、DVLA）群发补贴申领、车辆税退税与账户确认短信/邮件，并搭建高仿 `GOV.UK` / DVLA 政务网站通过搜索误导广告诱导填写个人身份、银行账户及支付卡信息或额外收费
* **活跃时间与地区**：2024 年 – 2025 年 12 月（DVLA 于 2025 年 4 月 4 日首次通报并在 2025 年 12 月 12 日更新，披露 2024 年全年接报数据；英国养老金部 DWP 联合 HMRC 于 2025 年 10 月 15 日通报，指出冬季取暖补贴诈骗短信在 2025 年 6 月出现峰值后回落，随后于 2025 年 9 月 29 日起一周内再次激增） · 英国 · 定量指标：冒充政府官员的冬季取暖补贴诈骗短信举报量在 2025 年 9 月最后一周（9 月 29 日当周）较前一周（164 起）激增 153%；2024 年全年有近 20,000 名驾驶人致电 DVLA 联络中心举报欺诈活动
* **涉事软件与样本**：伪装机构为英国就业与养老金部（DWP）、英国皇家税务与海关总署（HMRC）以及英国驾驶与车辆牌照管理局（DVLA）；仿冒服务涉及冬季取暖补贴（Winter Fuel Payment）申领、驾驶执照申请（driving licence applications）、车辆税办理与退税（vehicle tax transactions / refund）及清洁空气区缴费（Clean Air Zone / CAZ payments）；官方通告未披露具体涉案钓鱼域名、短信发送号码或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：精准借势政策发放与税费节点的跨渠道触达

* **行为序列与强迫交互**：
  1. **冬季取暖补贴（Winter Fuel Payment）短信变体（2025 年 6 月 – 10 月）**：攻击者紧抓英国政府拟于 2025 年 11 月中旬至 12 月自动发放冬季取暖补贴、并在 10 月至 11 月寄发金额通知信的时间窗口，针对担心冬季取暖费用的低收入老年群体与退休人员，冒充 DWP 或 HMRC 政府官员大批量发送诈骗短信。
  2. 尽管官方冬季取暖补贴绝大部分自动发放、无需主动申请，诈骗短信仍公然邀请受害人“申请（apply）”补贴，并施加时间压力敦促其迅速行动、点击外链或下载附件。
  3. **DVLA 车税退税与信息确认变体（2024 年 – 2025 年 12 月）**：不法分子冒充 DVLA 发送电子邮件或短信，声称收件人可领取一笔丰厚的车辆税退税（hefty vehicle tax refund），或要求受害者“确认个人详情（confirm personal details）”，以此诱导点击邮件/短信中的链接。
  4. **搜索引擎广告与社交平台信息收割并行路径（DVLA 通报）**：除主动推送消息外，攻击者还在搜索引擎投放误导性广告（misleading adverts）将检索驾驶执照或车税服务的用户导流至高仿 DVLA 网站；同时收集车主在社交媒体晒出的驾照或 `V5C` 车辆登记证（log book）照片中的关键识别信息。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（DWP / HMRC 与 DVLA 官方通告间接引述）】**
> * 冒充 DWP / HMRC 冬季取暖补贴诈骗短信：冒充处理冬季取暖补贴申请的政府官员，邀请收件人立即“申请”该项补贴（inviting them to apply for a payment），并制造紧迫感催促受害者尽快紧急转账或提供个人及银行信息（wanting you to urgently transfer money or give personal information / ask for bank details by text）。
> * 冒充 DVLA 诈骗邮件与短信：要求受害者确认个人资料（如银行账户或支付信息），或声称收件人有资格获得一笔高额车辆税退税（claim you are entitled to a hefty vehicle tax refund）并附带跳转链接。

#### 阶段 2：诱骗点击外链或误导性搜索广告进入高仿政务网页

* **行为序列与强迫交互**：
  1. 老年受害者在冬季取暖支出的焦虑情绪与短信制造的“必须采取行动才能领到补贴”的误导下，点击短信链接或拨打/回复对方联系方式（DWP 指出不少受惊吓的老人甚至致电独立老人慈善热线 Independent Age 求助核实）。
  2. 驾驶人点击冒充 DVLA 的短信/邮件链接，或在搜索引擎中误点伪装成官方服务的付费误导广告后，进入外观看似正规的仿冒 DVLA 网站（websites that attempt to impersonate DVLA and may appear legitimate）。
* **真实诱骗原话 / 界面文案**：原文未披露跳转中间页具体提示语及高仿站点域名清单。

#### 阶段 3：高仿政务/缴费表单诱导填写银行卡与身份要素

* **行为序列与强迫交互**：
  1. 在冬季取暖补贴钓鱼流程中，攻击者通过高仿申请交互界面、短信回复或电话催促，诱导受害者提交银行账户详情（bank details）、个人身份信息，甚至要求其紧急向外转账（urgently transfer money）。
  2. 在 DVLA 钓鱼与高仿代办网站流程中，受害者被诱导在虚假页面内输入银行账户信息、支付卡详情与个人身份资料以“核验信息”或“领取退税”；而在仿冒 DVLA 服务站点办理驾照申请、车税缴纳或清洁空气区（CAZ）缴费时，站点还会诱导受害者支付在 `GOV.UK` 本可免费或以更低官费办理的额外加价费用（charge additional fees）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒页面与交互要求：以办理补贴申请、领取高额车税退税或确认驾驶人信息为由，要求填写个人详情、银行账户及支付卡信息，或在仿冒办事页收取额外的服务加价费用。

#### 阶段 4：资金盗取、额外收费与身份盗用/车辆套牌

* **行为序列与强迫交互**：
  1. 攻击者直接占有受害者转账资金，或利用套取的银行账户与支付要素实施盗刷与财产侵占（take your money or access your personal information），并在高仿代办页中非法收取高额附加费。
  2. 若受害者泄露了个人身份信息或曾在社交平台公开驾照 / `V5C` 登记证关键字段，犯罪分子还会进一步实施身份盗窃（steal your identity）乃至套牌克隆受害者车辆（clone your vehicle），导致受害者莫名收到并非本人造成的停车、拥堵或超速罚单。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体后续敲诈或二次话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Pensioners warned to stay alert as winter fuel payment scams surge by over 150% - GOV.UK](https://www.gov.uk/government/news/pensioners-warned-to-stay-alert-as-winter-fuel-payment-scams-surge-by-over-150)
  * [DVLA's top tips for avoiding scams - GOV.UK](https://www.gov.uk/government/news/dvlas-top-tips-for-avoiding-scams)
