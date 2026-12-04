# [事件] Konfety 畸形 ZIP 与 250+ 款 Google Play 同名 Evil Twin 隐蔽广告欺诈集群

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2025 · 欧盟地区移动设备（启用严格地理围栏，非欧盟流量重定向至 `google.com`）
* **涉事软件与样本**：`Konfety`（在 Google Play 布局 250+ 正常诱饵双生应用并在第三方分发同包名畸形 ZIP APK、滥用 `CaramelAds` SDK、C2 `push.razkondronging.com`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过恶意广告引导欧盟用户从非官方渠道侧载与 Google Play 合法应用**完全同包名**的畸形 ZIP 恶意 APK（伪造加密标志与 BZIP 压缩头对抗分析）。 | **【伪造用户协议与广告跳转页】**<br>（Zimperium 正文以截图呈现，未转写逐字文本） |
| **2. 诱导进入/下载** | 首次启动弹出伪造《用户协议（User Agreement）》，用户点击同意后瞬间**隐藏桌面图标并抹除应用名称**。 | — |
| **3. 端内强迫交互** | 运行时解密加载隐藏的二次 DEX 并激活 `CaramelAds` 服务，不断拉起系统浏览器访问跳转链诱导开启垃圾推送通知或二次侧载其他恶意软件。 | — |
| **4. 盗刷/收割** | 冒用 Google Play 合法“双生应用”包名身份伪造海量高单价广告竞价流量变现。 | — |

### 汇聚信源与样本
* [HUMAN Security: Konfety Ad Fraud Operation Wielding Novel 'Evil Twin' Evasion Method (2024-07-16)](https://www.humansecurity.com/newsroom/human-discovers-konfety-ad-fraud-operation-wielding-novel-evil-twin-evasion-method/)
* [Zimperium zLabs: Konfety Returns — Malformed ZIP Evasion Techniques (2025-07-15)](https://zimperium.com/blog/konfety-returns-classic-mobile-threat-with-new-evasion-techniques)
