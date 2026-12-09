# [事件] 荷兰与比利时银行客服反诈专员骗局Bankhelpdeskfraude年损2600万欧元

* **攻击类型**：金融欺诈 · 冒充银行反诈客服（Bankhelpdeskfraude）与远程屏幕共享/诱导转账诈骗
* **活跃时间与地区**：2024 年—2026 年 3 月（2026 年 3 月 23 日警方实施抓捕；2026 年 4 月披露 2025 年全年统计数据） · 荷兰全国（含北布拉班特省 Raamsdonksveer、南荷兰省海牙 Den Haag、豪达 Gouda、海勒富茨勒斯 Hellevoetsluis 等地） · 荷兰银行业协会（NVB）统计 2025 年全年因该类银行客户受骗共损失近 **2,600 万欧元**（较 2024 年增加 300 万欧元），波及近 **5,900 名**银行客户，人均损失持续攀升；其中近 **70%** 的网络诈骗经由社交媒体平台起步；2026 年 3 月警方侦破的跨区域团伙涉案金额达**数十万欧元**（单起 Raamsdonksveer 案件损失数千欧元），警方查获多部手机与笔记本电脑并逮捕 2 名嫌疑人（海牙 25 岁男子与豪达 33 岁男子）。
* **涉事软件与样本**：伪装平台为各大银行客服热线、社交媒体虚假广告、假冒网站、钓鱼邮件与短信（SMS）/即时通讯消息（`appje`）；涉事端侧交互载体包括手机银行应用（`bankieren app`）及远程屏幕共享功能/工具；未披露特定恶意 APK 包名、C2 域名或文件哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（社媒虚假广告、钓鱼消息与冒充客服致电）

* **行为序列与强迫交互**：
  1. 诈骗分子首先通过社交媒体平台投放虚假广告（`nepadvertenties`）或发送欺诈消息，诱使目标用户点击并跳转至仿冒网站（`valse website`），或通过高度定制化的个人定向信息建立初期信任（荷兰金融投诉机构 Kifid 指出此类诈骗高度个性化，极难直接识破）。
  2. 攻击者随后以银行工作人员（`bankmedewerker`）身份直接向受害者拨打电话（`bellen`），或发送伪造银行通知邮件（`mail`）、短信（`sms'jes`）及即时通讯消息（`appje`），要求受害者迅速响应处理。
  3. **典型实案（Raamsdonksveer，2025 年 7 月）**：一名位于 Raamsdonksveer 的受害者接到自称某银行客服人员的来电，开启后续远程诱导交互。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**（据荷兰安全上网平台 Veilig Internetten 披露）
> * 欺诈方自称银行工作人员，通过邮件、短信或电话联系受害者，催促其"迅速处理"（`"snel iets te doen"`）账户紧急事项，或要求其"通过附带链接登录"（`"in te loggen via een link"`）。

#### 阶段 2：制造账户盗刷恐慌与诱导协同核查

* **行为序列与强迫交互**：
  1. 假冒银行客服在通话中向受害者虚构账户资金正在遭遇严重安全威胁，制造时间紧迫感与心理恐慌。
  2. **典型实案（Raamsdonksveer，2025 年 7 月）**：来电者告知受害者，其银行账户刚刚有一笔巨额资金被转往境外账户（`rekeningen in het buitenland`），随即以“协助排查”为由，询问能否在线“陪同查看”受害者的手机屏幕操作。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**（据荷兰警方 Politie.nl 通报）
> * 冒充银行职员的来电者告知受害者："已有大额资金从您的账户转往境外账户"（`"er een groot bedrag van zijn rekening zou zijn overgemaakt naar rekeningen in het buitenland"`），并询问能否"与报案人一同查看屏幕画面"（`"of hij met de aangever mee kon kijken"`）。

#### 阶段 3：端内强迫交互、屏幕共享与敏感凭据套取

* **行为序列与强迫交互**：
  1. 在通话引导下，Raamsdonksveer 受害者按照对方指示在设备上开启了屏幕共享（`het scherm deelde`），并当着远程攻击者的面打开并登录了自己的手机银行应用（`bankieren app`）。
  2. 在更广泛的同类案件中，攻击者还会在通话或后续消息中要求受害者口头或输入分享一次性验证码与登录密码（`codes of wachtwoorden`），或者诱使其按照指引准备将资金转出避险。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**（据 Veilig Internetten 与 Politie.nl 披露）
> * 冒充客服在电话中要求受害者开启屏幕共享并打开手机银行应用核对异常，同时在同类话术中要求受害者"分享验证码或密码"（`"codes of wachtwoorden te delen"`）。

#### 阶段 4：暗中盗划或诱导转入“安全账户”完成资金收割

* **行为序列与强迫交互**：
  1. **隐蔽窃密/盗刷变体（Raamsdonksveer 实案）**：受害者在共享屏幕状态下进入银行 App 查看时，界面上未发现对方所称的异常记录，通话随后正常结束；但在通话挂断后，受害者才发现账户内已被人暗中划走数千欧元（`enkele duizenden euro's`）。
  2. **“安全账户”主动转账变体（NVB/Veilig Internetten 披露）**：在另一种主流变体中，假冒客服诱导受害者开设所谓“保险库账户”（`kluisrekening`），或直接将存款转入攻击者控制的所谓“安全账户”（`veilige rekening`）以“保全资金”，致使款项一经汇出即被迅速转移。
  3. **规模化作案与侦破**：警方追踪同一涉案电话关联了全荷多起报案，累计涉案金额达数十万欧元；2026 年 3 月 23 日警方在海牙、豪达与海勒富茨勒斯同步搜查多处住宅，查扣多部作案手机和笔记本电脑，并抓获两名分别来自海牙（25 岁）与豪达（33 岁）的嫌疑人。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**（据 Veilig Internetten 披露）
> * 冒充客服以资金避险为由，要求受害者"开设保险库账户，并将资金转入安全账户以保障资金安全"（`"een kluisrekening te openen, en geld over te maken naar een veilige rekening om geld veilig te stellen"`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Politie.nl: Arrests in Large-Scale Bank Helpdesk Fraud (Mar 2026)](https://www.politie.nl/nieuws/2026/maart/25/08-twee-aanhoudingen-in-onderzoek-naar-grootschalige-bankhelpdeskfraude.html)
  * [Veilig Internetten (citing NVB): Bankhelpdeskfraude 2025 Losses](https://veiliginternetten.nl/bankhelpdeskfraude-kost-slachtoffer-steeds-meer-geld)
