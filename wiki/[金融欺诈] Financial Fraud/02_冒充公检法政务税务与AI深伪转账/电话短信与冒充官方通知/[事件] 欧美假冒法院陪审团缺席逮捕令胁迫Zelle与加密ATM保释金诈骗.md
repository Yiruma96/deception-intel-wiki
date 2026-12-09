# [事件] 欧美假冒法院陪审团缺席逮捕令胁迫 Zelle 与加密 ATM 保释金诈骗

* **攻击类型**：金融欺诈 · 冒充联邦司法与执法人员（“缺席陪审团义务”假联邦逮捕令勒索与身份窃取）
* **活跃时间与地区**：2024–2026（FBI 夏洛特外勤办公室 2024-06-28 预警、FTC 2025-03-07 预警、DOJ/FBI 2026-11-24 联合收网起诉） · 美国多州（重点包括北卡罗来纳州东/中/西区，以及佐治亚州监狱团伙走私违禁手机跨州作案） · DOJ 2026 年 11 月通报披露：佐治亚州监狱团伙陪审团冒充案在联邦和州法院共分三份起诉书起诉 **14 名被告**，另在州法院起诉 **17 名** 向佐治亚州监狱走私违禁手机的嫌疑人，美国邮政检查局（USPIS）查封 **3 个** 监狱囚犯用于实施陪审团冒充诈骗的互联网域名；据同篇通报援引盖洛普（Gallup）数据，2025 年全美 10% 成年人遭遇诈骗、估算损失达 **680 亿美元**（美国司法部自 2026 年 3 月 6 日第 14390 号行政令以来累计在 400 余起案件中对 800 余名被告采取行动，FBI“断电行动”冻结近 170 亿美元涉案资金）
* **涉事软件与样本**：伪造来电显示（Caller ID Spoofing，伪装为当地法院或政府机构号码）、未经请求的语音电话与电子邮件、佐治亚州监狱走私违禁手机（Contraband Mobile Phones）、USPIS 查封的 3 个配套诈骗网站域名、附带真实联邦执法人员与检察官姓名的伪造联邦逮捕令（经短信或邮件发送）、支付与洗钱通道（虚拟货币机具/加密 ATM、支付应用 Payment App、礼品卡、西联/速汇金等电汇服务）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：改号伪装法院来电或紧急邮件触达

* **行为序列与强迫交互**：
  1. 攻击者（包括佐治亚州监狱帮派成员及前成员利用走私入狱的违禁手机，以及外部协同团伙）通过电话或电子邮件，突如其来地联系从未收到过真实陪审团传票的受害人。
  2. 为绕过受害人怀疑，团伙操纵来电显示信息（manipulate caller ID），使通话界面显示为来自当地法院（courthouse）或真实政府机构。
  3. 团伙在 2026 年 11 月被起诉的佐治亚州监狱团伙案件中，还会配套架设专用诈骗网站（其中 3 个域名后被 USPIS 查封并重定向至政府查封公告页）配合取信受害人。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（FTC / FBI Charlotte）】**
> * 来电或邮件声称是“紧急（urgent）”通知，自称为美国联邦法警（U.S. Marshal）或警察，指控受害人未能按要求出庭履行陪审团义务（missed jury duty / failed to report for jury duty）。

#### 阶段 2：虚构联邦逮捕令并利用真实公职人员姓名与疫情借口加压

* **行为序列与强迫交互**：
  1. 假法警或假警察当场恐吓受害人，称法院已对其签发联邦逮捕令（federal warrant for their arrest），若不立即缴款就会被当场逮捕入狱。
  2. 为大幅提升骗局可信度，攻击者通过短信或电子邮件向受害人发送一份伪造的联邦逮捕令（fake arrest warrant），并在伪造文书中直接盗用北卡罗来纳州等地 **真实联邦执法官员和联邦检察官的姓名**。
  3. 当受害人表示希望亲自前往法院核实或当面缴纳罚款时，假法警以“办公场所因 COVID 疫情关闭（the office is closed due to COVID）”为由加以阻拦，切断受害人线下核验路径；同时借机在电话中套取受害人的社会安全号（Social Security number）、出生日期（date of birth）等敏感个人身份信息（PII）以实施进一步身份盗窃。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（FTC / FBI Charlotte / DOJ）】**
> * 威胁称受害人因缺席陪审团义务已被签发联邦逮捕令，除非现在立刻付款，否则将被逮捕入狱（`"you missed jury duty and you’ll be arrested unless you pay them now"` / `"would be arrested if they failed to pay a 'fine'"`）。
> * 在受害人提出当面缴纳罚款时，谎称办公室因疫情关闭（`"claiming the office is closed due to COVID"`）予以劝阻。
> * 假借核验潜在陪审员身份为名，索要社会安全号（Social Security number）与出生日期（date of birth）。

#### 阶段 3：指定不可逆“保释金 / 罚金”支付通道实施收割

* **行为序列与强迫交互**：
  1. 在逮捕令与入狱威胁的高压之下，假法警在通话中宣称只要立即缴纳一笔“保释金/罚金（fine）”即可免于坐牢。
  2. 攻击者明确拒绝常规法院支票或现场缴费，强硬坚持受害人 **只能** 通过不可逆的特定方式完成支付，包括：**虚拟货币机具/加密 ATM（virtual currency machine or kiosk）**、**移动支付应用（payment app）**、**礼品卡（gift cards）** 或 **Western Union / MoneyGram 等电汇服务（wire transfer service）**。
  3. 受害人一旦按指令前往加密 ATM 投币、报出礼品卡卡密或完成支付应用/电汇转账，资金即刻落入团伙账户；部分监狱团伙成员甚至在社交媒体上公开炫耀诈骗赃款及用于联络受害人的走私手机，直至 2026 年 11 月被 DOJ、FBI、USPIS 与 FCC 联合打击（FCC 并于 2026 年 11 月 19 日批准联邦及州监狱部署信号屏蔽技术以阻断违禁手机拨出此类诈骗电话）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（FTC / FBI Charlotte）】**
> * 告知受害人可通过虚拟货币机具或自助终端缴纳罚款以免除牢狱之灾（`"avoid jail time by paying a fine via a virtual currency machine or kiosk"`），并坚称只能使用礼品卡、支付应用、加密货币或 Western Union / MoneyGram 电汇付款。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FTC Consumer Alert: Missed Jury Duty Scam (2025-03-07)](https://consumer.ftc.gov/consumer-alerts/2025/03/call-or-email-saying-you-missed-jury-duty-and-need-pay-its-scam)
  * [FBI Charlotte Warning on Fake Federal Arrest Warrants (2024-06-28)](https://www.fbi.gov/contact-us/field-offices/charlotte/news/fbi-and-us-attorneys-in-north-carolina-warn-of-new-jury-scam)
  * [FBI/DOJ Largest-Ever Crackdown on Scammers (2026-11-24)](https://www.fbi.gov/news/press-releases/justice-department-announces-largest-ever-crackdown-on-scammers-targeting-over-800-defendants-to-protect-americans-from-fraud)
