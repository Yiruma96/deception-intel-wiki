# [事件] 假冒美国海关官方ESTA电子旅行授权高仿代办网骗取数倍审理费与护照卡密案

* **攻击类型**：金融欺诈 · 仿冒美国政府官方网站与电子旅行授权（ESTA）欺诈性代办收费及申请信息截留
* **活跃时间与地区**：2021 年 5 月–2026 年 1 月（美国海关与边境保护局 CBP 于 2021 年 5 月 26 日首次发布公开警示并于 2025 年 1 月 28 日更新；美国在台协会 AIT 于 2026 年 1 月 1 日发布最新警示） · 美国及全球通过免签计划（Visa Waiver Program, VWP）赴美的国际旅客（含台湾地区赴美旅客） · 定量指标：官方 ESTA 唯一申请门户的法定申请费为 **\$40.27**，而未经授权的第三方仿冒网站与欺诈邮件向旅客额外收取高额第三方收费，且 CBP 与 AIT 均不承担也不退还旅客支付给第三方网站的任何费用。
* **涉事软件与样本**：
  * 被冒充的官方机构与唯一官网：美国海关与边境保护局（U.S. Customs and Border Protection, CBP）、美国国土安全部（Department of Homeland Security, DHS）、美国在台协会（American Institute in Taiwan, AIT）；官方唯一 ESTA 在线申请网站为 `https://esta.cbp.dhs.gov`（官方说明页面为 `www.cbp.gov/esta`，跳转至 `https://www.cbp.gov/travel/international-visitors/esta`）
  * 涉诈载体：大量未获 DHS、美国政府或 AIT 认可、关联或授权的第三方仿冒网站（third-party sites）及欺诈电子邮件（e-mail scams）
  * 涉案域名 / 独立应用 / 哈希：原文未披露具体第三方仿冒域名列表或移动端安装包

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：面向赴美旅客投放欺诈邮件与高仿站点伪装美国政府官方门户

* **行为序列与强迫交互**：
  1. 针对计划依据美国免签计划（Visa Waiver Program, VWP）赴美的国际旅客及签证申请人，大量未经授权的第三方主体架设外观高度逼真的代办网站，并配合发送欺诈性电子邮件（e-mail scams）。
  2. 这类网站与邮件在视觉设计与文案编排上刻意迎合官方风格（designed to appear legitimate），试图误导国际旅客及公众，使其误以为自己正在访问美国政府官方网站（official U.S. government websites）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 欺诈性网站与电子邮件在页面及信函中刻意营造美国政府官方网站的视觉观感与公信力假象，并宣称可向签证申请人及外国旅客提供协助办理美国签证或电子旅行授权（ESTA）的服务。

#### 阶段 2：以“提供 ESTA 信息与代交申请”为名诱导离开官方 `.gov` 通道

* **行为序列与强迫交互**：
  1. 当 VWP 旅客在互联网检索如何申请 ESTA 或收到相关邮件引导时，会进入这些非 `.gov` 域名的第三方站点。
  2. 第三方站点虽实际上与美国国土安全部（DHS）、美国政府及 AIT 毫无隶属、合作或背书关系（not endorsed by, associated with, or affiliated in any way），却以“提供 ESTA 申请信息”及“代表 VWP 旅客提交 ESTA 申请（submit ESTA applications on behalf of VWP travelers）”为名留住访客在站内继续填报。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 第三方网站向免签计划旅客宣称提供「ESTA 申请信息指导」及「代为提交 ESTA 申请（help foreign travelers apply for ESTA / submit ESTA applications on behalf of VWP travelers）」服务，使旅客在未察觉非官方 `.gov` 域名的情况下进入代办表单流程。

#### 阶段 3：在非官方表单采集 ESTA 申请资料并收取额外代办费用

* **行为序列与强迫交互**：
  1. 旅客在被诱导的第三方网站内录入完整的 ESTA 申请个人与旅行资料，并按照站内收费流程完成线上缴费。
  2. 官方唯一门户 `https://esta.cbp.dhs.gov` 的法定申请费仅为 **\$40.27**；而这些第三方网站在既不代表美国政府运作的情况下，向旅客额外收取服务费用以换取代交申请。AIT 通报指出，此类网站虽然在外观上具有极强欺骗性，但其往往以商业代办名义在法律边缘运作（operate legally），导致普通旅客难以在支付前识别其非官方属性。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段第三方结账界面的逐字引号话术，施害方主要以代办 ESTA 申请名义在站内展示收费界面并向旅客收取第三方服务费用。

#### 阶段 4：费用不可追回与填报错误导致的入境延误或拒签风险

* **行为序列与强迫交互**：
  1. 旅客通过第三方网站完成付款与提交后，若事后发现并非官方站点或遭遇高额收费，美国海关与边境保护局（CBP）与 AIT 均明确无法退还旅客向第三方网站支付的任何款项，也不对第三方费用承担任何责任。
  2. 更具实质危害的是，经由第三方网站转交的 ESTA 申请信息可能在系统中出现错漏，旅客必须自行凭申请编号前往官方门户 `https://esta.cbp.dhs.gov/` 核对信息是否准确，否则将在抵达美国口岸时面临入境延误（delays when you arrive in the United States）。
  3. 若最终 ESTA 未获批准（ESTA denial），旅客将无法免签入境而必须改办美国签证，且被拒绝 ESTA 并不当然符合在 AIT 申请紧急签证预约的资格（CBP 与 AIT 亦无法披露 ESTA 拒批细节或直接解决拒批原因）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方进一步交互话术（付款完成并获取申请编号后，旅客风险主要体现为第三方费用无法退还及后续官方系统核验与入境障碍）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CBP Warns Against Third-Party Site Use for ESTA Applications](https://www.cbp.gov/newsroom/national-media-release/cbp-warns-against-third-party-site-use-esta-applications)
  * [Beware of ESTA Scams - American Institute in Taiwan](https://www.ait.org.tw/beware-of-esta-scams)
