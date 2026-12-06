# [事件] Crocodilus 与 SparkCat 加密钱包助记词伪备份与 OCR 窃密

* **攻击类型**：密码框诱导（Web3 助记词伪备份框 / 端侧相册 OCR / 盲签）
* **活跃时间与地区**：2025–2026 · 全球（含 App Store 与 Google Play）
* **涉事软件与样本**：**Crocodilus**（`quizzical.washbowl.calamity`，`c5e3edafdfda...`）；**SparkCat**（潜伏于 ComeCome 等双商店应用，Google Play 下载近 25 万次）；**EVM Wallet Drainers**（2024 盗刷 $4.94 亿，2025 盗刷 $8,385 万）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 伪装应用入驻或侧载** | Crocodilus 通过专有 Dropper 绕过 Android 13+ 受限设置并诱导开启无障碍；SparkCat 潜伏进官方商店外卖/AI 客服应用，以客服传图为由索取相册权限 | — |
| **2. 12 小时清零恐吓覆盖层 / 相册 OCR** | Crocodilus 监测加密钱包打开后弹出全屏恐吓覆盖层，迫使用户自行进入钱包设置打开「显示助记词」页面，无障碍日志器同步抓取明文；SparkCat 在后台用端侧 OCR 扫描相册中的助记词截图 | **【故障/清零恐吓】**<br>Crocodilus 覆盖层原话：「Back up your wallet key in the settings within 12 hours. Otherwise, the app will be reset, and you may lose access to your wallet.」 |
| **3. 链下盲签资产清零** | 伴随 DApp 钓鱼页诱导在钱包原生弹窗点击确认 `Permit / Permit2 MAX_UINT256` 或 `EIP-7702` 离线委托签名，一键划空多链代币 | — |







### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 静态逆向提取的高危权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `Crocodilus` / `nuttiness.pamperer.cosmetics` | `6d55d90d021b0980...` | 高危权限: `CALL_PHONE`, `CAMERA`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `READ_CONTACTS` | [查看完整逆向](./samples/%5Bsample%5D%20Crocodilus_nuttiness.pamperer.cosmetics_6d55d90d.md) |

| `Crocodilus` / `sizing.catsup.thriving` | `c59222cc8ef42f7f...` | 2026-12 最新二阶段包（`targetSdk=35` 仿 `Chrome`）+ 全事件无障碍 + 设备管理器 `<force-lock/>` + 假 JSON 噪声与 12 小时助记词倒计时收割 | [查看完整逆向](./samples/%5Bsample%5D%20Crocodilus_sizing.catsup.thriving_c59222cc.md) |
### 汇聚信源与样本
* [ThreatFabric: Exposing Crocodilus (2025-03-28)](https://www.threatfabric.com/blogs/exposing-crocodilus-new-device-takeover-malware-targeting-android-devices)
* [Kaspersky: SparkCat First OCR Stealer in App Store (2025-02-07)](https://www.kaspersky.com/blog/ios-android-ocr-stealer-sparkcat/52980/)
* [Scam Sniffer 2025 Annual Crypto Phishing Report (2026-01)](https://drops.scamsniffer.io/scam-sniffer-2025-crypto-phishing-losses-fall-83-to-84-million/)
