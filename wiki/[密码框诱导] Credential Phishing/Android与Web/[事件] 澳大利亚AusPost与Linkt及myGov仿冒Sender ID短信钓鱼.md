# [事件] 澳大利亚AusPost与Linkt及myGov仿冒Sender ID短信钓鱼

* **攻击类型**：滥用短信字母数字发件人标识（Alphanumeric Sender ID Impersonation）与 iMessage/RCS 交互绕过的快递、路桥缴费及政务凭据/支付卡钓鱼
* **活跃时间与地区**：2023 年–2026 年持续活跃（含 2023–2026 年 AusPost 与 Linkt 官方持续预警，以及 NASC 2025 年度报告 2026年3月最新统计）· 澳大利亚全境
  * **全澳总体损失与举报规模（NASC 2025 年度报告）**：2025 年跨 Scamwatch、ReportCyber、AFCX、IDCARE 与 ASIC 汇总去重后共录得 **481,523 起**诈骗报告（其中 **274,577 起**报告经济损失），总损失达 **A$21.8 亿（$2.18 billion）**，较 2024 年的 $2.03 billion 上升 7.8%，损失中位数由 $500 降至 $400。
  * **钓鱼（Phishing）与短信触达渠道定量指标**：2025 年全澳汇总钓鱼类诈骗总损失达 **A$9,760 万（$97.6m）**，同比上升 15.5%（2024 年为 $84.5m）；Scamwatch 单渠道收到 **65,361 起**钓鱼举报（同比下降 33.2%，其中 2.3% 伴随资金损失）。在短信（Text message）触达渠道上，Scamwatch 2025 年共收到 **29,058 起**短信诈骗举报（较 2024 年的 77,365 起下降 62.4%），但其中含损失报告达 **1,603 起**，总损失反而从 2024 年的 $14.0m 升至 **A$1,797.7 万（$17.9m / $17,977,491）**。
  * **Sender ID 与政务仿冒处置规模**：2025 年 NASC 共向电信商移交 **4,246 个**唯一涉诈电话号码与 **921 个**唯一 Sender ID 用于拦截（较 2024 年增长逾 4 倍）；澳洲电信业全年依据《行业准则》共拦截逾 4.927 亿通诈骗电话与 **1.535 亿条**诈骗短信；Services Australia 反诈响应团队在 2025 年全年共检测并处置 **逾 14,000 起**独立政府机构（如 myGov、Centrelink）仿冒诈骗，并为逾 9,000 名受影响用户提供支持。
* **涉事软件与样本**：
  * **仿冒品牌与机构**：Australia Post（`AusPost` Sender ID）、StarTrack（AusPost 旗下快递）、Linkt / Transurban（收费公路运营）、Collection House（冒充债务催收机构）、Services Australia（`myGov`、Centrelink）及关联税务/银行通道
  * **恶意消息通道与载体**：传统 SMS（伪造字母数字 Sender ID）、Apple iMessage、Android RCS（富通信服务）、钓鱼电子邮件及 Facebook Marketplace / Gumtree 二手交易私信截图二维码；常见虚假追踪号/邮件头案例包括 `AU029938291`（2026年5月 AusPost 预警邮件）、发件显示名 `"TrainerCentral"`（2026年11月 AusPost 邮件变体）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒官方 Sender ID 混入历史线程，或借 iMessage/RCS 绕过设备反垃圾过滤

* **行为序列与强迫交互**：
  1. **AusPost 短信 Sender ID 线程混入（2024年11月13日确认案例）**：攻击者滥用未经强制校验的短信通道（澳大利亚强制性 SMS Sender ID Register 直到 2026年7月1日才正式施行），将短信发件人标识（Sender ID）伪造为 `'AusPost'`。由于智能手机系统默认按相同 Sender ID 归并会话，虚假诈骗短信直接插队合并入受害者手机内原有的官方 Australia Post 真实快递通知历史对话线程中，令收件人误以为属于官方来信。
  2. **iMessage / RCS“回复 Y 激活可信联系人”绕过（2025年5月–2026年9月高发变体）**：针对 iPhone iMessage 与 Android RCS 消息，攻击者伪装成快递投递员发送无法投递通知，但首条消息刻意要求受害者回复字母 `'Y'` 或其他任意字符以“确认/继续”；一旦用户回复，设备系统便会将该陌生发送方视为“可信联系人/已交互会话”，从而使其后续发送的恶意钓鱼链接成功绕过手机端内置的垃圾短信与外链屏蔽策略。
  3. **Linkt / Transurban 与 Collection House 通道群发（2023年–2026年持续活跃）**：攻击者冒充 `Linkt`、`Transurban` 或债务催收机构 `Collection House` 向澳洲手机用户及邮箱批量投递通行费欠缴通知、账户暂停警告或虚假通行费减免返还（toll relief credit/rebate）诱饵。
  4. **Services Australia（myGov / Centrelink）仿冒与衍生渠道**：攻击者通过短信与邮件大面积仿冒 `myGov`、`Centrelink` 等政府服务平台发送账户核验或退税/补贴通知；在 AusPost 衍生变体中，骗子还会在 Facebook Marketplace 或 Gumtree 假扮买家联系卖家，发送带有假 AusPost 链接或二维码的聊天截图诱导扫码“收款”；另有冒充澳洲本地座机来电者，自称 AusPost 人员并编造姓名、工号与案件号，谎称截获内含证件或银行卡的包裹以套取银行账户详情。
* **真实诱骗原话 / 界面文案**：

> **【AusPost 快递短信与 iMessage/RCS 常见诱骗话术（AusPost 官方预警收录原文）】**
> * 缺门牌号与退件威胁：
>   * `"Update your correct address"`（“更新您的正确地址”）
>   * `"Shipment has been suspended due to missing house number"`（“因缺少门牌号，包裹派送已暂停”）
>   * `"Incomplete updates will be returned to the sender"`（“未完成信息更新的包裹将退回寄件人”）
> * 限期核验与重派话术：
>   * `"verify your postcode within 48 hours"`（“请在 48 小时内验证您的邮政编码”）
>   * `"confirm your address"` / `"please confirm your address"`（“请确认您的地址”）
>   * `"correct address label"`（“更正地址标签”）
>   * `"Schedule Redelivery"` / `"Schedule New Redelivery"` / `"Confirm Delivery Address"`（StarTrack/AusPost 系列重派提示）
>   * 小额费用/虚假单号诱饵：要求支付小额重派费（如 `"$1.80"` 邮费），或在邮件中附带虚假参考单号 `"AU029938291"` 声称投递失败需付费重派；二手平台衍生变体则诱导卖家点击链接进入假站 `"Receive Funds"`（“接收款项”）。
>
> **【Linkt / Collection House 路桥欠费与减免诱骗话术（原文转述，Linkt 官方预警）】**
> * 声称收件人存在未付通行费账单或账户已因欠费被暂停/冻结（`"account suspended"` / `"account on hold"`），要求点击链接在 **12 小时内**完成缴费，否则将面临额外罚款、罚单或滞纳金（fines, penalties, or fees）；另设假 `"Pay Now"` 按钮或谎称收件人符合“通行费减免返还（toll relief rebate）”资格诱导点击。

#### 阶段 2：利用“退件、罚款、账户冻结”制造时间压力诱导点击短链

* **行为序列与强迫交互**：
  1. 受害者在官方历史会话线程或伪装极高的邮件界面中看到“48 小时内验证邮编”、“12 小时内补缴路桥费否则罚款”、“账户已被暂停需立即缴费恢复”等倒计时与惩罚威胁。
  2. 在 AusPost 2026 年 7 月监控到的新型邮件变体中，受害者点击邮件内链接跳转至仿冒网站后，页面还会首先弹出一个仿冒人机校验的 `"Verify you're human"` 提示界面，既增强页面真实感，又干扰自动化安全爬虫与检测引擎对后续表单的直接抓取。
* **真实诱骗原话 / 界面文案**：

> **【仿冒落地页前置人机校验伪装文案（AusPost 2026-07-01 预警）】**
> * `"Verify you're human"`（“验证您是真人”）

#### 阶段 3：高仿移动表单分步采集个人身份、账号凭据与银行卡敏感信息

* **行为序列与强迫交互**：
  1. 进入仿冒 Australia Post、StarTrack、Linkt 或 myGov 的移动网页后，页面完整复刻目标品牌红/蓝配色、Logo 及移动端表单布局。
  2. **个人信息采集**：在快递与路桥缴费骗局中，第一页表单通常先要求受害者填写姓名（Full Name）、详细收货/居住地址（Address）、电子邮箱（Email）与手机号码（Phone Number），以贴合“更正/核验投递地址或车辆账单”的预设剧本。
  3. **支付卡信息采集**：进入下一页“支付小额重派费/补缴欠费/领取运费或退税”页面后，表单要求用户输入完整的信用卡/借记卡卡号、有效期、CVV 安全码等金融凭据。
  4. **政务账户凭据采集**：在仿冒 myGov 等政务平台的钓鱼页中，直接诱导受害者输入账户登录凭据，或诱骗未启用通行密钥（Passkeys）及数字身份（Digital ID）的用户交出用户名与密码。
* **真实诱骗原话 / 界面文案**：原文未披露表单输入框内的逐字 placeholder 原文；官方预警截图显示页面先后索取 `"Name, address, email and phone number"` 等个人信息，并提示需要完成支付以完成投递/恢复账户。

#### 阶段 4：资金盗刷、政务账户接管与衍生的税局（ATO）债务伤害

* **行为序列与强迫交互**：
  1. 攻击者获取受害者提交的信用卡/借记卡完整信息与个人身份资料后，直接用于实施未授权刷卡消费、金融欺诈或转卖身份数据；2025 年 NASC 数据显示，仅短信接触途径就导致 1,603 起报告产生共计 **A$1,797.7 万**损失，全年全澳钓鱼类别总损失高达 **A$9,760 万**。
  2. 在 myGov 等政府服务仿冒案件中，攻击者利用窃取的登录凭据入侵并接管受害者的真实政府服务账户，擅自篡改账户内部信息与收款设置；据 Consumer Action Law Centre 统计，2025 年第四季度求助的受害者中有 **28%** 报告因诈骗产生关联的澳大利亚税务局（ATO）欺诈性债务，**32%** 遭到银行或放贷机构追讨与诈骗相关的持续债务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Targeting Scams Report 2025 - National Anti-Scam Centre (NASC)](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf)
  * [AusPost Official Scam Alerts](https://auspost.com.au/about-us/about-our-site/online-security-scams-fraud/scam-alerts)
  * [Linkt Latest Scams & Alerts](https://www.linkt.com.au/help/security/latest-scams)
