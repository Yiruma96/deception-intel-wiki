# [事件] Firefox 与 Chrome 克隆加密钱包扩展、买壳投毒与宿主机硬件钱包钓鱼

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 全球（Firefox Add-ons / Chrome Web Store / Edge Add-ons / Windows）
* **涉事软件与样本**：收购投毒扩展 `Enable Right Click & Copy`（`pkoccklolohdacbfooifnpebakpbeipc`）与 `QuickLens v5.8`（`fa3d0c8c8e9f3dacaa9f34e42ad63dceeba16689e055b90e9a903fa274d35df0`）；Firefox 假钱包簇 `Raabby WaIIet`（`2f9270269e631bc4fd634d741afcfc3df8f54e43e40b16f38660fe8ce6c26f51`）、`0KX WEB3`、`℞ab␢y Wa❘Iet`、假 `Phantom`/`Jupiter`/`Bitget`；Solana `Bull Checker`；宿主机侧载扩展木马 `ViperSoftX` / `Needle Stealer`（`95dcac62fc15e99d112f7687292e34de0e8e0a39e4f12082f726fa1b50ed`）与 `OkoBot SeedHunter`

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **买壳养号静默投毒**：在 `ExtensionHub` 低价收购拥有数万存量用户的 Featured 合法扩展（如右键复制工具 `Enable Right Click & Copy`、截图识字 `QuickLens`），直接推送带毒更新；<br>• **跨浏览器空白期截流与异形字**：利用部分主流钱包未出 Firefox 版的空白期，用异形字上架 `Raabby WaIIet`、`℞ab␢y Wa❘Iet`、`0KX WEB3`；或在 Reddit 推广 Solana 持仓查询插件 `Bull Checker`。 | **【异形字品牌伪装 / 零数据收集虚假承诺】**<br>商店名称：「Raabby WaIIet」「℞ab␢y Wa❘Iet」「0KX WEB3」（打开后标题渲染为正版 `Rabby Wallet`）<br>隐私声明谎称收集：「no data」 |
| **2. 诱导进入/下载** | `Bull Checker` 以查看 Memecoin 持仓为名诱导授予全网页 `"read and write"` 读写权限；`TradingClaw` 假 AI 交易站或盗版软件则在宿主机通过计划任务强行侧载 `VenomSoftX` / `Needle` 浏览器扩展。 | — |
| **3. 端内强迫交互** | • **全屏 DOM 替换硬件钱包恢复向导**：当已安装买壳扩展的用户访问正规 `ledger.com` 或 `trezor.io` 官网时，扩展全屏接管 DOM 注入像素级仿冒的 `Ledger Live / Trezor` 固件更新恢复向导，强迫输入 12/18/24 词助记词；<br>• **USB 插拔物理触发假恢复页（SeedHunter）**：监听本机 USB VID/PID，一旦受害者插入实体 Ledger / Trezor 硬件钱包，立即向 `Ledger Live` Electron 进程注入助记词恢复钓鱼框；<br>• **交易预执行仿真欺骗（Bull Checker）**：在 Jupiter 等官方 DApp 发起交易时篡改底层指令，但保持钱包预签模拟结果显示 `"normal"` 诱骗盲签。 | **【伪装固件损坏恢复向导 / 预签仿真正常欺骗】**<br>注入向导标题：「Ledger Live / Trezor」(update-and-restore wizard)<br>钱包预签模拟状态伪装为：「normal」 |
| **4. 盗刷/收割** | 假钱包扩展在本地密钥环加密前直接 Hook `createKeyringWithMnemonics` 将明文助记词发往 Cloudflare Workers；`ViperSoftX` 同时运行 `TesseractStealer` 深度学习 OCR 扫描电脑截图中包含 `"write down this 12-word secret recovery"` 等字样的助记词备份图并瞬间划空多链资产。 | — |

### 汇聚信源与样本
* [Socket: 19 Chrome and Edge Extensions Deliver a Wallet Drainer and Credential-Stealing Payloads (2026-08-27)](https://socket.dev/blog/chrome-edge-extension-wallet-drainer)
* [Secure Annex: Pixel Perfect — Sold Extension QuickLens Injects Code Through Pixel (2026-02-22)](https://annex.security/blog/pixel-perfect/)
* [Socket: 16 Malicious Firefox Extensions Steal Cryptocurrency Wallet Credentials (2026-10-07)](https://socket.dev/blog/firefox-crypto-wallet-stealers)
* [Bitdefender: Malicious Firefox Add-ons Caught Stealing Cryptowallet Seed Phrases (2026-08-24)](https://www.bitdefender.com/en-us/blog/hotforsecurity/malicious-firefox-add-ons-stealing-cryptowallet-seed-phrases-browser-credentials)
* [Malwarebytes: Malicious Firefox Extensions Impersonate Phantom, Jupiter & Bitget (2026-10-29)](https://www.malwarebytes.com/blog/news/2026/10/malicious-firefox-extensions-impersonate-popular-crypto-wallets)
* [Malwarebytes: Malicious Trading Website (TradingClaw / Needle Stealer) Drops Browser Malware (2026-04-22)](https://www.malwarebytes.com/blog/threat-intel/2026/04/malicious-trading-website-drop-malware-that-hands-over-your-browser-to-attackers)
* [AhnLab ASEC: ViperSoftX Uses Deep Learning-Based Tesseract OCR & Clipboard Hijacking (2024-05-02)](https://asec.ahnlab.com/en/65426/)
