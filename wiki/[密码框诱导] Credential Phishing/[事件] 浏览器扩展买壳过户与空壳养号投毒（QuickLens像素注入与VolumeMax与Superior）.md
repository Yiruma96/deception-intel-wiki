# [事件] 浏览器扩展买壳过户与空壳养号投毒（QuickLens 像素注入 / Volume Max / Superior / GreedyBear）

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2025–2026 · 全球桌面浏览器生态（Chrome / Edge / Firefox）
* **涉事软件与样本**：经扩展交易平台易主投毒的 `QuickLens` v5.8（CRX 哈希前缀 `fa3d0c8c`）与 `All Block`、休眠激活集群 `Volume Max`（`mgbhdehiapbjamfgekfpebmhmnmcmemg` / `RedDirection` 战役，共约 150 万用户）、19 款 Chrome/Edge 假更新窃密扩展 `Superior` 以及 150+ 款 Firefox 空壳养号扩展 `GreedyBear`

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 攻击者在扩展收购市场（如 `extensionhub.io`）直接买断拥有数万至上百万真实存量用户的正规高分扩展（如 `QuickLens`），或在 Firefox 商店批量注册百余款空壳扩展刷好评养号（`GreedyBear`），直接继承老用户的免审批自动更新通道。 | **【原正规扩展商店高信誉简介】**<br>「QuickLens seamlessly integrates Google Lens into your browser...」 |
| **2. 诱导进入/下载** | 买壳过户后推送携带后门的新版本（如 `QuickLens` v5.8），利用 `1×1` 透明 GIF 图像 `onload` 事件向网页主世界（Main World）无文件注入远程恶意脚本；`Superior` 集群则在网页顶部渲染高仿浏览器紧急更新横幅。 | **【伪装浏览器更新提示】**<br>「Chrome — Update available」 |
| **3. 端内强迫交互** | 当检测到用户访问硬件钱包管理页或主流交易所时，`Superior` 与 `GreedyBear` 在页面内覆盖伪造的 `Ledger Live` / `Trezor` 数据恢复向导，声称本地钱包存储异常强制要求输入 12–24 词助记词修复；`RedDirection` 激活 `Volume Max` 后静默重定向流量并劫持登录会话。 | **【伪造硬件钱包恢复向导】**<br>冒用「Ledger Live / Trezor」官方品牌界面强索助记词与账户登录密码。 |
| **4. 盗刷/收割** | 实时将用户填入的助记词、私钥与会话 Cookie 外传至攻击者服务器，单集群（如 `GreedyBear`）盗走逾 100 万美元加密资产。 | — |

### 汇聚信源与样本
* [Secure Annex: Buying browser extensions for fun and profit (2025)](https://annex.security/blog/buying-browser-extensions)
* [Secure Annex: Pixel Perfect — Sold Extension QuickLens Injects Code Through Pixel (2025/2026)](https://annex.security/blog/pixel-perfect)
* [LayerX Security: Sleeper Sound — Malicious Sleeper Sound Management Extensions with 1.5M Users (2025)](https://layerxsecurity.com/blog/sleeper-sound-layerx-uncovers-malicious-sleeper-sound-management-extensions-with-nearly-1-5-million-users-worldwide/)
* [eSentire: RedDirection Browser Extension Campaign Advisory (2025)](https://www.esentire.com/security-advisories/reddirection-browser-extension-campaign)
* [The Hacker News: GreedyBear Steals $1M in Crypto Using 150+ Malicious Firefox Wallet Extensions (2025-08)](https://thehackernews.com/2025/08/greedybear-steals-1m-in-crypto-using.html)
* [Socket.dev: 19 Chrome and Edge Extensions Deliver a Wallet Drainer and Credential-Stealing Payloads (2025/2026)](https://socket.dev/blog/chrome-edge-extension-wallet-drainer)
