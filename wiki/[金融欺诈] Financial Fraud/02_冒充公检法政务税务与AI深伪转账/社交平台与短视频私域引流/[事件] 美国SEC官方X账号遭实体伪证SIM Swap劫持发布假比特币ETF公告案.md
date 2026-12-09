# [事件] 美国SEC官方X账号遭实体伪证SIM Swap劫持发布假比特币ETF公告案

* **攻击类型**：密码框诱导 / 身份认证绕过 · 伪造实体身份证件线下社工实施运营商门店 SIM 换卡（SIM Swapping），截获 SMS 短信密码重置码接管高价值政务 X 账号并操纵金融市场
* **活跃时间与地区**：2024 年 1 月 9 日（SIM 换卡劫持 `@SECGov` 发假公告）— 2024 年 10 月 17 日（FBI 在阿拉巴马州雅典市逮捕主犯）— 2025 年 2 月 10 日（哥伦比亚特区联邦地区法院认罪）— 2025 年 5 月 16 日（联邦法院宣判） · 美国（阿拉巴马州雅典市 / 亨茨维尔市 / 伯明翰市、华盛顿特区） · 定量指标：主犯 **Eric Council Jr.**（26 岁，网名 `Ronin`、`AGiantSchnauzer`、`@Easymunny`）被判处 **14 个月联邦监禁**、**3 年监外监管**及没收非法所得 **50,000 美元**；虚假推文致比特币（BTC）价格瞬间飙升 **超 1,000 美元**，SEC 夺回账号辟谣后随即下跌 **超 2,000 美元**。
* **涉事软件与样本**：受劫持账号：美国证券交易委员会（SEC）官方 X（原 Twitter）账号 `@SECGov`；涉事电信与终端载体：阿拉巴马州亨茨维尔（Huntsville）AT&T 实体营业厅补卡流程、绑定 SEC 管理员的移动电话号码、新购 Apple iPhone 及 X 平台 SMS 短信密码重置验证码（Password Reset Codes）；作案工具：便携式实体身份证件打印机（Portable ID Card Printer）；无本地下载样本。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：获取管理员敏感身份信息与便携制证伪造实体 ID

* **行为序列与强迫交互**：
  1. 2024 年 1 月 9 日作案前，同伙向阿拉巴马州雅典市男子 Eric Council Jr. 提供了能够访问 `@SECGov` X 账号的受害者被盗个人身份识别信息（Stolen PII）。
  2. Council 使用便携式身份证件打印机（Portable ID Card Printer）制作了一张印有该受害者身份信息的伪造实体身份证件，用于在电信运营商实体门店内通过人工身份核验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

#### 阶段 2：线下 AT&T 门店冒名社工骗取 SIM 换卡并购置 iPhone 激活

* **行为序列与强迫交互**：
  1. 2024 年 1 月 9 日，Council 持伪造的受害者实体身份证前往阿拉巴马州亨茨维尔市（Huntsville）一家 AT&T 实体营业厅。
  2. 他在门店柜台冒充受害者本人，声称自己是 FBI 雇员且手机损坏，以此骗过门店员工完成 SIM 换卡（SIM Swap），将受害者的手机号码成功迁移至一张新的替换 SIM 卡上。
  3. 拿到替换 SIM 卡后，Council 步行前往附近一家 Apple Store 门店，使用现金购买了一部全新 iPhone，并当场插入该枚已绑定受害者号码的替换 SIM 卡激活接收信号。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**（美国司法部起诉与案件通报披露）
> * Council 在阿拉巴马州亨茨维尔 AT&T 门店冒充受害者本人，向营业员谎称自己是一名“手机损坏的 FBI 雇员（an FBI employee whose phone was broken）”，以骗取补发绑定受害者号码的替换 SIM 卡。

#### 阶段 3：截获 SMS 密码重置码交由同伙接管 `@SECGov`

* **行为序列与强迫交互**：
  1. 受害者号码被恶意迁移至新 iPhone 后，同伙从外部触发 `@SECGov` X 账号的密码重置流程，X 平台将一次性短信密码重置码（Password Reset Codes）直接下发至 Council 手中的 iPhone。
  2. Council 拍摄新 iPhone 屏幕上收到的重置验证码并迅速回传给同伙；同伙凭此绕过认证机制并成功接管 `@SECGov` 账号控制权。
  3. 交付重置码后，Council 随即将新购的 iPhone 携至阿拉巴马州伯明翰（Birmingham）退货换回现金，并收取同伙支付的比特币作为报酬（法院后续认定其犯罪所得为 `$50,000`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：以官方口吻发布虚假比特币 ETF 获批推文操纵市场

* **行为序列与强迫交互**：
  1. 2024 年 1 月 9 日，同伙利用刚刚劫持的 `@SECGov` 官方账号公开发布虚假监管消息，谎称 SEC 已正式批准比特币现货 ETF 在所有已注册的全国性证券交易所上市。
  2. 市场参与者与自动化交易系统受官方认证账号权威背书误导，带动比特币（BTC）价格短时跳涨超 `$1,000`。
  3. SEC 随后夺回账号控制权、删除伪造帖文并正式澄清账号遭未授权入侵，比特币价格随即暴跌逾 `$2,000`。
* **真实诱骗原话 / 界面文案**：

> **【被劫持 `@SECGov` 官方账号发布的虚假公告原文】**
> * `"Today the SEC grants approval for #Bitcoin ETFs for listing on all registered national securities exchanges."`（今日，SEC 批准 #Bitcoin ETF 在所有已注册的全国性证券交易所上市。）

#### 阶段 5：FBI 侦办逮捕与联邦司法定罪宣判

* **行为序列与强迫交互**：
  1. 2024 年 10 月 17 日，FBI 在阿拉巴马州雅典市逮捕 Eric Council Jr.。
  2. 2025 年 2 月 10 日，Council 在美国哥伦比亚特区联邦地区法院就串谋实施加重身份盗窃及访问设备欺诈罪名认罪。
  3. 2025 年 5 月 16 日，联邦地区法官 Amy Berman Jackson 判处其 14 个月监禁、3 年监外监管（禁止使用计算机访问暗网或再实施身份欺诈），并责令没收其 `$50,000` 非法所得。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Alabama Man Sentenced in Hack of SEC X Account - DOJ (2025-05)](https://www.justice.gov/usao-dc/pr/alabama-man-sentenced-hack-sec-x-account-spiked-value-bitcoin)
  * [FBI Arrests Alabama Man in January 2024 SEC X Hack - DOJ](https://www.justice.gov/usao-dc/pr/fbi-arrests-alabama-man-january-2024-sec-x-hack-spiked-value-bitcoin)
