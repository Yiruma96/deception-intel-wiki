# [事件] StealC v2 经 Amadey 与假税务 ClickFix 窃密及微软 DCU 查封

* **攻击类型**：ClickFix命令诱导
* **活跃时间与地区**：2024–2026 · 全球与北美财会企业终端（2026 年 6 月 24 日微软 DCU 联合查封 `StealC` 与 `Amadey` 核心域名）
* **涉事软件与样本**：`StealC v2`、前置加载器 `Amadey` / `MonsterV2` / `SmartApeSG`（`.exe` / `.msi` / `.ps1` 多形态投递）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 借仿冒税务/政府通知（如 IRS、SBA）邮件、被篡改网站脚本或假软件广告引流至 ClickFix 落地页。 | **【仿冒 IRS 税务通知 ClickFix 页】**<br>（Proofpoint 以截图展示，未逐字转写） |
| **2. 诱导进入/下载** | 诱骗用户复制执行伪装修复指令或运行假安装包，触发 `Amadey` / `MonsterV2` 加载器。 | — |
| **3. 端内强迫交互** | 加载器建立持久化并在终端释放或内存注入 `StealC v2` 核心模块，避开静态文件落地检测。 | — |
| **4. 盗刷/收割** | 提取浏览器登录凭据、Cookie、表单历史与截屏数据，经加密 JSON 协议回传并流入初始访问代理（IAB）黑市。 | — |

### 汇聚信源与样本
* [Microsoft Security Blog: StealC and Amadey — Breaking Down Infostealers & Disruption (2026-06-24)](https://www.microsoft.com/en-us/security/blog/2026/06/24/stealc-and-amadey-breaking-down-infostealers-and-the-cybercrime-services-that-deliver-them/)
* [Zscaler ThreatLabz: I StealC You — Tracking Rapid Changes to StealC](https://www.zscaler.com/jp/blogs/security-research/i-stealc-you-tracking-rapid-changes-stealc)
* [Proofpoint: When the Monster Bytes — Tracking TA585 & StealC Arsenal](https://www.proofpoint.com/us/blog/threat-insight/when-monster-bytes-tracking-ta585-and-its-arsenal)
