# [事件] SparkCat 首个同时打入 App Store 与 Google Play 的 Google ML Kit 相册 OCR 助记词木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2025 · 欧洲、亚洲与阿联酋（Google Play 下载超 242,000 次，首次突破苹果 App Store 审核）
* **涉事软件与样本**：`SparkCat`（寄生于外卖应用 `ComeCome` Android `com.bintiger.mall.android` / iOS `com.lc.btdj` 及 `org.safew.messenger`、`com.websea.exchange`，恶意 SDK `com.spark.stat` / iOS `googleappsdk`，Android MD5 `f99252b23f42b9b054b7233930532fcd`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 将恶意 OCR SDK 伪装成统计框架植入正常外卖、AI 聊天与交易所应用，同步上架 **App Store 与 Google Play**。 | **【C2 下发多语种相册 OCR 窃密关键词】**<br>目标关键词：「助记词」「助記詞」「Mnemonic」「Phrase」（权限弹窗逐字原话未以纯文本披露） |
| **2. 诱导进入/下载** | 初始化从 GitLab 拉取加密配置；等到用户点开「在线客服聊天」发图片时，顺理成章弹出相册读取权限请求（若 `pw=1` 则用户拒绝后反复复弹直至同意）。 | — |
| **3. 端内强迫交互** | 静默解密运行基于 **Google ML Kit** 的离线 OCR 图像文字识别插件，后台全盘扫描手机相册截图，自动锁定包含钱包助记词与密码的图片。 | — |
| **4. 盗刷/收割** | 经自定义 Rust 加密协议将命中的助记词截图悄悄上传至 AWS S3 存储桶盗空链上钱包。 | — |

### 汇聚信源与样本
* [Kaspersky Securelist: SparkCat Crypto Stealer in Google Play and App Store (2025-02)](https://securelist.com/sparkcat-stealer-in-app-store-and-google-play/115385/)
* [卡巴斯基中国：在 App Store 和 Google Play 发现首个 OCR 助记词窃密木马 SparkCat (2025-02)](https://www.kaspersky.com.cn/about/press-releases/appstore)
