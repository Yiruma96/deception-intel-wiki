# [事件] 印度“数字逮捕（Digital Arrest）”假CBI警官Skype视频法庭诈骗

* **攻击类型**：金融欺诈 · 冒充公检法与反恐机构「数字逮捕（Digital Arrest）」电信网络恐吓诈骗
* **活跃时间与地区**：2024—2026 年持续高发与专项整治 · 印度全国（典型移交 CBI 专案涉及中央邦博帕尔、古吉拉特邦拉杰果德、哈里亚纳邦卡纳尔）
  * **定量指标**：据印度国家网络犯罪举报门户（National Cyber Crime Reporting Portal）统计，2024 年全印上报「数字逮捕」及关联网络犯罪高达 **123,672 起**（1,23,672），截至 2025 年 2 月已再增报 **17,718 起**（CERT-In 统计印度全类网络犯罪事件由 2023 年 1,592,917 起升至 2024 年 2,041,360 起）；截至 2025 年 12 月印度电信部（DoT）累计关停超 3,000 万（3 crore）涉诈移动连接、封禁 31.9 万台设备及 **169.7 万（16.97 lakh）个 WhatsApp 账号**，其金融欺诈风险指标（FRI）累计拦截损失 **₹475 crore（47.5 亿卢比）**；2026 年 7 月 CBI 通报的单起老年女性受害人专案涉案损失 **Rs. 25.65 lakh（256.5 万卢比）**（经法院裁定追回退还 **Rs. 2.65 lakh**）。
* **涉事软件与样本**：境外非法电信接入伪装印度本土 `+91` 10 位号码（`international calls disguised as domestic calls from numbers starting with +91`）、通讯与视频/即时消息渠道（如 WhatsApp 等）、伪造财产查封扣押令（`fabricated attachment order`）及两个涉案收款银行账户。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（冒充安全与反恐执法机构拨打恐吓电话）

* **行为序列与强迫交互**：
  1. 犯罪分子在境外非法电信窝点伪装印度国内 `+91` 开头的 10 位号码发起国际呼叫，或通过电话、WhatsApp 等通信渠道联系目标受害人（CBI 专案中的受害人为一名老年女性）。
  2. 未知来电者在通话中冒充安全机关及反恐机构官员（`impersonating officials of security and counter-terrorism agencies`），以官方威严口吻展开恐吓。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 来电者冒充安全及反恐机构官员向受害人发出恐吓，谎称其名下银行账户被用于涉恐活动（`"falsely claimed that her bank account had been used in terrorism-related activities"`）。

#### 阶段 2：投递伪造司法文书实施「数字逮捕」心理控制

* **行为序列与强迫交互**：
  1. 在初步制造恐慌后，冒充执法官员的诈骗分子直接威胁将对受害人实施逮捕并查封扣押其名下财产（`threatened her with arrest and seizure of her property`）。
  2. 为增强欺骗性与威慑力，诈骗分子向受害人发送一份伪造的财产查封扣押令（`fabricated attachment order`），以所谓「数字逮捕（`"digital arrest"`）」的持续高压胁迫状态剥夺受害人独立核实与对外求助意愿。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诈骗分子向受害人发出逮捕与查封财产威胁（`"threatened her with arrest and seizure of her property"`），并发送伪造的查封扣押令（`"shared a fabricated attachment order"`），在「数字逮捕」名义下持续施压胁迫。

#### 阶段 3：胁迫资金转移与收割

* **行为序列与强迫交互**：
  1. 在「数字逮捕」及涉恐财产查封的双重恐吓下，老年女性受害人丧失判断力，被迫按照对方指令执行大额资金划转。
  2. 受害人分批将合计 **Rs. 25.65 lakh（256.5 万卢比）** 转入犯罪分子指定的 **两个不同银行账户**；案发后经印度最高法院 2025 年 12 月 1 日 `WP(Criminal) No. 03/2025` 指令，该案由中央邦警方博帕尔州网络犯罪部门移交 CBI 于 2026 年 4 月 11 日重新立案，CBI 于 2026 年 6 月 30 日在古吉拉特邦拉杰果德抓获来自哈里亚纳邦卡纳尔的一名嫌疑人，并在调查中通过法院裁定为受害人追回退还 **Rs. 2.65 lakh**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体转账指令话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CBI Press Release on Digital Arrest Crackdown (2026) - PIB India](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2280197&lang=2&reg=48)
  * [Government Measures Against Digital Arrest Scams (2025) - PIB India](https://www.pib.gov.in/PressNoteDetails.aspx?NoteId=156294&ModuleId=3&reg=1&lang=1)
