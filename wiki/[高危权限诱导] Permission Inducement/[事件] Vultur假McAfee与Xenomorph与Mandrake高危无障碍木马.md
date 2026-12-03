# [事件] Vultur 假 McAfee、Xenomorph 与 Mandrake 高危无障碍木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2023–2026 · 欧美及全球（Android）
* **涉事软件与样本**：Vultur + Brunhilda 释放器（伪装 `McAfee Security` `com.wsandroid.suite`，SHA-256：`edef007f1ca60fdf75a7d5c5ffe09f1fc3fb560153633ec18c5ddb46cc75ea21`、`89625cf2caed9028b41121c4589d9e35fa7981a2381aa293d4979b36cf5c8ff2`）、Xenomorph（伪装 Chrome，SHA-256：`e2646afca109162f66b117ca8a7feed0272ab6d8822132dafd2d54d7553cbfde`）、Hydra（`70b9e0094ccb6a3e47bcb6fe66946dea4c233b5a6e9d7c5de29bfd852666a235`）、Mandrake（Google Play `AirFS` 等 5 款潜伏应用）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **Vultur 电话+短信连环引流**：先发虚假大额银行扣款告警短信诱导受害人回拨电话，假客服再发第二条短信引导安装篡改版 `McAfee Security`；<br>• **Mandrake 商店潜伏**：伪装成文件共享工具 `AirFS` 直接上架 Google Play 潜伏长达两年（超 3 万次下载）。 | **【异常交易恐吓 / 杀毒防护伪装】**<br>谎称账户存在未授权交易，要求安装指定安全防护软件完成环境清理。 |
| **2. 诱导进入/下载** | Mandrake 与 Vultur 利用三阶段原生库（OLLVM 混淆 `.so`）解密与 **Session-based 包安装器**配合伪造 Google Play 通知释放核心木马，绕过 Android 13+ 受限设置对无障碍服务的限制。 | — |
| **3. 端内强迫交互** | • **伪装官方 TalkBack 无障碍组件**：Vultur 将无障碍服务名称伪装成官方 `Android Accessibility Suite` 并弹窗恐吓系统不安全，强迫开启无障碍；<br>• **厂商定制防杀与阻断**：Xenomorph 针对三星 One UI 与小米 MIUI 定制自动化脚本关闭省电策略、禁用 Play Protect 并开启 `antisleep` 常亮保活；当受害者试图打开特定安全或设置应用时，Vultur 自动模拟返回键并弹出不可用提示。 | **【安全防护恐吓 / 应用阻断话术】**<br>「Your system not safe, service McAfee Master Protection turned off. For using full device protection turn it on.」<br>阻断目标应用时显示：「Temporarily Unavailable」 |
| **4. 盗刷/收割** | Vultur 通过 AlphaVNC + ngrok 录屏流与 FCM 远控手势直接操作网银；Xenomorph 与 Mandrake 窃取 Google Authenticator 动态口令、会话 Cookie 及银行覆盖层凭据完成自动转账（ATS）。 | — |


### 汇聚信源与样本
* [NCC Group / Fox-IT: Android Malware Vultur Expands Its Wingspan (2024-03-28)](https://www.nccgroup.com/research/android-malware-vultur-expands-its-wingspan/)
* [ThreatFabric: Xenomorph Malware Strikes Again — Over 30+ US Banks Targeted (2023-09-25)](https://www.threatfabric.com/blogs/xenomorph)
* [Kaspersky Securelist: New Mandrake Android Spyware Version Discovered on Google Play (2024-07-29)](https://securelist.com/mandrake-apps-return-to-google-play/113147/)
* [Cyble: Fake Document Manager App Downloading Hydra Banking Trojan (2022-06-13)](https://cyble.com/blog/hydra-android-malware-distributed-via-play-store/)
