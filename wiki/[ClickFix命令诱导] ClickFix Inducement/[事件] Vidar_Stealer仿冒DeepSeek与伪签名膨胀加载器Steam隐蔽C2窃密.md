# [事件] Vidar Stealer 仿冒 DeepSeek 与伪签名膨胀加载器 Steam 隐蔽 C2 窃密

* **攻击类型**：ClickFix命令诱导
* **活跃时间与地区**：2025–2026 · 美国、欧盟个人与中小企业及全球 AI 工具搜索用户
* **涉事软件与样本**：`Vidar Stealer`（SHA-256 `7ed4a256e1d281cb4f194d13ff554fd4fb280dafde0a67a18115ea038ea6c87d`、落地 `MicrosoftUpdate.exe` / `NisSrv.exe`、伪造 `justwatch.com` / `bleacherreport.com` 签名加载器）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过恶意搜索广告或高仿 `DeepSeek` 站点诱骗用户下载加密 `.bin` 破解软件或点击假 CAPTCHA 验证。 | **【伪装热门 AI 与破解软件下载站】**<br>（一手报告未逐字转写诱饵页话术） |
| **2. 诱导进入/下载** | 利用伪造知名品牌代码签名与文件体积膨胀规避云端沙箱扫描，诱导用户放行运行加载器。 | — |
| **3. 端内强迫交互** | 运行后通过公开 **Steam 个人资料页或 Telegram 频道简介**隐蔽解析真实 C2 地址建立持久化，规避传统域名封禁。 | — |
| **4. 盗刷/收割** | 窃取浏览器凭据、Cookie 与加密钱包打包回传，部分波次同步部署 `XMRig` 门罗币挖矿木马。 | — |

### 汇聚信源与样本
* [Zscaler ThreatLabz: DeepSeek Lure Using CAPTCHAs to Spread Vidar Malware (2025-02)](https://www.zscaler.com/jp/blogs/security-research/deepseek-lure-using-captchas-spread-malware)
* [Palo Alto Unit 42: Vidar Stealer Unmasked — Code Signing Abuse, Go Loaders & File Inflation (2026)](https://unit42.paloaltonetworks.com/vidar-stealer-xmrig-miner-campaign-analysis/)
