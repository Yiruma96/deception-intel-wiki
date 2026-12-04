# [事件] Remcos RAT 外贸采购单与船运文档位图隐写无文件远控链

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 土耳其金融业、亚洲物流与越南船运企业（Unit 42 追踪 250+ 定向邮件）
* **涉事软件与样本**：`Remcos RAT`（仿冒 RFQ 询价单/PO 采购订单 `.exe` 与利用远程模板拉取 `w.doc` 的船运更新 Word 文档）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 以目标地区母语伪造外贸询价单（RFQ）、采购订单（PO）或船运更新通知邮件精准投递财务与外贸跟单员。 | **【外贸采购单与船运通知诱饵】**<br>（一手报告以截图呈现，未逐字转写） |
| **2. 诱导进入/下载** | 诱骗受害者直接双击伪装日期命名的可执行附件，或打开含远程模板的 Word 文档触发旧版公式编辑器漏洞。 | — |
| **3. 端内强迫交互** | 从位图资源（Bitmap Resources）隐写数据或内存脚本中解密提取多阶段加载器，无文件注入系统进程建立持久化。 | — |
| **4. 盗刷/收割** | 开启 `Remcos` 远控持续记录键盘输入、截屏与窃取外贸邮箱凭据，常进一步演化为对公收款账号篡改（BEC）诈骗。 | — |

### 汇聚信源与样本
* [Palo Alto Unit 42: Stealthy .NET Malware — Hiding Remcos Payloads as Bitmap Resources](https://unit42.paloaltonetworks.com/malicious-payloads-as-bitmap-resources-hide-net-malware/)
* [FortiGuard Labs: New Remcos Campaign Distributed Through Fake Shipping Document (2026-01)](https://www.fortinet.com/blog/threat-research/new-remcos-campaign-distributed-through-fake-shipping-document)
