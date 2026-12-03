# [事件] Inferno、AngelX、EIP-7702 盲签 Drainer 与官方商店 26 款假钱包（SparkKitty）

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 全球（iOS App Store / Google Play / Web3 移动浏览器）
* **涉事软件与样本**：Inferno Drainer、Angel Drainer / AngelX、Pink Drainer、CJK-VM 18 换皮 Drainer 引擎；官方应用商店上架的 SparkCat / SparkKitty 相册 OCR 窃密家族及 26 款仿冒 MetaMask / Ledger / Trust Wallet / imToken / TokenPocket / Coinbase 假钱包 App；EIP-7702 恶意委托合约（如 `0x63c0c19a282a1B52b07dD5a65b58948A07DAE32B`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **Drainer 钓鱼站线**：劫持项目方官方 X/Discord 账号发布假空投、伪造链上代币安全检测工具（如 `Analyzr`、`DevWatch`），或利用外包客服泄露 KYC 发送假风控工单邮件；<br>• **官方商店假钱包线**：通过关键词优化将 26 款高仿主流加密钱包或内置恶意 SDK 的应用直接上架 Apple App Store 与 Google Play。 | **【空投利益诱惑 / 伪装安全检测工具】**<br>「Decode Every Token.」<br>「Read every EVM token before you ape.」 |
| **2. 诱导进入/下载** | 假 dApp 页面将全站所有交互元素（包括 `"Check Eligibility"`、`"Learn More"` 乃至文章链接）全部绑定强制唤起钱包连接逻辑；前端利用 CJK Unicode 虚拟机解释器与独立 iframe 隐藏恶意脚本。 | **【全页面强迫唤起连接】**<br>点击任意按钮均强制弹出：「Connect Wallet」 |
| **3. 端内强迫交互** | • **高价值资产筛选与盲签轰炸**：后端通过 `eth_call` 静默扫描钱包余额，按资产价值排序连续弹出 `Permit`/`Permit2`、`setApprovalForAll` 或以太坊 Pectra 升级后的 **`EIP-7702` 账户委托批量签名**请求，用户拒签则立即换下一种签名模板反复弹窗；<br>• **假钱包直输助记词 + 相册 OCR 静默扫图**：商店假钱包直接弹出助记词导入框，而 SparkCat / SparkKitty 则在请求相册权限后，用本地 OCR 模型静默扫描手机相册中含助记词截图的图片。 | **【伪装安全备份恐吓（Crocodilus 同类钱包覆盖层）】**<br>「Back up your wallet key in the settings within 12 hours. Otherwise, the app will be reset, and you may lose access to your wallet.」 |
| **4. 盗刷/收割** | 受害人一旦点击签名或导入助记词，Drainer 智能合约借道合法 DEX 路由（如 SushiSwap Router）伪装正常交易瞬间抽空全部代币与原生资产（2024–2025 累计窃取超 5.7 亿美元）。 | — |

### 汇聚信源与样本
* [Scam Sniffer: 2025 Crypto Phishing Report — Permit & EIP-7702 Batch Signatures (2026-01-03)](https://drops.scamsniffer.io/scam-sniffer-2025-crypto-phishing-losses-fall-83-to-84-million/)
* [SlowMist: 2025 Mid-Year Blockchain Security Report — EIP-7702 Exploit & Support Ticket Phishing (2025-06-30)](https://www.slowmist.com/report/SlowMist-first-half-of-the-2025-report(EN).pdf)
* [Kaspersky: 26 Fake Crypto Wallet Apps Found on Apple's App Store (2026-04-20)](https://www.kaspersky.com/about/press-releases/kaspersky-finds-26-fake-crypto-wallet-apps-on-apples-app-store-that-can-drain-digital-assets)
* [Securelist: SparkKitty Trojan Spy in App Store and Google Play (2025-06-23)](https://securelist.com/sparkkitty-ios-android-malware/116793/)
* [Blockaid: Unmasking Wallet Drainers — Step-by-Step Breakdown (2024-10-13)](https://blockaid.io/blog/unmasking-wallet-drainers-step-by-step-breakdown-of-a-crypto-heist)
* [Blockaid: Threat Report — AngelX (2024-09-04)](https://blockaid.io/blog/threat-report-angelx)
* [Malanta.ai: Eighteen Drainers. One Engine (CJK-VM) (2026-11-12)](https://www.malanta.ai/blog-posts/eighteen-drainers-one-engine-a-buyer-who-is-not-the-builder)
