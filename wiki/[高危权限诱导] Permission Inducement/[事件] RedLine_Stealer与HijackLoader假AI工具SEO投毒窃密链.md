# [事件] RedLine Stealer 与 HijackLoader 假 AI 工具 SEO 投毒窃密链

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2025 · 全球多地（2024 年 10 月遭 Operation Magnus 查封，旧版构建体仍在 ClickFix 集群残余流通）
* **涉事软件与样本**：`RedLine Stealer`、多阶段隐写加载器 `HijackLoader`

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过 SEO 投毒、假 AI 深度伪造工具站或游戏外挂下载页，以免费试用与免费下载话术吸引用户点击。 | **【免费试用与破解下载诱饵】**<br>「free downloads」「free trials」 |
| **2. 诱导进入/下载** | 诱使用户主动下载运行伪装安装包或二次加载器 `HijackLoader`，绕过浏览器下载警告与 SmartScreen 拦截。 | — |
| **3. 端内强迫交互** | 在终端内存中解密释放 `RedLine` 核心模块并采集主机指纹、地区及已安装软件清单。 | — |
| **4. 盗刷/收割** | 批量窃取浏览器保存密码、自动填充表单、会话 Cookie 与加密货币钱包数据回传 C2。 | — |

### 汇聚信源与样本
* [ESET Research: Life on a Crooked RedLine — Analyzing the Infamous Infostealer's Backend](https://www.eset.com/blog/en/research/life-crooked-redline-analyzing-infamous-infostealers-backend/)
* [Zscaler ThreatLabz: HijackLoader Updates Delivering RedLine & Raccoon](https://www.zscaler.com/jp/blogs/security-research/hijackloader-updates)
