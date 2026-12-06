# [事件] ERMAC V3 与 PixPirate 银行覆盖层与即时支付劫持

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 全球及拉丁美洲（巴西等，Android）
* **涉事软件与样本**：ERMAC V3.0（源码泄露覆盖 700+ 银行与加密钱包应用；SHA-256：`175d4adc5fc0b0d8eb4b7d93b6f9694e4a3089e4ed4c59a2828d0667a9992aaa`）、PixPirate（巴西 Pix 即时支付劫持木马，2026 持续活跃）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过钓鱼短信、WhatsApp 社交链接或恶意下载页传播，伪装为银行安全插件、快递查询、政府福利或系统更新安装包。 | **【伪装系统或应用更新 / 官方通知】**<br>诱导受害者点击钓鱼链接下载仿冒应用安装包。 |
| **2. 诱导进入/下载** | 侧载安装后，PixPirate 常采用双阶段 Dropper 架构并具备隐藏桌面图标能力，规避用户察觉与常规静态查杀。 | — |
| **3. 端内强迫交互** | 冷启动阻断流程，反复诱导授予「无障碍服务（Accessibility Service）」与「悬浮窗（SYSTEM_ALERT_WINDOW）」权限；权限获取后自动监听前台运行应用包名列表。 | **【安全防护核验 / 权限阻断】**<br>以「完成设备安全验证/启用功能」为由强迫开启无障碍与悬浮窗权限。 |
| **4. 盗刷/收割** | • **ERMAC V3 覆盖层窃密**：当受害者打开目标列表中的 700+ 银行或加密钱包 App 时，木马即时弹出与真 App 一致的 HTML 伪造登录密码框（Overlay Injection），窃取账号、登录密码、交易 PIN 及短信/OTP 验证码；<br>• **PixPirate 即时支付劫持**：在受害者使用巴西 Pix 转账时，利用无障碍拦截并静默篡改收款方密钥与金额，或拉起黑屏遮罩自动完成转账。 | — |







### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202504_Anubis_TrojanizedTurkishFinance_FakeGoogleCert_9fc2e5d3|Android 2025-04 Anubis 重打包土耳其金融应用 Döviz Altın Borsa（伪造 Google Inc. 证书 + 重置锁屏密码原语实样）]]（`9fc2e5d32b4a` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android_Ermac_CrpyoCollector_TypoCrypto_11Aliases_4ccf02c8|Android Ermac 拼写错误加密钱包诱饵 CrpyoCollector（34 权限 + 11 别名 + 黑屏窃密实样）]]（`4ccf02c87de6`，`Android`，永久落盘验证）
- [[samples/[sample] Android_TeaBot_VoiceMail_17Perms_KeyguardWebView_b88e7421|[sample] Android_TeaBot_VoiceMail_17Perms_KeyguardWebView_b88e7421（TeaBot/Anatsa银行木马仿VoiceMail：仅17权限+三英文随机词包名angry.grant.doll+泄露AOSP密钥+锁屏与WebView覆盖）]]（`sha256:b88e7421bc61` · 本地实样已落盘）

| 家族 / 实测包名 | SHA-256 | 静态逆向提取的高危权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `Cerberus` / `com.cave.series` | `8beae1f6b21cec17...` | 桌面名 27 个纯空格隐身 + 无障碍/设备管理器伪装土耳其语 `ANDROID GUNCELLEME` + `<force-lock/>` & `<wipe-data/>` + Android Debug 签名 | [查看完整逆向](./samples/%5Bsample%5D%20Cerberus_com.cave.series_8beae1f6.md) |
| `Cerberus` / `com.hmxuxgdngpi.bkqrlzkuwzuj` | `a52d2105d680d029...` | 高危权限: `CALL_PHONE`, `FOREGROUND_SERVICE`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS` | [查看完整逆向](./samples/%5Bsample%5D%20Cerberus_com.hmxuxgdngpi.bkqrlzkuwzuj_a52d2105.md) |
| `Ermac` / `com.jakedegivuwuwe.yewo` | `d0279f6afa15e292...` | 高危权限: `CALL_PHONE`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `READ_CONTACTS`, `READ_SMS` | [查看完整逆向](./samples/%5Bsample%5D%20Ermac_com.jakedegivuwuwe.yewo_d0279f6a.md) |

### 汇聚信源与样本
* [Hunt.io: ERMAC V3.0 Banking Trojan Source Code Leak Analysis (2025)](https://hunt.io/blog/ermac-v3-banking-trojan-source-code-leak)
* [Zimperium: Mobile Fraud in 2026 — Malware Actively Targeting Mobile Banking Apps in LATAM (PixPirate) (2026)](https://zimperium.com/blog/mobile-fraud-in-2026-malware-is-actively-targeting-mobile-banking-apps-in-latam)
- [PixPirate (`com.dam.ninth` / `911fa473`) — 基于国产Auto.js Rhino引擎的巴西即时支付木马与TYPE_ACCESSIBILITY_OVERLAY遮蔽实测逆向](samples/[sample]%20PixPirate_com.dam.ninth_911fa473.md)
- [[[sample] BrasDex_GoogleDocsDualBtnTrap_b1441243]] — 巴西即时支付木马 **BrasDex** 极具欺骗性的交互陷阱样本（`com.mydocs.documents`，`Google Docs`）：弹窗表面提供“继续（Continuar）”与“取消（Cancelar）”两个按钮，逆向实证**两个按钮竟绑定同一个监听器，点取消同样强制跳转系统无障碍设置**诱开 `Ativar Google Docs`。
