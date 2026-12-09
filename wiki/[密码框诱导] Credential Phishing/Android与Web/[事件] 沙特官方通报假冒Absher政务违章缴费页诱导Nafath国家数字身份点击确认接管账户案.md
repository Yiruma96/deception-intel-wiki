# [事件] 沙特官方通报假冒Absher政务违章缴费页诱导Nafath国家数字身份点击确认接管账户案

* **攻击类型**：高仿政务门户钓鱼结合国家数字身份（Nafath）社工欺诈确认（Impersonation Phishing + MFA / SSO Approval Fatigue & Trickery）
* **活跃时间与地区**：2023 年 1 月发布 Absher 仿冒链接通报（Signit 合规分析同期覆盖 Nafath 常见欺诈模式） · 沙特阿拉伯 · 定量背景指标：Nafath 国家单点登录系统由沙特数据与人工智能局（SDAIA）联合内政部运营，累计完成超 30 亿次核验，服务超 2350 万用户，接入超 530 个政府与私营平台及应用；原文未披露具体涉案发案数或损失金额
* **涉事软件与样本**：仿冒目标为沙特内政部 Absher 平台（官方域名 `ABSHER.sa` / `WWW.ABSHER.SA` 及官方 Absher App）与沙特国家单点登录系统 Nafath（Nafath App）；官方披露的 Absher 仿冒域名示例包括 `WWW.ABSHIR.SA`、`WWW.ABSHER.COM`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充官方或受信任机构发起电话/消息接触

* **行为序列与强迫交互**：
  1. 在针对 Absher 与 Nafath 的欺诈链路中，攻击者并不从技术层面攻破 Nafath 系统本身，而是通过欺诈性消息、虚假链接或直接拨打电话的方式接触受害者。
  2. 攻击者在来电或消息中冒充政府机构（如 Absher 政务平台）、银行或企业工作人员，以“协助更新个人数据”或“接收款项”等理由取得受害者信任，提前铺垫即将推送到受害者手机端的身份核验请求。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒充政府机构、银行或企业人员来电，要求受害者接受即将发送至 Nafath 应用的认证请求，借口为 `"to update their data"`（“更新其数据”）或 `"to receive a payment"`（“接收款项”）。
> * 冒用 Absher 平台名义推送欺诈性消息与虚假链接（`"fraudulent messages and fake links"`）。

#### 阶段 2：诱导进入高仿 Absher 门户域名钓鱼页面

* **行为序列与强迫交互**：
  1. 若结合网页钓鱼入口，攻击者诱使受害者放弃官方域名 `ABSHER.sa` 与官方 App，转而点击形近拼写或后缀替换的仿冒链接（例如 `WWW.ABSHIR.SA` 或 `WWW.ABSHER.COM`）。
  2. 钓鱼页面高仿还原正版 `WWW.ABSHER.SA` 门户界面（包含横幅、服务板块及右侧登录区），迷惑受害者输入身份信息或推进所谓的“业务核验”流程。
* **真实诱骗原话 / 界面文案**：

> **【仿冒域名标识】**
> * `WWW.ABSHIR.SA`、`WWW.ABSHER.COM`（官方通报明确点名的完全虚假仿冒链接，外观高度克隆 `WWW.ABSHER.SA` 页面）

![阶段 2 实景（报告原图）：沙特官方对比展示正版门户 WWW.ABSHER.SA（绿勾）与高仿钓鱼域名 WWW.ABSHIR.SA、WWW.ABSHER.COM（红叉）的界面克隆效果](../../assets/report_screenshots/p2_cred/saudigazette-com-sa-37ebd629bb_8216dedb.png)

#### 阶段 3：诱导在 Nafath 应用内点选匹配数字并生物识别批准非本人发起的请求

* **行为序列与强迫交互**：
  1. 攻击者在后台以受害者名义触发接入 Nafath 的业务或签署验证请求；根据 Nafath 正常验证机制，受害者手机端的 Nafath 应用会收到一条核验请求，提示其选择与屏幕上所示一致的数字，并通过生物识别完成确认。
  2. 受害者在攻击者来电诱导或仿冒网页流程误导下，误以为正在完成自己办理的“更新数据”或“收款/政务核验”操作，亲手在 Nafath 应用中点选匹配数字并通过生物识别批准了该请求——而该请求实际上并非由受害者本人发起（`"tricking the account holder into approving a request they did not initiate"`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Nafath 应用正常交互提示流程为要求用户选择与屏幕所示一致的数字并完成生物识别验证（`"select a number matching the one shown on screen and to verify with biometrics"`）；攻击者通过外部来电/话术引导受害者按此交互批准非本人发起的请求。

#### 阶段 4：以受害者名义发起事务与账户身份被盗用

* **行为序列与强迫交互**：
  1. 一旦受害者在 Nafath 应用内点击接受该请求，目标签署或业务平台即收到来自官方国家数字身份系统的确认回执，将本次操作合法绑定至受害者名下的国家数字身份。
  2. 攻击者随即成功以受害者名义发起并推进交易或业务流程（`"Once the victim accepts, the fraudster has started a transaction in their name."`），借助 Nafath 关联的政府与私营平台体系完成欺诈收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Saudi Gazette: Absher warns against exploiting its name in fraud attempts fake links](https://saudigazette.com.sa/article/629329/SAUDI-ARABIA/Absher-warns-against-exploiting-its-name-in-fraud-attempts-fake-links)
  * [Signit Compliance Blog: Signing via Nafath and Fraud Patterns](https://signit.sa/en/blogs/Signing-via-Nafath)
* [Absher alerts users to beware of fraud, suspicious links (Arab News / SPA)](https://www.arabnews.com/saudi-arabia/absher-alerts-users-to-beware-of-fraud-suspicious-links-2446606)
