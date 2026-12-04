# [事件] Pikabot 商业邮件线程劫持加密 ZIP 与反射注入 ctfmon.exe 勒索前置链

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024 年 2–5 月（2024 年 5 月遭 Operation Endgame 端掉基础设施）· 全球企业办公邮箱
* **涉事软件与样本**：`Pikabot`（TA577 / Hive0118 分发，含正文解压密码的 PDF/ZIP 混淆 `.js`，反射注入合法系统进程 `ctfmon.exe`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 利用失陷商业邮箱劫持真实往来邮件线程，在原有对话中直接回复附带恶意下载链接或带解压密码的 ZIP 压缩包。 | **【商业邮件原线程回复伪装】**<br>（Elastic 与 Zscaler 报告未公开逐字邮件正文） |
| **2. 诱导进入/下载** | 受害者因信任真实邮件上下文而手动输密解压，并双击内嵌的混淆 JavaScript 触发二阶段加载器下载。 | — |
| **3. 端内强迫交互** | 加载器通过反调试检查后，解密并将 `Pikabot` 核心模块反射注入 `ctfmon.exe` 等合法 Windows 进程隐匿运行。 | — |
| **4. 盗刷/收割** | 经 RC4 加密 HTTP 上报主机指纹并接收指令下发 `Cobalt Strike` 或 `Black Basta` 勒索软件。 | — |

### 汇聚信源与样本
* [Zscaler ThreatLabz: D-Evolution of Pikabot Modular Loader (2024-02-12)](https://www.zscaler.com/blogs/security-research/d-evolution-pikabot)
* [Elastic Security Labs: PIKABOT, I Choose You! (2024-02-23)](https://www.elastic.co/security-labs/threat-command/pikabot-i-choose-you)
