# [事件] 滥用 TestFlight 与企业签名分发假 Web3 钱包及 macOS PamStealer 双弹窗窃密

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 全球 iOS 与 macOS 加密资产持有者与开发者
* **涉事软件与样本**：灰产 `TestFlight` 内测签名投资盘（`BTCBOX`、`BitFury`）、iOS 企业证书重打包钱包 `iOS/FakeWallet.A`（篡改版 `Bitpie` `0b60c44749b43147d40547b438b8ccb50717b319ef20d938ab59f0079d1ba57c`、`MetaMask` `3f82ba5ab3c3e9b9ddeaa7c33c670ce806a5e72d409c813ff7328434e2054e6d`、`TokenPocket` `a092c7dd0e9def1c87fb8819cb91b4ece26b140e60e5ad637768113733541c2b`）及 macOS 编译态脚本窃密木马 `PamStealer`（仿冒 `Maccy` 与 `Wavel` 钱包）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | **iOS 侧**：通过杀猪盘私聊或高仿 App Store 落地页谎称官方钱包因合规下架，提供官方 `TestFlight` 公开内测链接（上限万人免审）或企业签名安装包；**macOS 侧**：在仿冒工具站（`maccyapp.com`、`wavel.app`）提供 DMG 镜像。 | **【谎称官方商店下架与诱导下载更新】**<br>App 内横幅谎称正版钱包「unavailable in the App Store」，诱导点击「download an update below」。 |
| **2. 诱导进入/下载** | iOS 企业包触发未受信任企业级开发者拦截时，配备图文教程诱导用户进入「设置 → 通用 → VPN 与设备管理」手动点击信任并在 iOS 18+ 点击「允许并重启」；macOS `PamStealer` 则在 DMG 内放置隐藏扩展名的 `.scpt` 编译态脚本，双击自动唤起系统 `Script Editor` 诱导按 `⌘+R` 无视隔离属性直接运行。 | **【系统企业签名信任与终端脚本引导】**<br>iOS 阻断提示：「Untrusted Enterprise Developer」→「Allow & Restart」 |
| **3. 端内强迫交互** | **iOS 假钱包**：使用独立 Bundle ID 与真钱包共存，注入 `libDevBitpieProDylib.dylib` 直接钩取助记词页面或弹出「安全检查」本地网页索要助记词；**macOS `PamStealer`**：先用 `SIGSTOP`/`SIGKILL` 冻结 `BTMNotificationAgent` 抹除系统后台驻留通知，再调用本机 `PAM` 接口弹出**实时校验正确性**的假系统密码框（输错无限重弹），紧接着弹出假损坏提示掩人耳目，40 分钟后再弹带 `Finder` 图标的完全磁盘访问授权框。 | **【PAM 真校验密码框 + 假安装包损坏双簧弹窗】**<br>假授权框：「Maccy wants to make changes. Enter your password to allow this」（或「macOS wants to make changes」）<br>假损坏掩护框：「'Maccy' is damaged and can't be opened. You should move it to the Trash」<br>`TestFlight` 盘锁死提现：「my account has been frozen until I pay an enormous 20% tax fee on the profits.」 |
| **4. 盗刷/收割** | 窃取助记词清空多链资产，或用已验证的开机密码解锁 `login.keychain-db` 并热补丁替换 `/Applications/Ledger Live.app` 内的 `app.asar` 持久窃密。 | — |

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_202612_PamStealer_FakeMaccyClipboardManager_HFS_DMG_140ee28f|macOS 2026-12 PamStealer（首次入库实样）仿冒开源剪贴板工具 Maccy.dmg（734 KB HFS 压缩镜像，借开发者刚需工具投毒窃取钥匙串与双弹窗口令实样）]]（`2026-12-04` | `macOS` | `140ee28ff537`）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `PamStealer` / `Maccy.dmg` | `a149325ec7771f57...` | 伪装 `Maccy` 剪贴板 DMG + 原生 `NSAlert` + 直接链接 `libpam`/`pam_authenticate` 实现零 `osascript`、零 `dscl` 子进程本机口令真伪校验 | [查看完整逆向](./samples/%5Bsample%5D%20PamStealer_Maccy.dmg_a149325e.md) |

### 汇聚信源与样本
* [Sophos: CryptoRom Swindlers Abuse Apple TestFlight & WebClips to Target iPhone Users (2023/2024)](https://www.sophos.com/en-us/blog/cryptorom-bitcoin-swindlers-continue-to-target-vulnerable-iphone-and-android-users)
* [ESET Research: Phishing in iOS Standalone PWA Applications (2024-08)](https://www.eset.com/blog/en/research/be-careful-what-you-pwish-for-phishing-in-pwa-applications/)
* [Sophos: Evil Evolution — ClickFix, MacSync & Trojanized Ledger Live on macOS (2026-03)](https://www.sophos.com/en-us/blog/evil-evolution-clickfix-and-macos-infostealers)
* [Kaspersky Securelist: FakeWallet Cryptostealer Campaigns Targeting iOS Users (2026-04)](https://securelist.com/fakewallet-cryptostealer-ios-app-store/119474/)
* [Jamf Threat Labs: PamStealer — macOS Infostealer Abusing Compiled AppleScript & PAM Verification (2026-07)](https://www.jamf.com/blog/pamstealer-macos-infostealer-applescript-rust/)
* [Jamf Threat Labs: PamStealer Wavel Variant Silencing BTM Notifications on macOS (2026-09)](https://www.jamf.com/blog/pamstealer-wavel-macos-infostealer/)
