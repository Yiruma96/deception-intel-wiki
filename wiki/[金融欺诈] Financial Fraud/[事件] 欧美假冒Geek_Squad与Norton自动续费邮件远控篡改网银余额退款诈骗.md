# [事件] 欧美假冒 Geek Squad / Norton 自动续费 $399–$449 邮件远控篡改网银余额退款诈骗

* **攻击类型**：金融欺诈
* **活跃时间与地区**：2024–2026 · 美国与欧美（FBI IC3 统计 2025 年技术/客服退款类诈骗损失激增至 **21.35 亿美元**）
* **涉事软件与样本**：批量仿冒 `Geek Squad` / `Norton` / `McAfee` 自动续费发票邮件（Callback Phishing）、远程控制软件（`AnyDesk` / `TeamViewer`）及浏览器开发者工具（篡改网银 HTML 余额）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 群发伪造 `Geek Squad`、`Norton` 或 `McAfee` 自动续费扣款发票邮件，恐吓 24–48 小时内扣款 `$399.99–$449.99`，诱使受害人主动回拨邮件内虚假热线。 | **【高额自动续费发票恐吓原文】**<br>「Your 2-year Geek Squad protection plan has been renewed for $449.99. The amount will appear on your statement within 48 hours. To cancel and receive a full refund, call our billing desk at the number below.」 |
| **2. 诱导进入/下载** | 假“退款专员”接通后声称需远程协助填写官方退款单，诱骗受害人安装 `AnyDesk` / `TeamViewer` 交出电脑控制权。 | — |
| **3. 端内强迫交互** | 要求受害人登录网上银行“核对退款到账”；骗子趁机黑屏将受害人自有储蓄账户资金转入支票账户，或直接用浏览器 F12 篡改网页前端余额数字，伪造“误多退了一个 0（多退数千美元）”的假象，随即哭诉“将被解雇”情绪施压。 | — |
| **4. 盗刷/收割** | 迫使受害人通过购买大额礼品卡报卡密、银行电汇或现金快递“退还所谓超额退款”，损失真实存款。 | — |

### 汇聚信源与样本
* [FTC Consumer Advice: How to Recognize a Fake Geek Squad Renewal Scam](https://consumer.ftc.gov/consumer-alerts/2022/10/how-recognize-fake-geek-squad-renewal-scam)
* [FBI IC3 2025 Annual Internet Crime Report — $2.13B Tech/Customer Support Losses (2026 PDF)](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf)
* [Hook Security: Fake Antivirus Renewal Callback Phishing Analysis (2026-11)](https://www.hooksecurity.co/blog/fake-antivirus-renewal-email)
