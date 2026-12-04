# [事件] SpyLoan 掠夺性借贷 App 强索通讯录/相册与 AI P 图群发催收勒索集群

* **攻击类型**：金融欺诈
* **活跃时间与地区**：2024–2026 · 拉丁美洲（Kaspersky 年拦截 52.1 万次）、东南亚、印度与非洲（累计超 1,200 万次下载）
* **涉事软件与样本**：`SpyLoan` 集群（`Cash Loan-Vay tiền` `com.vay.cashloan.cash`、`RapidFinance` `com.restrict.bright.cowboy`、`AA Kredit` `com.aa.kredit.android`、`GuayabaCash` `com.guayaba.cash.okredito.mx.tala`、`TrueNaira`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 在社媒广告与 Google Play / 第三方商店以“低门槛、极速放款、限时倒计时”与海量刷评引流，刻意不提供网页申贷强迫安装 App。 | **【低门槛极速放款与限时倒计时】**<br>（一手报告未逐字披露广告与催收勒索原话） |
| **2. 诱导进入/下载** | 注册申贷环节**强制索取与借贷完全无关的高敏隐私权限**：全量通讯录、短信、通话记录、相册（含 EXIF）、位置、已安装应用列表，并采集身份证与自拍。 | — |
| **3. 端内强迫交互** | 后台立即将通讯录、相册与短信加密回传服务器，随后仅发放远低于承诺额度的超高息超短期贷款（甚至不放款）；部分拉美变种更具备远程锁屏功能逼债。 | — |
| **4. 盗刷/收割** | 还款日前后（甚至提前一天）利用窃取自拍进行 **AI 换脸/P 图伪造不雅照与诽谤通缉令**，向受害者通讯录全部亲友同事轰炸群发，勒索数倍本金。 | — |

### 汇聚信源与样本
* [ESET Research: Beware Predatory Fintech — SpyLoan Android Apps Reach New Depths](https://www.eset.com/blog/en/research/beware-predatory-fintech-loan-sharks-use-android-apps-reach-new-depths/)
* [McAfee Labs: SpyLoan — A Global Threat Exploiting Social Engineering (+75% Surge)](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/spyloan-a-global-threat-exploiting-social-engineering/)
* [Kaspersky Securelist: Mobile Malware Report Q1 2026 — SpyLoan 20.5% Share (2026)](https://securelist.com/malware-report-q1-2026-mobile-statistics/119819/)
