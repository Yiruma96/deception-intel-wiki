# [事件] DarkGate 经 Microsoft Teams 外部语音私聊与 Excel 启用编辑 AutoIt 远控链

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2025 · 北美为主，扩散至欧洲、亚洲与中东企业终端
* **涉事软件与样本**：`DarkGate`（`TeamsPhisher`、滥用 `AnyDesk` / `Microsoft Remote Support`、合法 `Autoit3.exe` + 恶意 `.a3x`、VBS SHA-256 `e3685bae93303d1fd375f01f300f05a5afd0e50accc75d87ffad6ba5bfcd4975`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 利用失陷企业账号通过 **Microsoft Teams 外部私聊/语音通话**冒充客户或 IT 支持，或群发伪装薪酬/发票的 `.xlsx`/PDF 附件。 | **【Excel 诱饵引导启用编辑】**<br>「Enable Editing」 |
| **2. 诱导进入/下载** | 语音通话中诱骗安装 `AnyDesk` 交出控制权，或在 Excel 中诱导点击「Enable Editing」触发外部 SMB/WebDAV 下载恶意脚本。 | — |
| **3. 端内强迫交互** | 借 `curl` 释放合法 `Autoit3.exe` 加载编译态恶意 `.a3x` 脚本，在内存中无文件解密启动 `DarkGate` 并写注册表持久化。 | — |
| **4. 盗刷/收割** | 窃取浏览器企业凭据、执行内网侦察并作为跳板投放后续勒索载荷。 | — |

### 汇聚信源与样本
* [Palo Alto Unit 42: DarkGate Excel Lure to Public Samba Infection Chain (2024-07-10)](https://unit42.paloaltonetworks.com/ja/darkgate-malware-uses-excel-files/)
* [Trend Micro: Vishing via Microsoft Teams Facilitates DarkGate Intrusion (2024-12-13)](https://www.trendmicro.com/en/research/24/l/darkgate-malware.html)
* [Microsoft Security Blog: Disrupting Threats Targeting Microsoft Teams (2025-10-07)](https://www.microsoft.com/en-us/security/blog/2025/10/07/disrupting-threats-targeting-microsoft-teams/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_QuasarRAT_202610_SpanishPaymentProof_WorkbookOpen_XLSM_f0699a95|Windows 2026-10 QuasarRAT 西语付款凭证宏表格 Comprobante.de.Pago.xlsm（Workbook_Open + ADODB/XMLHTTP 实样）]]（`f0699a95fc39`，`Windows`，永久落盘验证）
