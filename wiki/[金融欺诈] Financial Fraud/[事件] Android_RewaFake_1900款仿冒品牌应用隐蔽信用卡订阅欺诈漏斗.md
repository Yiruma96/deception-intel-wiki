# [事件] Android/RewaFake 1,900+ 款仿冒品牌应用隐蔽信用卡订阅欺诈漏斗（Fleeceware）

* **攻击类型**：金融欺诈
* **活跃时间与地区**：2025–2026 · 全球 50 万+ Android 终端（仿冒未上架或高频金融/科技品牌）
* **涉事软件与样本**：`Android/RewaFake` 集群（1,900+ 款应用），典型样本：`com.premkumar.zelleapp5`（`8a943f50417c53fd9d8f522fdb69d76c96ca386c2416a43d20f9181350282bd1`）、`com.paypal.wallawalled11`（`601639168ac739e08fd267e86ba7eae440116e5b295fe01c00098bc2d9845405`）、`huwaei.health1`（`695eca22217b60b6218fbef51bcf660e569f7ce36c1d73a4646494d5489ae352`）、`com.sitaram.robloxgame1`（`4f7b36963518e701276c77c1cad88d16fe64e8025c5223141c9af0eeb954ea63`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 精准利用用户在 Android 商店搜索原生不存在或高频金融/科技品牌的缺口，批量上架高仿名称与图标的应用（如「AppStore: App Downloader」「Zelle Easy Secure Payments」「Siri Voice Assistant Android」「Huawei Health」）。 | **【仿冒知名应用名与大奖问答诱饵】**<br>应用名：「Zelle® Easy Secure Payments」「PayPal – Fast Payments」<br>问答页文案：「Win Mega Jackpot」「50,000 COINS DAILY」「PLAY FOOTBALL QUIZ」「Play Now」 |
| **2. 诱导进入/下载** | 安装包刻意**不申请任何高危权限、不做任何代码混淆**以轻松绕过应用商店静态扫描，下载量动辄突破 1 万至 10 万+。 | — |
| **3. 端内强迫交互** | 冷启动后访问远端配置 `rewadevelopments.online/data/.json` 获取可控漏斗地址，拉起**隐藏浏览器地址栏的 Chrome Custom Tab** 全屏展示伪装有奖问答与全屏弹窗广告；用户点击广告即跳入声称「free」的免费试用页要求绑定信用卡。 | **【伪装免费试用诱导绑定信用卡】**<br>诱导点击进入标称「free」的第三方试用订阅落地页，弱化高额月费条款。 |
| **4. 盗刷/收割** | 受害者一旦填入信用卡完成所谓免费验证，随即被悄然开通每月高达 **$49.99** 的高价循环自动扣费订阅。 | — |

### 汇聚信源与样本
* [McAfee Labs: Android/RewaFake — 1,900+ Impersonation Apps Driving Hidden Credit-Card Subscription Scams (2026-10-07)](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/malicious-apps-google-play-store-adware-campaign/)
