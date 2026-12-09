# [事件] 欧美陌生快递空包附二维码刷单与钓鱼合流（Brushing + Quishing）

* **攻击类型**：密码框诱导 / 实体刷单空包与二维码钓鱼合流窃取 PII 金融凭据及诱导授权恶意应用（Brushing Scam + Quishing）
* **活跃时间与地区**：2025 年 2 月 – 2025 年 7 月（美国邮政检查局 USPIS 于 2025-02-20 发布 Quishing 专项警示；美国联邦调查局 FBI 于 2025-07-31 发布警报编号 `I-073125-PSA`） · 美国全境 · 定量指标：属国家级执法与邮政监管机构预警的新兴合流变体（FBI 指出该手法当前覆盖范围虽尚不及其他常见诈骗广泛，但犯罪分子持续演进手段，需高度警惕；两篇原始公告未披露具体涉案人数与总损失金额）
* **涉事软件与样本**：物理投放载体为未附带任何寄件人信息的陌生快递包裹（unsolicited packages without sender information）、小礼品或未订购商品（small gift / unsolicited merchandise）及内附纸质二维码卡片（card containing a QR code）；线上仿冒对象包括看似合法的政府机构（government agency）、银行（bank）或其他知名商业公司网站；攻击目标为手机摄像头扫码入口、移动浏览器网页表单及恶意手机应用权限（malicious software that steals data from phone）；窃取目标字段涵盖账户用户名与密码（account usernames and passwords）、社会安全号码（SSN）、出生日期（date of birth）、信用卡与借记卡号（credit and debit card numbers）及个人识别码（PINs）（无特定涉案包名、域名或 SHA-256 哈希披露）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：寄送隐藏寄件人信息的陌生刷单空包并内附二维码卡片

* **行为序列与强迫交互**：
  1. 犯罪分子结合传统“刷单诈骗（Brushing Scam）”投递模式，向并未下单网购的目标受害者门前寄送一个装有小礼品或廉价商品的陌生快递包裹。
  2. 为最大化激发收件人好奇心并驱动其扫描二维码，犯罪分子在寄送此类包裹时刻意不标注任何寄件人信息（ship the packages without sender information），仅在包裹内放置一张印有可扫描二维码的卡片。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（陌生包裹内附卡片诱饵）】**
> * 包裹内的二维码卡片以“登记领取该赠礼（registering the gift）”以及“查询获取寄件人更多身份信息（get more information about the sender）”为诱饵，诱导收件人使用手机扫描卡片上的二维码。

#### 阶段 2：手机扫码绕过邮件防护直达仿冒权威机构落地页

* **行为序列与强迫交互**：
  1. 受害者出于查明神秘寄件人身份或签收赠品的心理，直接使用智能手机扫描实体卡片上的二维码；该链路完全脱离电子邮箱与短信通道，从而避开了邮件与短信安全网关的常规链接拦截（USPIS 同时指出，同源 Quishing 团伙还会在高人流公共场所张贴实体二维码或通过陌生邮件/短信催促立即扫码）。
  2. 扫码后手机浏览器被自动导向犯罪分子控制的仿冒网站（spoof website），该网站常高度模仿政府机构、银行或知名商业公司的页面外观，借权威机构名义赋予索要信息行为以合法性假象。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文字（仅记载仿冒落地页伪装为政府机构、银行或其他知名商业公司网站以增加可信度）。

#### 阶段 3：端内表单诱骗输入高敏 PII/银行卡凭据或诱导下载授权恶意软件

* **行为序列与强迫交互**：
  1. **网页表单窃密路径（USPIS 披露）**：仿冒落地页通过交互表单诱骗受害者提交个人身份信息（PII）及金融凭据，具体目标包括账户用户名与密码、社会安全号码（SSN）、出生日期、信用卡与借记卡号以及个人识别码（PINs）等高敏数据。
  2. **恶意软件下载与授权路径（FBI 警报 I-073125-PSA 披露）**：部分变体中的二维码跳转页面会提示受害者提供个人及金融信息，或在受害者不知情的情况下诱导其下载安装用于窃取手机本地数据的恶意软件，并要求受害者授予手机应用权限及网站/应用访问权限（authorizing phone permissions and access to websites and applications）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（扫码落地页交互提示）】**
> * 二维码跳转页面向收件人弹出提示，要求其填写个人与金融信息，或诱导其下载并授权手机恶意应用与网站访问权限（prompts the recipient to provide personal and financial information or unwittingly download malicious software / authorize phone permissions）。

#### 阶段 4：金融盗刷、冒名开户与电商刷单闭环收割

* **行为序列与强迫交互**：
  1. 犯罪分子利用窃取到的 SSN、银行卡号、PIN 与账户凭据直接盗刷受害者资金，或在受害者毫不知情且未经授权的情况下，以其身份在金融机构开设新账户或实施各类金融欺诈。
  2. 若受害者在阶段 3 下载并授权了恶意应用，其手机内存储的各类个人与金融数据将被持续窃取。
  3. 与传统刷单诈骗（Brushing Scam）一脉相承，犯罪分子同时盗用受害者的姓名与地址等收件信息在电商平台上为对应商品发布虚假正面评价（post a positive review of the product），完成“虚假刷评 + 金融盗窃”的双重收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FBI Cyber Alert: Unsolicited Packages Containing QR Codes Used to Initiate Fraud Schemes (2025-07-31)](https://www.fbi.gov/investigate/cyber/alerts/2025/unsolicited-packages-containing-qr-codes-used-to-initiate-fraud-schemes)
  * [USPIS Scam Article: Quishing (2025-02-20)](https://www.uspis.gov/news/scam-article/quishing)
