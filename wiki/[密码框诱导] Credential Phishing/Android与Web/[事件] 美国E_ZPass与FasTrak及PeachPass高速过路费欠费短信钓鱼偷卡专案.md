# [事件] 美国E_ZPass与FasTrak及PeachPass高速过路费欠费短信钓鱼偷卡专案

* **攻击类型**：密码框诱导 · 冒充美国州级高速电子收费机构的大规模欠费催缴短信钓鱼（Smishing）与高仿缴费表单窃取银行卡及驾照身份信息
* **活跃时间与地区**：2024 年 1 月 1 日 — 2025 年 3 月 12 日（2024 年 3 月初跨州集中爆发，FBI IC3 于 2024 年 4 月 12 日发布 PSA240412 预警，FTC 于 2025 年 1 月发布消费者警示，FBI 亚特兰大外勤处于 2025 年 3 月 12 日发布紧急预警） · 美国东西海岸及多州（至少波及 3 个以上州并呈跨州流动转移态势，重点涉及佐治亚州及全美多地收费系统） · 定量指标：2024 年 3 月初至 4 月 12 日 FBI IC3 接获逾 **2,000 起**跨州投诉；针对佐治亚州 Peach Pass 的 IC3 投诉在 2024 年 1 月 1 日至 2025 年 2 月 28 日共 14 个月内累计 **1,720 起**，而 2025 年 3 月 1 日至 3 月 12 日不足两周内即暴增 **1,573 起**，已上报直接经济损失为 **3,643.42 美元**（FBI 指出实际受害人数远高于已上报统计）。
* **涉事软件与样本**：受仿冒机构：美国各州道路通行费征收服务机构（FBI 亚特兰大明确披露佐治亚州电子收费系统 **Peach Pass** 遭大规模冒充；本专案既有关联归档涵盖 `E-ZPass`、`FasTrak` 等全美东西海岸州立收费系统）；典型钓鱼域名：`https://myturnpiketollservices.com`（FBI IC3 披露用于冒充州收费机构的示例网址；短信链接按目标州收费服务名称定制仿冒域名，发信号码亦随州别动态轮换）；攻击载体：Smishing 短信与高仿过路费补缴网页；无本地下载样本。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨州无差别群发小额欠费与高额滞纳金恐吓短信

* **行为序列与强迫交互**：
  1. 攻击者面向全美各地手机用户大规模群发欠费短信，无论收信人近期是否实际驾车经过高速收费站，均可能收到催缴通知。
  2. 全美跨州投递的短信内容与话术模板高度雷同：首先冒充当地州立高速电子收费机构名称，随后给出一个金额相近且极具迷惑性的小额欠费（如 `$12.51`），并以远高于本金的逾期滞纳金（如 `$50.00`）制造违约焦虑，催促“立即付款（need to pay immediately）”。
  3. 攻击者会根据目标所在州动态更换发信手机号码，并将链接域名伪装为与当地高速收费机构名称近似的仿冒域名，以跨州流动式持续作案。
* **真实诱骗原话 / 界面文案**：

> **【FBI IC3 披露跨州高速欠费催缴短信原文】**
> * `"(State Toll Service Name): We've noticed an outstanding toll amount of $12.51 on your record. To avoid a late fee of $50.00, visit https://myturnpiketollservices.com to settle your balance."`（（州高速收费服务名称）：我们注意到您的记录中有一笔 12.51 美元的未结清通行费。为避免产生 50.00 美元滞纳金，请访问 https://myturnpiketollservices.com 结清余额。）
>
> **【原文转述话术】**
> * FTC 2025 年 1 月警示指出，涉诈短信会在毫无预警的情况下发来，声称收信人存在未缴通行费并要求立即支付（need to pay immediately），文中通常列明一个具体的所谓欠费美元金额并附带缴费链接。

#### 阶段 2：诱导点击高仿收费机构域名进入虚假缴费门户

* **行为序列与强迫交互**：
  1. 受害者在“若不及时结清十几美元小额欠费，将被额外加收 50 美元滞纳金”的恐吓驱动下，点击短信中内嵌的仿冒网址（如 `https://myturnpiketollservices.com` 或含对应州收费品牌字样的钓鱼链接）。
  2. 移动端浏览器直接跳转至高度模仿州立高速公路收费机构的在线缴费钓鱼网页。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 3：低门槛补缴表单诱输银行账户、信用卡及驾照信息

* **行为序列与强迫交互**：
  1. 虚假网页以“在线结清小额通行费余额”为由降低受害者警惕性，呈现高仿缴费结算表单。
  2. 表单不仅要求受害者输入银行账户信息或信用卡资料（bank or credit card info）以完成扣款，同时在流程中诱骗受害者提交个人身份信息，包括驾照号码（driver's license number）等高敏感字段。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体表单字段逐字文案。

#### 阶段 4：金融账户盗刷与跨渠道身份盗窃收割

* **行为序列与强迫交互**：
  1. 受害者一旦在钓鱼页点击提交，攻击者即在后台实时捕获其银行卡/银行账户凭据与驾照号等个人身份信息（PII）。
  2. 攻击者不仅直接盗取资金、发起未授权刷卡交易（仅 FBI 亚特兰大截至 2025 年 3 月 12 日统计的 Peach Pass 相关已报案损失已达 `$3,643.42`，实际受害规模更大），还可利用窃取的驾照号码及身份信息进一步实施身份盗窃（Identity Theft）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FBI IC3 Public Service Announcement I-041224-PSA: Smishing Scam Regarding Road Toll Collection Services (2024-04-12)](https://www.ic3.gov/PSA/2024/PSA240412)
  * [FTC Consumer Alert: Got a Text About Unpaid Tolls? It's Probably a Scam (2025-01)](https://consumer.ftc.gov/consumer-alerts/2025/01/got-text-about-unpaid-tolls-its-probably-scam)
  * [FBI Atlanta Field Office: Warning on Surge of Peach Pass Toll Smishing Scams (2025-03)](https://www.fbi.gov/contact-us/field-offices/atlanta/news/fbi-atlanta-warns-of-smishing-scam-regarding-peach-pass)
