# [事件] 香港Arup工程公司遭多人AI深伪CFO视频会议骗走两亿港元大案

* **攻击类型**：金融欺诈（企业高管及同事全员 AI 深度伪造多人视频会议钓鱼、商业邮件/即时消息高管冒充 BEC 变体）
* **活跃时间与地区**：2024 年 1 月（Arup 向香港警方报案；香港警方 2024 年 2 月初首次召开记者会通报，Arup 于 2024 年 5 月 16 日向 CNN 公开确认系本案受害企业） · 中国香港（涉及总部位于伦敦的英国跨国设计与工程咨询公司 Arup 香港分公司；香港警方另于同期通报了关联深伪人脸识别绕过与身份盗用案） · 定量指标：
  - **Arup 香港分公司本案损失**：香港分公司一名财务人员通过 **15 笔交易（15 transactions）**累计汇出 **2 亿港元**（200 million Hong Kong dollars，约合 **2,560 万美元** / 报道简称 **$25 million**）；Arup 拥有全球 34 个办事处约 **18,500 名**员工，其声明财务稳定性、日常业务与内部 IT 系统均未被入侵（none of our internal systems were compromised）。
  - **香港警方同期关联深伪案件统计（2024-02-04 通报）**：警方就同类利用深度伪造技术篡改公开视频影像实施诈骗的案件已拘捕 **6 人**；其中另有一组案件利用 **8 张报失的香港身份证**，在 2023 年 7 月至 9 月期间提交了 **90 份贷款申请**与 **54 项银行账户注册**，并至少 **20 次**使用 AI 深度伪造模仿身份证照片人物以欺骗**人脸识别程序（facial recognition programs）**。
* **涉事软件与样本**：冒充伦敦总部英国首席财务官（UK-based CFO）的初始钓鱼消息/电子邮件、包含假冒英国 CFO 及多名香港/总部熟面孔同事的**多人实时 AI 深度伪造音视频会议（multi-person deepfake video conference）**（合成虚假人脸影像与仿冒语音 `fake voices and images`）；此外 Arup 全球 CIO Rob Greig 指出公司同期还持续遭遇发票欺诈（invoice fraud）、网络钓鱼（phishing scams）与 **WhatsApp 语音仿冒（WhatsApp voice spoofing）** 攻击

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充英国总部 CFO 发送「机密交易」消息/邮件试探

* **行为序列与强迫交互**：
  1. **高精度选定目标与高管身份冒充**：攻击者事先搜集跨国工程咨询巨头 Arup 的公开企业组织架构以及英国总部高管、香港分公司职员的公开音视频素材，随后向 Arup 香港分公司一名财务人员发送一条消息/电子邮件，发件人身份伪装为公司驻英国总部的**首席财务官（UK-based chief financial officer）**。
  2. **以「机密交易」设置信息隔离与防核验屏障**：消息内容要求香港财务人员执行一项**高度机密的资金交易（a secret transaction）**，旨在利用商业保密要求阻止员工按常规流程横向向同事或公开审批链问询。
  3. **受害人初期产生钓鱼警觉**：收到该消息后，受害财务人员最初敏锐地起疑，怀疑这可能是一封冒充总部的网络钓鱼邮件（phishing email）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（香港警方简报与 CNN 报道）】**
> * 冒充公司驻英国首席财务官（`"purportedly from the company's UK-based chief financial officer"`）的消息/邮件明确提出需要开展一项机密交易（`"the need for a secret transaction to be carried out"`）。

*(注：关联信源中所附新闻配图经核验为 Arup 伦敦办公楼外景、悉尼歌剧院、北京鸟巢及通用黑客摆拍图，非本案涉诈邮件或深伪视频会议实景截图，故不予嵌入。)*

#### 阶段 2：拉入「全员深伪」多人视频会议彻底瓦解警觉

* **行为序列与强迫交互**：
  1. **以面对面视频会议消解「钓鱼邮件」怀疑**：为了打消财务人员对初始钓鱼邮件的疑虑，攻击者邀其参加一场**多人视频会议（multi-person video conference）**进行当面沟通确认。
  2. **「全员皆假」的多人音视频深度伪造矩阵**：进入视频通话后，受害人在屏幕中不仅看到了疑似英国 CFO 的画面，还看到了多名自己日常认识、共事过的公司员工（other members of staff / colleagues he recognized）。香港警方调查证实，整场多人视频会议中**除了受害人本人以外，他在屏幕中看到和听到的其他所有人全都是基于公开视频与音频素材生成的 AI 深度伪造替身**（deepfake recreations using fake voices and images）。
  3. **多方「熟人背书」击穿心理防线**：由于会议中多名「熟面孔同事」的外貌与声线都与受害人记忆中的真人一模一样，受害财务人员彻底放下了最初的钓鱼防备，确信会议上所有与会者均系真人且该项机密交易已获公司高层与同事集体确认。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（CNN 与香港警方高级警司陈纯青简报梳理）】**
> * 在多人视频会议中，由 AI 合成的「英国 CFO」与多名「熟面孔同事」以高度逼真的外貌与仿冒语音（`"looked and sounded just like colleagues he recognized"` / `"fake voices and images"`）共同出镜背书该笔秘密交易，指令财务人员配合执行转账。

#### 阶段 3：多人视频指令分 15 笔秘密汇出 2 亿港元

* **行为序列与强迫交互**：
  1. **服从视频会议指令分拆大额跨境汇款**：在彻底相信与会「CFO 及同事」均为真人后，该名香港财务人员同意按视频会议指示向欺诈方指定账户汇款。
  2. **连续 15 笔转账完成 2 亿港元巨额出金**：据香港电台（RTHK）援引警方消息报道，受害财务人员随后分 **15 笔交易（15 transactions）**，累计转出高达 **2 亿港元**（约合 **2,560 万美元**）。整个过程中 Arup 内部 IT 系统并未被黑客攻破，攻击完全通过外部社会工程学与实时音视频深度伪造完成。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体银行指令或汇款表单文本。

#### 阶段 4：事后向总部独立核实方才揭穿骗局

* **行为序列与强迫交互**：
  1. **脱离涉诈视频会议渠道向总部核实**：15 笔总计 2 亿港元的汇款全部转出后，该名财务人员事后通过公司正常途径向 Arup 总部核实该笔交易，这才惊觉总部根本未曾批准或下达过该项「机密交易」，整场多人视频会议全系 AI 深度伪造骗局。
  2. **向香港警方报案与内部安全警示**：Arup 于 2024 年 1 月向香港警方报案；香港警方于 2024 年 2 月初面向媒体首次通报该起「除受害人外全员皆假」的罕见案件（当时未点名企业），Arup 随后于 2024 年 5 月向 CNN 公开确认自己正是该起 2 亿港元深伪诈骗案的受害方，其东亚区主席 Michael Kwok 与全球 CIO Rob Greig 亦发声警示深伪与语音仿冒攻击的急剧上升。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CNN: British Engineering Giant Arup Revealed as $25M Deepfake Victim](https://edition.cnn.com/2024/05/16/tech/arup-deepfake-scam-loss-hong-kong-intl-hnk)
  * [CNN: Finance Worker Pays Out $25M After Deepfake CFO Video Call](https://www.cnn.com/2024/02/04/asia/deepfake-cfo-scam-hong-kong-intl-hnk)
* [UK engineering firm Arup falls victim to £20m deepfake scam - The Guardian](https://www.theguardian.com/technology/article/2024/may/17/uk-engineering-arup-deepfake-scam-hong-kong-ai-video)
