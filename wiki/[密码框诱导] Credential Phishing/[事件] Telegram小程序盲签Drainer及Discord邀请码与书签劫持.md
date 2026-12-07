# [事件] Telegram 小程序（Rublevka 与 FEMITBOT）盲签钓鱼及 Discord 失效邀请码与书签劫持

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 全球（Telegram Mini-Apps / Discord 桌面与网页端）
* **涉事软件与样本**：Rublevka Team TMA Drainer（`@RublevkaTeam_Bot`、`9c21d538c2a556f4a5b351b29f3513097ac57643f291ff6d751400d8dbc69489`）、`FEMITBOT`（15 套小程序模板）；Discord 抢注邀请码投递链 `Safeguard#0786` / `captchaguard[.]me` -> `RnrLoader`（`673090abada8ca47419a5dbc37c5443fe990973613981ce622f30e83683dc932`）-> `Skuld Stealer`（`8135f126764592be3df17200f49140bfb546ec1b2c34a153aa509465406cb46c`）+ `ChromeKatz`（`f08676eeb489087bc0e47bd08a3f7c4b57ef5941698bc09d30857c650763859c`）；Discord 恶意 JS 书签（Bookmarklet）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **TMA 小程序线**：借 `Hamster Kombat`、`Notcoin` 空投提现或 TON 质押热度诱导打开 Telegram 内置小程序（隐藏真实外部钓鱼域名）；<br>• **Discord 失效邀请码抢注线**：监控正规项目过期的自定义邀请码（Vanity URL），在攻击者满级服务器抢注同名链接静默劫持官网历史导流，进群后锁死除 `#verify` 外全部频道。 | **【空投领取 / 社区入群核验】**<br>「We're handing out a new token to everyone — just enter the bot and go through KYC verification」 |
| **2. 信任寄生与对冲钱包原生告警** | Rublevka Drainer 在唤起 Phantom / TON 钱包签名前，主动在页面弹出伪造的「社区白名单背书」说明框，专门对冲钱包弹出的「未审核高危应用」红字警告。 | **【主动对冲系统安全警告话术】**<br>「This application hasn't been reviewed by Phantom yet, but it is listed in trusted community-maintained safety databases. You can proceed with confidence — this app is recognized as safe.」<br>「Signing is a safe, gas-less transaction that does not in any way give us permission to perform any transactions with your wallet.」 |
| **3. 端内强迫交互** | • **虚构回退诱导连签（Rublevka）**：谎称交易仅用于反滥用历史核验且会自动回滚，诱导连续点击确认清空 TON/SOL 钱包；<br>• **Discord OAuth2 + ClickFix / 拖拽书签（Bookmarklet）**：先走真实 Discord OAuth2 读取头像昵称增信，再报错「无法检测会话」诱导粘贴命令；或针对管理员诱导将网页「Verify 按钮」（实为 `javascript:` Bookmarklet）拖拽至书签栏后切回 `discord.com` 点击，绕过同源策略（SOP）直接盗走会话 Token。 | **【伪装交易自动回滚 / 会话检测失败】**<br>「Transactions are reverted. Sign all transactions to verificate your account」<br>Discord 伪装报错：「Establishing connection...」「unable to detect discord session.」 |
| **4. 盗刷/收割** | TMA 盲签瞬间排空链上资产；Discord 链落地的 `Skuld Stealer` 直接篡改本地 `Exodus` / `Atomic` 桌面钱包 `.asar` 源码窃密，并挂载 `ChromeKatz` 从浏览器内存直接提取 App-Bound Encryption 加密 Cookie。 | — |

### 汇聚信源与样本
* [Recorded Future Insikt Group: Rublevka Team — Anatomy of a Russian Crypto Drainer Operation (2026-02)](https://www.recordedfuture.com/research/rublevka-team-anatomy-russian-crypto-drainer-operation)
* [CTM360: FEMITBOT — Abuse of Telegram Mini Apps for Large-Scale Fraud Campaigns (2026-05)](https://www.ctm360.com/reports/femitbot-telegram-mini-apps-fraud-campaigns)
* [ESET Research: The Tap-estry of Threats Targeting Hamster Kombat Players (2024-07)](https://www.welivesecurity.com/en/eset-research/tap-estry-threats-targeting-hamster-kombat-players/)
* [Check Point Research: From Trust to Threat — Hijacked Discord Invites Used for Multi-Stage Malware Delivery (2025-06)](https://research.checkpoint.com/2025/from-trust-to-threat-hijacked-discord-invites-used-for-multi-stage-malware-delivery/)
* [Krebs on Security: Discord Admins Hacked by Malicious Bookmarks (Bookmarklet Phishing)](https://krebsonsecurity.com/2023/05/discord-admins-hacked-by-malicious-bookmarks/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_202611_ClipBanker_TrojanizedJQuery1102_MutationObserver_BTCBech32ClipboardHijack_JS_7fdb1968|Web 2026-11 ClipBanker（首次入库网页剪贴板劫持家族）木马化 jQuery v1.10.2（尾部植入 MutationObserver + clipboardData.setData 实时篡改 BTC 地址至 bc1qnm90... 实样）]]（`2026-11-13` | `Web` | `7fdb1968e225`）
- [[[sample] MacStealer_SafeguardLoader_6e4b8438]] — 12.2 MB Universal Fat macOS 窃密器，Ad-Hoc 临时签名直接命名为 **`Safeguard.loader`**，精准呼应 2025–2026 年席卷 Web3 社群的“假 Telegram Safeguard 入群人机验证”跨端窃密链，专攻浏览器凭据与加密钱包。
