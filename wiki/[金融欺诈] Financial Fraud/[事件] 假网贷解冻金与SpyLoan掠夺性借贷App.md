# [事件] 假网贷解冻金与 SpyLoan 掠夺性借贷 App

* **攻击类型**：金融欺诈（虚假网贷 / 掠夺性借贷）
* **活跃时间与地区**：2023–2026 · 中国大陆及全球（东南亚/拉美/印度/非洲）
* **涉事软件与样本**：国内假冒“小米金融”等网贷 App；Flutter 家族 `MoneyMonger`；ESET 17 款 SpyLoan（下载超 1,200 万次，如 `com.aa.kredit.android`）；McAfee 15 款共享 C2 SpyLoan（下载超 800 万次，如 `com.prestamoseguro.ss`、`com.voscp.rapido`）；本机反编译样本 `com.capital.nhn.cap`

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 零门槛诱饵与倒计时** | 短信链接侧载或商店下载；开屏展示虚拟高额授信及 `85% approval rate` 实时倒计时催促立即借款 | **【零审秒批诱惑】**<br>「无抵押」「免征信」「低息贷款」「快速放款」「85% approval rate」 |
| **2. 强制隐私权限与敏感资料采集** | 拒绝网页端借款强制装 App；隐私协议用 JS 动态加载规避审核，冷启动连续弹窗强索通讯录/短信/通话记录/相机/存储权限（拒绝即阻断流程），表单收身份证与自拍 | **【伪装风控合规索权】**<br>媒体权限「to conduct a risk assessment」、短信权限「to properly identify you」、通话记录权限「to confirm our app is installed on your own phone」 |
| **3. 提现报错与解冻金死循环** | 国内假网贷点击“提现至银行卡”必弹窗报错“银行卡有误/冻结”，跳内置客服要求向外部账户打解冻金；海外 SpyLoan 后台 AES 加密回传全量通讯录实施未放款或到期前爆破催收 | **【差错归咎 + 法务/征信恐吓】**<br>「银行卡有误」「贷款金额被冻结需要交解冻费」「手续费/保证金/刷流水验资」；假小米金融索要 6,000 元并威胁「恶意套用贷款罪」<br>SpyLoan 催收：「Is the debt you have worth your peace of mind and that of your loved ones?」 |

### 汇聚信源与样本
* [ESET: SpyLoan Predatory Fintech Loan Apps (2023-12-05)](https://www.welivesecurity.com/en/eset-research/beware-predatory-fintech-loan-sharks-use-android-apps-reach-new-depths/)
* [McAfee Labs: SpyLoan 15款共享C2涉诈网贷逆向 (2024-11-25)](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/spyloan-a-global-threat-exploiting-social-engineering/)
* [Zimperium: MoneyMonger Moves to Flutter](https://zimperium.com/blog/moneymonger-predatory-loan-scam-campaigns-move-to-flutter)
* [央视新闻/公安部：十大高发电诈与假网贷解冻金案例 (2024-06-25)](https://news.cctv.com/2024/06/25/ARTIYMSbCr7WFiBRmFcUYka3240625.shtml)
* 关联样本剖析：`wiki/[样本逆向报告] Sample Analysis/[sample] 在野涉诈APK代码级逆向实证_FeiQQ与NHNCapital.md`
