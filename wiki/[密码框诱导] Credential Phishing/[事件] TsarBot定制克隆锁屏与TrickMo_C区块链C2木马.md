# [事件] TsarBot 定制克隆锁屏与 TrickMo.C 区块链隐蔽 C2 银行木马

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2025–2026 · 欧洲（法/意/奥等）及全球 90 国（Android）
* **涉事软件与样本**：TsarBot（`apk.tsarbot`，覆盖全球 750+ 银行/加密钱包/支付与电商应用，Zimperium 2026 年报列为全球前三大活跃银行木马）、TrickMo.C（2026 变种，动态加载 `dex.module` 并内嵌原生 TON 区块链代理）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **TsarBot**：通过仿冒正规金融机构的钓鱼网站分发；<br>• **TrickMo.C**：在 Facebook 投放以 TikTok 热门内容为主题的恶意广告诱导下载投放器（Dropper）。 | — |
| **2. 诱导进入/下载** | TsarBot 伪装成 `Google Play Services` 系统服务组件完成侧载安装；TrickMo.C 启动后从远端运行时动态拉取核心恶意模块 `dex.module`，同时在本机回环端口启动内嵌原生 **TON 区块链代理**，将所有 C2 通信路由至去中心化 `.adnl` 域名以免疫传统域名封禁。 | **【伪装 Google Play 系统服务】**<br>诱导用户安装并激活假冒的 `Google Play Services` 组件。 |
| **3. 端内强迫交互** | • **按本机真实锁屏类型 1:1 定制假锁屏（TsarBot）**：获授无障碍权限后，TsarBot 先探测受害者手机当前使用的是数字 PIN 还是九宫格图案，动态生成与原机完全一致的**定制伪造锁屏覆盖页**，静默套取真实解锁凭据；<br>• **OTP 通知静默压制（TrickMo.C）**：利用无障碍实时监控并静默屏蔽短信/通知栏弹出的银行一次性验证码（OTP）。 | — |
| **4. 盗刷/收割** | 攻击者利用已窃取的锁屏凭据随时解锁手机，拉起纯黑遮罩（Black Overlay）隐藏屏幕操作，通过多端口 WebSocket 或双向屏幕流直接在受害者真实银行会话内发起即时转账，TrickMo.C 同时开启 SSH/SOCKS5 隧道将受害手机转化为内网跳板。 | — |

### 汇聚信源与样本
* [Zimperium: New 2026 Report Finds TsarBot, CopyBara, and Hook Target 60%+ Global Banking Apps (2026-03-19)](https://zimperium.com/resources/new-zimperium-report-finds-banking-malware-expands-global-reach-targeting-1200-financial-apps)
* [Malpedia: TsarBot (`apk.tsarbot`) Technical Overview & Cyble Reference (2025-03-28)](https://malpedia.caad.fkie.fraunhofer.de/details/apk.tsarbot)
* [Guardsquare: On-Device Fraud and Mobile Malware — TsarBot, CopyBara & Hook (2026-09-29)](https://www.guardsquare.com/blog/on-device-fraud-mobile-malware)
* [The Hacker News: New TrickMo.C Variant Uses TON Blockchain C2 and SOCKS5 Proxies (2026-05-12)](https://thehackernews.com/2026/05/new-trickmo-variant-uses-ton-c2-and.html)
* [Cloud Security Alliance: TrickMo Goes Dark — TON Blockchain C2 Research Note (2026-05-12)](https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/05/CSA_research_note_trickmo-blockchain-c2-ai-detection-evasion_20260512-csa-styled.pdf)
