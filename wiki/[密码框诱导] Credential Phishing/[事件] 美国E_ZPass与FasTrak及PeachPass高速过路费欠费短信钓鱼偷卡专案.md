# [事件] 美国 E-ZPass、FasTrak 与 Peach Pass 高速过路费欠费短信（Smishing）钓鱼偷卡专案

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2025 · 美国东西海岸多州（FBI IC3 预警超 2,000 起跨州投诉，2025 年 3 月不到两周仅佐治亚州 Peach Pass 举报即暴增 1,573 起）
* **涉事软件与样本**：冒充 `E-ZPass`、`FasTrak`、`I-PASS`、`Peach Pass` 等州立收费机构的大规模 Smishing 短信与高仿过路费补缴网页

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 面向全美车主大规模群发假冒当地高速电子收费机构的欠费短信，谎称仅拖欠几美元小额过路费、不立即补缴将面临高额滞纳金或吊销驾照。 | **【小额欠费与滞纳金/吊销驾照催缴】**<br>（FBI IC3 与 FTC 通报未列出单案逐字短信原文） |
| **2. 诱导进入/下载** | 引导点击与官方极其相似的钓鱼域名进入克隆收费机构账单页。 | — |
| **3. 端内强迫交互** | 以“补缴 `$4–$12` 小额过路费”为低心理门槛，诱导输入完整姓名、家庭住址、信用卡号、有效期、CVV2 及银行一次性验证码（OTP）。 | — |
| **4. 盗刷/收割** | 后台实时盗取卡密并批量转卖或直接异地绑定移动钱包消费盗刷。 | — |

### 汇聚信源与样本
* [FBI IC3 Public Service Announcement I-041224-PSA: Smishing Scam Regarding Road Toll Collection Services (2024-04-12)](https://www.ic3.gov/PSA/2024/PSA240412)
* [FTC Consumer Alert: Got a Text About Unpaid Tolls? It's Probably a Scam (2025-01)](https://consumer.ftc.gov/consumer-alerts/2025/01/got-text-about-unpaid-tolls-its-probably-scam)
* [FBI Atlanta Field Office: Warning on Surge of Peach Pass Toll Smishing Scams (2025-03)](https://www.fbi.gov/contact-us/field-offices/atlanta/news/fbi-atlanta-warns-of-smishing-scam-regarding-peach-pass)
