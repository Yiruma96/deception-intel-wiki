# [事件] Xenomorph v3 全自动 RUM 引擎与窃取 Google Authenticator 2FA 银行木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2023–2024 · 西班牙、葡萄牙、意大利、比利时、加拿大与美国（30+ 美国银行，全球超 400 家金融机构）
* **涉事软件与样本**：`Xenomorph v3`（Zombinder 捆绑器 `CoinCalc` `15e3c87290957590dbaf4522645e92933b8f0187007468045a5bd102c47ea0f4`、伪装 `Play Protect` `com.great.calm` `9ce2ad40f3998860ca1ab21d97ea7346bf9d26ff867fc69c4d005c477c67a899`、伪装 `Chrome` `a610ed6f7e7257d7abd396cc8906d35dccde0bd7a205a90a95b2de52df3efc1f`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过 `Zombinder` 服务将恶意载荷与合法应用（如 `CoinCalc`）捆绑，或通过钓鱼页伪造 `Chrome` / `Play Protect` 紧急升级通知诱导侧载安装。 | **【伪装 Play Protect 与 Chrome 升级包】**<br>（一手报告未披露界面逐字原话） |
| **2. 诱导进入/下载** | 冷启动持续强迫诱导开启无障碍服务，获权后自动调用 `findAllowButton`/`clickAllowButton` 勾选全部高危权限并隐藏驻留。 | — |
| **3. 端内强迫交互** | 不仅对 400+ 银行/钱包注入 WebView 登录覆盖层，还拉起内嵌浏览器诱导登录并调用 `CookieManager.getInstance().getCookie()` 窃取 `sessionid`；最致命的是内置 `execute_rum` 自动化引擎，可自动切到 **Google Authenticator** 实时抓取 2×3 位 MFA 动态验证码。 | — |
| **4. 盗刷/收割** | 结合窃取的 2FA 验证码与余额探测脚本，全自动完成无人值守银行资金转出。 | — |

### 汇聚信源与样本
* [ThreatFabric: Xenomorph v3 — A New Variant with ATS Targeting More Than 400 Institutions](https://www.threatfabric.com/blogs/xenomorph-v3-a-new-variant-with-ats-targeting-more-than-400-institutions)
* [ThreatFabric: Xenomorph Malware Strikes Again — Over 30+ US Banks Now Targeted](https://www.threatfabric.com/blogs/xenomorph)
