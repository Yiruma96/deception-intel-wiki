# [事件] 假冒美国教育部学贷减免收取高额预付费并套取FSA ID凭证

* **攻击类型**：密码框诱导（Credential Phishing）· 冒充联邦教育部门与贷款服务商电销/邮件钓鱼、非法预付费诈取及 FSA ID 凭据套取
* **活跃时间与地区**：2025年初（FTC 提交修正诉状）– 2025年9月（FTC 消费者预警发布于 2025年5月，针对 Superior Servicing 的执法和解通告发布于 2025年9月，提交至美国内华达州地区法院） · 美国（涉案主体 Superior Servicing 总部位于内华达州） · 个人被告 Eric Caldwell 与 David Hernandez 被处以逾 **4,590 万美元（more than $45.9 million）** 金钱裁决（在二人缴付逾 **160 万美元**并移交约 **56 万美元**个人及商业资产后，其余部分因无力偿付暂缓执行；针对 Dennise Merdjanian 及公司被告的诉讼仍在继续）
* **涉事软件与样本**：涉案主体包括总部位于内华达州的 **Superior Servicing** 及其关联公司，运营者为 Eric Caldwell（已被拟议命令永久禁止从事债务减免及电话营销行业）、David Hernandez（已被拟议命令永久禁止从事债务减免行业及违反《电话营销销售规则》）与 Dennise Merdjanian；伪装机构为美国教育部（U.S. Department of Education）及其合作联邦贷款服务商（loan servicers），仿冒官方门户 `StudentAid.gov` 办理场景；窃取目标为联邦学生资助账号凭证（**FSA ID**）、银行及财务信息，并违规收取预付服务费；原始信源未披露具体钓鱼域名、包名或二进制样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与官方身份伪装（邮件与违规电销触达）

* **行为序列与强迫交互**：
  1. 涉案团伙及关联电话营销团队围绕联邦学生贷款议题，通过发送电子邮件或拨打推销电话主动触达美国学贷借款人。
  2. 为快速打消借款人戒心，诈骗分子在沟通材料与邮件中擅自使用政府印章或官方徽标（government seals or logos），并谎称与美国教育部（Department of Education）或其官方贷款服务商存在合作或隶属关系。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * FTC 诉状与消费者预警指出，Superior Servicing 及其运营者冒充隶属于美国教育部或其贷款服务商（`"pretended to be affiliated with the Department of Education or its loan servicers"`），并在推销物料中使用政府印章或徽标，以使借款人相信其学贷债务减免项目的合法性。

#### 阶段 2：虚构“特殊渠道”承诺办理学贷减免

* **行为序列与强迫交互**：
  1. 建立虚假官方背书后，团伙向借款人兜售所谓的学生贷款债务减免项目（student loan debt-relief program）。
  2. 推销人员向借款人承诺拥有可减免或优化还款方案的“特殊渠道/特殊权限（special access）”，诱导受害者放弃通过 `StudentAid.gov` 或官方贷款服务商免费自行办理，转而委托其代办。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * FTC 消费者预警指出，诈骗分子会向借款人兜售不存在的“特殊渠道”承诺（`"promises of special access"`），诱导其相信通过付费代办方可获得联邦学贷减免。

#### 阶段 3：套取 FSA ID 凭据、财务信息并强索非法预付费

* **行为序列与强迫交互**：
  1. 在推进所谓“减免项目登记”的过程中，团伙使用虚假陈述诱骗借款人交出个人财务信息，并向借款人索取其联邦学生资助账号凭证（**FSA ID**），声称需要借此访问并办理其联邦学贷账户。
  2. 违背联邦法律禁止债务减免机构提前收费的规定，团伙强制要求借款人先支付高额预付费用（illegal upfront fees），并明确欺骗消费者称该笔预付费将直接计入并抵扣其学生贷款余额。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * FTC 新闻稿披露，涉案人员要求借款人缴纳预付费用，并谎称这些费用“将用于抵扣消费者的学生贷款余额”（`"claimed would be applied to consumers’ student loan balances"`），同时利用虚假陈述收集消费者的财务信息（`"using false statements to collect consumers’ financial information"`），并索要其 FSA ID。

#### 阶段 4：侵吞资金与财务/账户信息失窃

* **行为序列与强迫交互**：
  1. 借款人付款并交出信息后，涉案公司及个人运营者并未将资金划付给贷款服务商以抵扣学贷，而是直接侵吞消费者的血汗钱（pocketing consumers' hard-earned money）。
  2. 截至 FTC 采取执法行动，该类非法学生贷款债务减免业务累计涉案裁决金额超过 4,590 万美元，受害者既面临财产损失，又暴露了 FSA ID 与敏感财务信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FTC Consumer Advice: Spotting Student Loan Scams](https://consumer.ftc.gov/consumer-alerts/2025/05/spotting-student-loan-scams)
  * [FTC Press Release: Student Loan Forgiveness Scam Operators Banned (Sept 2025)](https://www.ftc.gov/news-events/news/press-releases/2025/09/operators-student-loan-forgiveness-scam-will-be-permanently-banned-debt-relief-industry-ordered-turn)
