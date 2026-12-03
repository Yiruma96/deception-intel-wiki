# [事件] 流氓系统清理与驱动更新恐吓软件双层收割（Restoro / Reimage / PC Vark）

* **攻击类型**：金融欺诈
* **活跃时间与地区**：2024–2026 · 全球 Windows 桌面端（FTC 联邦诉讼罚没退赔逾 2600 万美元）
* **涉事软件与样本**：`Restoro`（`5d99408fc2f7bc85f2c4bc6dcd762008bfecd5c8dcaaacf9c9bdc2914ddd22b1`）、`Reimage`、`PC Vark` / `Systweak` 旗下 `AdvancedIdentityProtector.exe`（`5ce0f79cbf2c20ae4dc1ce3589bf764b39bb29738419e00b6ab8fb993f91e302`）、`pcoptsetup_site.exe`（`30205ecbe684484e1107e66bcf40c9b72eead41b47d71e34f03d46a8a8f4ca20`）与 `DriverSupport.exe`（`6d9caad5db02819607a6e08cd49ae5f788b0453c0c1d923c9a8a6065fac66286`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 在系统报错检索词或免费工具下载站投放高仿 Windows 原生风格警告弹窗广告，催促用户在 2 分钟内免费扫描修复系统崩溃。 | **【紧迫受损恐吓广告词】**<br>「To avoid more damage.」<br>「Restore & Repair Windows Systems in 2 Mins.」 |
| **2. 诱导进入/下载** | 下载安装轻量级免费扫描器后自动启动全盘检测，即便在刚重装完毕的全新无毒空白测试机上也硬编码报出数百至上千项严重故障（如 `Restoro` 固定报 `552 issues`、`Reimage` 报 `1,244 issues`）。 | **【虚构高危故障分类标签】**<br>固定红色高亮报出「PC Privacy issues」「Crashed Programs」「Broken Registry issues」诱导点击一键修复。 |
| **3. 端内强迫交互** | 点击修复按钮时弹出付费墙拦截，先收取 `$27–$58` 软件许可费；完成首笔支付后并不直接激活修复，而是在端内弹出「电话激活向导」强制诱导用户主动拨打 7×24 小时人工坐席电话完成二次收割导流。 | **【付费后强制电话激活导流】**<br>「Activate your new software by calling 1-888-546-4682 OPEN 24/7 EVERYDAY!」 |
| **4. 盗刷/收割** | 呼叫中心坐席接通后发起远程桌面连接，将系统正常的日志条目夸大为严重木马入侵，二次强推 `$199.99–$499.99` 的高价人工远程维护套餐（并借名义收单商拆单规避信用卡拒付风控）。 | — |

### 汇聚信源与样本
* [FTC Press Release: Tech Support Firms Restoro & Reimage Will Pay $26 Million to Settle FTC Charges (2024-03)](https://www.ftc.gov/news-events/news/press-releases/2024/03/tech-support-firms-will-pay-26-million-settle-ftc-charges-they-deceived-consumers-buying-repair)
* [FTC Federal Complaint: FTC v. Restoro Cyprus Limited & Reimage Cyprus Limited (PDF)](https://www.ftc.gov/system/files/ftc_gov/pdf/1-ComplaintagainstRestoro.pdf)
* [BleepingComputer: FTC will send $25.5 million to victims of tech support scams (2025)](https://www.bleepingcomputer.com/news/security/ftc-will-send-255-million-to-victims-of-tech-support-scams/)
* [BleepingComputer: Paddle settles for $5 million over facilitating PC Vark tech support scams (2025)](https://www.bleepingcomputer.com/news/security/paddle-settles-for-5-million-over-facilitating-tech-support-scams/)
* [Malwarebytes Threat Center: PUP.Optional.Systweak & PUP.Optional.DriverSupport Detections](https://www.malwarebytes.com/blog/detections/pup-optional-systweak)
