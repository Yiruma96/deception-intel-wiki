# [事件] 欧美假冒银行反欺诈部门 Vishing 诱导经 Zelle / Revolut / Faster Payments 转入 Safe Account 诈骗

* **攻击类型**：金融欺诈
* **活跃时间与地区**：2024–2026 · 英国（2025 年 APP 授权推送支付欺诈损失达 **£5.764 亿**）与美国（纽约总检察长 2025 年起诉 Zelle 涉案欺诈超 **10 亿美元**）
* **涉事软件与样本**：银行可疑交易验证短信（Smishing）+ 改号语音电话（Vishing）、手机银行 App、英国 `Faster Payments`、`Revolut` 与美国 `Zelle` 不可逆即时转账通道

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 先群发假冒银行可疑交易提醒短信要求回复 `YES` 或 `NO`，随即使用与银行官方一致的改号号码拨打 Vishing 电话。 | **【可疑交易验证与安全账户转移术语】**<br>短信诱导回复「YES」/「NO」验证大额交易；电话指令将资金转入「safe account」避险。 |
| **2. 诱导进入/下载** | 冒充银行反欺诈部门或警方，谎称账户正遭内部员工或黑客盗刷，严令全程保密且绝不可挂断通话。 | — |
| **3. 端内强迫交互** | 指挥受害人登录自己的手机银行，利用英国 `Faster Payments` 或美国 `Zelle` **亲手发起授权转账（APP Fraud）**将全部存款转入所谓银行代设的「安全账户」（或先转入新开的 `Revolut` 账户再交出卡片与验证码）。 | — |
| **4. 盗刷/收割** | 因系受害人本人点击授权，直接绕过银行未授权盗刷风控，资金几分钟内经钱骡洗空且常遭银行拒赔。 | — |

### 汇聚信源与样本
* [FTC Data Spotlight: Top Text Scams of 2024 — Fake Bank Fraud Alerts (2025-04-14)](https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2025/04/top-text-scams-2024)
* [New York Attorney General: Lawsuit Against Zelle Operator Over $1B+ Induced Fraud (2025-08-13)](https://ag.ny.gov/press-release/2025/attorney-general-james-sues-company-behind-zelle-enabling-widespread-fraud)
* [UK Financial Ombudsman Service Decision DRN-5215978: Revolut Safe Account Impersonation Case (PDF)](https://www.financial-ombudsman.org.uk/decision/DRN-5215978.pdf)
* [UK Finance: 2026 Annual Fraud Report — £576.4M APP Fraud Losses (2026)](https://www.ukfinance.org.uk/news-and-insight/press-release/fraud-report-2026-press-release)
