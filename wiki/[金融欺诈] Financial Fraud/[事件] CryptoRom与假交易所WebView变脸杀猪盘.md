# [事件] CryptoRom 与假交易所 WebView 变脸杀猪盘

* **攻击类型**：金融欺诈（虚假投资理财 / 杀猪盘）
* **活跃时间与地区**：2023–2026 · 全球及华语区
* **涉事软件与样本**：`Ace Pro` (`com.QRCheck.APP` → `acedealex[.]xyz/wap`)、`MBM_BitScan` (`flyerbit8[.]com`)、`AIGPA X G-M`、`BerryX`、`BoneGlobal`、`SB-INT` (`com.finans.trader`)、`UWORK` 套件、`Fool's Gold` 篡改版 MetaTrader 4、“华沙数字资产”、“高盛交易所”

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 社交引流与装壳** | 社交平台私信建立信任，诱导从官方商店下载无害工具壳（二维码扫码/3D计算器/新闻壳）或借 iOS TestFlight / WebClip / PWA 侧载安装 | **【利益诱惑 / 内幕承诺】**<br>「专家指导，稳赚不赔」<br>宣称拥有「特殊资源」带单高额回报 |
| **2. 条件触发变脸** | 运行期向远端 C2 拉取 JSON 热切全屏虚假交易所 WebView，或过时间锁（如 `SB-INT` 2024-07-22 后）、或在新闻搜索框输入暗语（`UWORK`）解锁交易盘 | — |
| **3. 小额放行与大额加仓** | 引导从正规交易所划转 USDT 或向动态个人账户充值；后台操控虚构盈利 K 线，首笔小额出金放行建立信任，怂恿持续加仓 | — |
| **4. 提现锁死与连环补缴** | 大额提现时状态置为 `locked`，拒不账面内扣，强制拉起内置客服窗索要外部税费/保证金；缴清后继续以“账户异常/资金卡块”循环收费 | **【提现前置伪合规 + 恐吓】**<br>索要「20% fee / 20 percent tax」（华沙数字资产索要 15% 个税），并叠加「假代垫一半税费」催促自筹另一半<br>缴税后称存在「insecure behavior」需追加「20 percent deposit」，谎称资金「stuck in the block」 |

### 汇聚信源与样本
* [Sophos: Fraudulent CryptoRom Trading Apps (2023-02)](https://www.sophos.com/en-us/blog/fraudulent-cryptorom-trading-apps-sneak-into-apple-and-google-app-stores)
* [Sophos: Sha zhu pan scam uses AI chat tool (2023-08)](https://www.sophos.com/en-us/blog/sha-zhu-pan-scam-uses-ai-chat-to-target-iphone-and-android-users)
* [Sophos: Fool's Gold Fake Gold Market Scam](https://www.sophos.com/en-us/blog/fools-gold-dissecting-a-fake-gold-market-pig-butchering-scam)
* [Group-IB: Unmasking Pig Butchering Apps SB-INT](https://www.group-ib.com/blog/pig-butchering/)
* [Infoblox: Scaling the Fraud Economy UWORK](https://www.infoblox.com/blog/threat-intelligence/scaling-the-fraud-economy-pig-butchering-as-a-service)
* [福建省公安厅：假冒华沙数字资产App剖析](https://gat.fujian.gov.cn/ztzl/fjjffpzxrx/spjq/202312/t20231220_6362145.htm)
* [湖南省公安厅：警惕虚假投资理财诈骗（高盛交易所）](https://gat.hunan.gov.cn/gat/ztzl2/qfqz/202604/t20260416_33956050.html)
