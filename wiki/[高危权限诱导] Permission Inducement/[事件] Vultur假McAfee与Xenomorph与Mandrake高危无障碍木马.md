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







### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 静态逆向提取的高危权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `Hydra` / `com.ombththz.ufqsuqx` | `d300e348a236c6fc...` | 高危权限: `CALL_PHONE`, `FOREGROUND_SERVICE`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS` | [查看完整逆向](./samples/%5Bsample%5D%20Hydra_com.ombththz.ufqsuqx_d300e348.md) |
| `Hydra` / `com.pkuanumwk.vxoygooio` | `810926f89430144f...` | 高危权限: `CALL_PHONE`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `READ_CONTACTS`, `READ_SMS` | [查看完整逆向](./samples/%5Bsample%5D%20Hydra_com.pkuanumwk.vxoygooio_810926f8.md) |
| `Hydra` / `kind.collect.action` | `003d2fd8ef8fc9d4...` | 高危权限: `CALL_PHONE`, `READ_SMS`, `RECEIVE_SMS`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `REQUEST_INSTALL_PACKAGES` | [查看完整逆向](./samples/%5Bsample%5D%20Hydra_kind.collect.action_003d2fd8.md) |
| `SharkBot` / `com.ltdevelopergroups.litecleaner.m` | `72512e7de8099e66...` | 高危权限: `CAMERA`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `REQUEST_INSTALL_PACKAGES`, `SYSTEM_ALERT_WINDOW` | [查看完整逆向](./samples/%5Bsample%5D%20SharkBot_com.ltdevelopergroups.litecleaner.m_72512e7d.md) |
| `SharkBot` / `com.ltdevelopergroups.litecleaner.m` | `fa7947933a3561b7...` | 高危权限: `CAMERA`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `REQUEST_INSTALL_PACKAGES`, `SYSTEM_ALERT_WINDOW` | [查看完整逆向](./samples/%5Bsample%5D%20SharkBot_com.ltdevelopergroups.litecleaner.m_fa794793.md) |
| `SharkBot` / `com.pagnotto28.sellsourcecode.alpha` | `71c78101f7792fe8...` | 高危权限: `CAMERA`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `REQUEST_INSTALL_PACKAGES`, `SYSTEM_ALERT_WINDOW` | [查看完整逆向](./samples/%5Bsample%5D%20SharkBot_com.pagnotto28.sellsourcecode.alpha_71c78101.md) |
| `SharkBot` / `com.sidalistudio.developer.app` | `6f1eb9c21b026eec...` | 高危权限: `CAMERA`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `REQUEST_INSTALL_PACKAGES`, `SYSTEM_ALERT_WINDOW` | [查看完整逆向](./samples/%5Bsample%5D%20SharkBot_com.sidalistudio.developer.app_6f1eb9c2.md) |
| `Vultur` / `com.appsmastersafey` | `f4d7e9ec4eda034c...` | 高危权限: `FOREGROUND_SERVICE`, `RECORD_AUDIO`, `SYSTEM_ALERT_WINDOW` | [查看完整逆向](./samples/%5Bsample%5D%20Vultur_com.appsmastersafey_f4d7e9ec.md) |
| `Vultur` / `com.newpack.test1.baltex` | `ef04b246dc6c3ba6...` | 高危权限: `QUERY_ALL_PACKAGES`, `REQUEST_INSTALL_PACKAGES` | [查看完整逆向](./samples/%5Bsample%5D%20Vultur_com.newpack.test1.baltex_ef04b246.md) |
| `Vultur` / `com.wsandroid.suite` | `14f8c7b4b5cca8e0...` | 高危权限: `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `REQUEST_INSTALL_PACKAGES` | [查看完整逆向](./samples/%5Bsample%5D%20Vultur_com.wsandroid.suite_14f8c7b4.md) |
| `Vultur` / `com.wsandroid.suite` | `26f9e19c2a82d2ed...` | 高危权限: `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `REQUEST_INSTALL_PACKAGES` | [查看完整逆向](./samples/%5Bsample%5D%20Vultur_com.wsandroid.suite_26f9e19c.md) |

### 汇聚信源与样本
* [NCC Group / Fox-IT: Android Malware Vultur Expands Its Wingspan (2024-03-28)](https://www.nccgroup.com/research/android-malware-vultur-expands-its-wingspan/)
* [ThreatFabric: Xenomorph Malware Strikes Again — Over 30+ US Banks Targeted (2023-09-25)](https://www.threatfabric.com/blogs/xenomorph)
* [Kaspersky Securelist: New Mandrake Android Spyware Version Discovered on Google Play (2024-07-29)](https://securelist.com/mandrake-apps-return-to-google-play/113147/)
* [Cyble: Fake Document Manager App Downloading Hydra Banking Trojan (2022-06-13)](https://cyble.com/blog/hydra-android-malware-distributed-via-play-store/)
