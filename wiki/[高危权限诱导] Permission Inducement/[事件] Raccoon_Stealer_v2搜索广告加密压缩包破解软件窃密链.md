# [事件] Raccoon Stealer v2 搜索广告加密压缩包破解软件窃密链

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2025 · 全球个人终端与企业 BYOD 云账户环境（核心运维者 2024 年 12 月获刑 5 年）
* **涉事软件与样本**：`Raccoon Stealer v2`（`RECORDSTEALER`，命名模式 `filename_password.zip` 与 `HijackLoader` 投递链）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过搜索引擎恶意广告（Malvertising）与 SEO 投毒站点冒充热门付费软件破解版。 | **【带解压密码的破解软件站】**<br>（一手报告未逐字列出广告文案） |
| **2. 诱导进入/下载** | 诱导用户下载加密压缩包并**按页面提供的密码手动输入解压**，以此彻底绕过邮件网关、浏览器与杀毒软件的静态查杀。 | — |
| **3. 端内强迫交互** | 伪装程序运行后动态拉取缺失运行库，采集主机硬件配置与区域信息并扫描全部浏览器配置文件。 | — |
| **4. 盗刷/收割** | 提取浏览器凭据、云身份会话 Cookie、信用卡与加密钱包文件回传 C2。 | — |

### 汇聚信源与样本
* [Google SecOps Community: Finding Malware — Unveiling RECORDSTEALER (Raccoon v2)](https://security.googlecloudcommunity.com/community-blog-42/finding-malware-unveiling-recordstealer-with-google-security-operations-3901)
* [Recorded Future: 2025 Year in Review — Malicious Infrastructure Report (PDF)](https://assets.recordedfuture.com/insikt-report-pdfs/2026/cta-2026-0319.pdf)
