# [事件] 巴西 PixRevolution、PixBankBot、BrasDex、GoatRAT 与 Rocinante 即时支付劫持矩阵

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 巴西、秘鲁及拉丁美洲（Android）
* **涉事软件与样本**：PixRevolution（伪装邮政 `Correios` / `Sicredi X`，无障碍服务名 `Revolution`）、PixBankBot（`liberdade.tec.com`，`a35124dbbb2313dbc9152f44e0073d69d9baee5829b1d2c07e5490fcc1073ac1`）、BrasDex（`b549733ed3b77d97c7b2f9f651f22abc4df50899c01612a28ec6809d1a2c0040`）、GoatRAT（`6583a9b6b83738e0bf2a261fc04483e18772da3241e467fdef37a8e27b1869a7`）、Rocinante / PegasusSpy（`a4886346e8bcfd20f6b5131f2440004675cf851fa86fef7594f8096f63eb6a38`）、Zanubis（伪装秘鲁能源账单）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过 WhatsApp 蠕虫（如 `Water Saci`）、仿冒 Google Play 下载页或钓鱼短信分发伪装成邮政物流（`Correios`）、银行安全模块（`Módulo de Segurança`）、积分兑换或能源账单（`Factura_*.apk`）的安装包。 | — |
| **2. 按手机品牌定制无障碍解锁教学** | 侧载安装后，PixRevolution 自动识别三星、小米、摩托罗拉等不同品牌机型，展示针对该 ROM 界面差异的分步解锁受限设置与开启无障碍图文向导，并用虚假隐私承诺消除戒心。 | **【虚假无害承诺消除戒心】**<br>「This permission is only used to enable app features. No personal information is collected.」 |
| **3. 端内强迫交互** | • **免硬编码包名的全局交易词监听（PixRevolution）**：代码中不写死任何目标银行包名，直接由无障碍监控全机所有应用屏幕上的 PIX 交易关键词；<br>• **欺骗按压真实指纹传感器（PixBankBot）**：当网银转账触发系统指纹生物识别校验时，木马立即弹出伪造「手机系统更新收尾」提示框，哄骗受害者主动将手指按在指纹传感器上完成真实交易放行；<br>• **30 分钟超长伪更新锁屏（Zanubis）**：弹出「屏幕组件正在更新需等待约 30 分钟」全屏遮罩掩护后台操作。 | **【伪装系统更新骗取真实指纹按压】**<br>葡语界面原话：「Para finalizar a atualização do seu celular, precisamos que você coloque sua digital. É simples e seguro! Basta posicionar o dedo no sensor indicado e aguardar a confirmação.」（为完成手机更新，请按压您的指纹，简单安全！） |
| **4. 盗刷/收割** | 趁受害者发起 PIX 转账或按压指纹瞬间，远端坐席/ATS 脚本在遮罩下将收款方 PIX 密钥（Chave）实时替换为钱骡账户并改大金额；PixBankBot 若检测到账户余额低于 500 雷亚尔或盗刷得手后会自动触发卸载销毁痕迹。 | — |

### 汇聚信源与样本
* [Zimperium: PixRevolution — The Agent-Operated Android Trojan Hijacking Brazil's PIX Payments in Real Time (2026-03-11)](https://zimperium.com/blog/pixrevolution-the-agent-operated-android-trojan-hijacking-brazils-pix-payments-in-real-time)
* [Cyble: PixBankBot — New ATS-Based Malware Poses Threat to Brazilian Banking Sector](https://cyble.com/blog/pixbankbot-new-ats-based-malware-poses-threat-to-the-brazilian-banking-sector/)
* [Cyble: GoatRAT — Android Banking Trojan Variant Targeting Brazilian Banks](https://cyble.com/blog/goatrat-android-banking-trojan-variant-targeting-brazilian-banks/)
* [ThreatFabric: Double Trouble in LATAM — BrasDex & Casbaneiro](https://www.threatfabric.com/blogs/double-trouble-in-latam)
* [ThreatFabric: Rocinante — The Trojan Horse That Wanted to Fly (2024-08-28)](https://www.threatfabric.com/blogs/the-trojan-horse-that-wanted-to-fly-rocinante)
* [Kaspersky Securelist: Evolution of Zanubis Banking Trojan for Android (2025-05-28)](https://securelist.com/evolution-of-zanubis-banking-trojan-for-android/116588/)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] Banker_WhatsWhereAntiUninstall_1349c3c6]] — 真机 UTG 实测巴西银行木马（`service.webview.webkisz`），以“实时追踪任意 WhatsApp 号码”为社工诱饵且对外错配三个不同名称（`WhatsWhere`/`WhatsRastreio`/`WhatsLocaliza`），冷启动弹双 Toast 直跳无障碍页，获权后自动连按最近任务关闭设置、自点悬浮窗开关，并遇卸载器连按 BACK 强阻撤权。
- [[[sample] BrazilINSS_RevolutionBlankA11y_3a59035c]] — 2026 年巴西 `PixRevolution` 关联实样（`com.fenixeye.rvl`，资源残留 `meu.inss.gov.br` 社保仿冒），将无障碍名称与描述双双置为空串导致系统列表出现空白条目，教学页却指导开启 `Revolution`，获权 800ms 即弹全屏黑遮罩自动点确屏幕共享并阻断撤权。
