# [事件] Lumma Stealer 假破解软件与 Fake CAPTCHA 大面积窃密集群

* **攻击类型**：ClickFix命令诱导
* **活跃时间与地区**：2024–2025 · 全球北美、欧洲与亚太（2025 年 3–5 月感染超 394,000 台主机，微软 DCU 查封约 2,300 个核心域名）
* **涉事软件与样本**：`Lumma Stealer`（`PartyContinued.exe` `2bc23b53bb76e59d84b0175e8cba68695a21ed74be9327f0b6ba37edc2daaeef`、`Boat.pst` `06efe89da25a627493ef383f1be58c95c3c89a20ebb4af4696d82e729c75d1a7`、GitHub/Bitbucket 托管 `forum.exe` / `NativeX.exe`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 借助免费影视流媒体、假破解软件、仿冒 Booking.com 酒店邮件或 GitHub 漏洞通知引流至伪造验证落地页。 | **【假人机验证诱导按钮原文】**<br>「I'm not a robot」「Alternate verification」 |
| **2. 诱导进入/下载** | 落地页弹出高仿 CAPTCHA 或报错框，用户点击验证按钮即静默将恶意命令写入系统剪贴板。 | — |
| **3. 端内强迫交互** | 诱导用户主动按下 `Win+R` 唤起系统「运行」窗口粘贴并回车执行剪贴板指令，直接绕过浏览器下载拦截拉取多阶段脚本与内存载荷。 | — |
| **4. 盗刷/收割** | 批量收割 Chromium/Mozilla 浏览器保存密码、会话 Cookie 与加密货币钱包扩展数据回传 C2。 | — |

### 汇聚信源与样本
* [Microsoft Security Blog: Lumma Stealer — Breaking Down Delivery Techniques & 394,000+ Infections (2025-05-21)](https://www.microsoft.com/en-us/security/blog/2025/05/21/lumma-stealer-breaking-down-the-delivery-techniques-and-capabilities-of-a-prolific-infostealer/)
* [Palo Alto Unit 42: Preventing ClickFix Attack Vector Delivering Lumma Stealer](https://unit42.paloaltonetworks.com/ja/preventing-clickfix-attack-vector/)
* [Proofpoint: ClickFix Social Engineering Technique Floods Threat Landscape](https://www.proofpoint.com/jp/blog/threat-insight/security-brief-clickfix-social-engineering-technique-floods-threat-landscape)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] ClickFix_LummaStealer_FakeHCaptcha_AliOSS_Pennicle_HTML_93e3d9f2|ClickFix LummaStealer 假 hCaptcha 人机验证页（三大主流 CAPTCHA 全覆盖 + 阿里云新加坡 OSS 托管载荷实样）]]（`93e3d9f27acf`，`Windows`，永久落盘验证）
