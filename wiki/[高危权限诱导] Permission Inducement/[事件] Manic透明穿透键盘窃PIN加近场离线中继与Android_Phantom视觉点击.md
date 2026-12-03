# [事件] Manic 透明穿透键盘窃 PIN 加近场离线中继与 Android.Phantom 视觉点击木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2026 · 乌克兰、俄罗斯、欧洲及中国供应链游戏渠道（Android）
* **涉事软件与样本**：Manic（监控 169 个银行/政务/加密钱包/军事通讯包名，支持最多 4 跳设备离线中继）、Android.Phantom.2.origin（Dr.Web 披露经小米应用商店 `GetApps` 篡改游戏更新分发：`Creation Magic World`、`Theft Auto Mafia` 等，C2 `dllpgd[.]click` / `playstations[.]click`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **Manic**：通过恶意包装壳（Wrapper APK）、盗版网站与社交私信链接传播；<br>• **Android.Phantom**：先在官方应用商店（如小米 GetApps）上架纯净版热门休闲游戏积累数万下载，随后通过版本更新静默植入木马模块。 | — |
| **2. 诱导进入/下载** | Manic 采用内存动态加载 DEX 对抗静态查杀，安装后诱导授予系统「无障碍服务」与「通知读取」权限。 | — |
| **3. 端内强迫交互与无感窃密** | • **无假界面的透明穿透层窃取 PIN（Manic）**：彻底摒弃容易露馅的假银行登录页——当检测到目标银行/钱包弹出真实数字密码键盘时，Manic 在真键盘上方叠加一层**完全透明的触控拦截层**，记录用户点击坐标对应的数字后，立即通过无障碍服务将点击事件原样透传给底层真银行 App，真 App 正常响应毫无违和感；<br>• **虚拟屏幕 + 端侧 TensorFlowJS 视觉自动点击（Android.Phantom）**：创建隐藏 WebView 与虚拟屏幕截屏，在端侧加载 TensorFlowJS 机器学习模型识别画面控件并自动点击。 | — |
| **4. 断网对抗与收割** | **最多 4 跳近场离线中继外传（Manic）**：即使受害者察觉异常立即断开手机 Wi-Fi 与蜂窝数据网络，Manic 仍会扫描附近其他受感染手机，将加密窃取的锁屏 PIN、助记词与 2FA 验证码通过近场点对点接力（默认最多跳接 **4 台**设备），借由联网的邻近手机回传攻击者服务器。 | — |

### 汇聚信源与样本
* [Kaspersky Blog: No Internet? The Manic Trojan Can Still Steal Your Data (2026-08-31)](https://www.kaspersky.com/blog/manic-android-trojan/56323/)
* [eSecurity Planet（援引 ThreatFabric）：Manic 透明键盘穿透窃取 PIN 与近场设备离线中继解析 (2026-11-30)](https://www.esecurityplanet.com/ja/threats/news-manic-android-malware-device-relay-data-theft-ja/)
* [安全内参：新型安卓恶意软件（Manic）可借附近中毒手机偷偷外传数据 (2026-08-20)](https://www.secrss.com/articles/93263)
* [Dr.Web: Android.Phantom Trojans Use TensorFlowJS Machine Learning and Virtual Screens (2026-01-21)](https://news.drweb.com/show/?i=15110)
