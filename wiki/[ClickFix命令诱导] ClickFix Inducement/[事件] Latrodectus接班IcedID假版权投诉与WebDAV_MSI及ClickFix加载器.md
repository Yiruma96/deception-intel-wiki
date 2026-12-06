# [事件] Latrodectus 接班 IcedID 假版权投诉、WebDAV MSI 与 ClickFix 桌面加载器

* **攻击类型**：ClickFix命令诱导
* **活跃时间与地区**：2024–2026 · 欧美及全球企业办公终端（TA578 等团伙主力加载器）
* **涉事软件与样本**：`Latrodectus`（加壳伪装 Bitdefender 驱动 `TRUFOS.SYS`、WebDAV 载荷 `gsm.msi` / `cisa.msi`、DLL SHA-256 `71fb25cc4c05ce9dd94614ed781d85a50dccf69042521abc6782d48df85e6de9`、`aee22a35cbdac3f16c3ed742c0b1bfe9739a13469cf43b36fb2c63565111028c`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过企业官网联系表单发送个性化版权侵权投诉、假发票云盘链接或 ClickFix HTML 附件。 | **【个性化版权侵权与 ClickFix 弹窗】**<br>（Proofpoint 以截图展示，正文未转写逐字原话） |
| **2. 诱导进入/下载** | 诱使用户点击落地页下载托管在 Firebase 的 JS 脚本，或通过 ClickFix 假修复框诱导粘贴执行剪贴板命令。 | — |
| **3. 端内强迫交互** | 调用 `msiexec` 从远程 WebDAV 拉取运行恶意 MSI 释放 `Latrodectus` DLL，过反沙箱检测后写入计划任务持久化。 | — |
| **4. 盗刷/收割** | 收集企业主机与域信息并作为初始访问跳板下发 `Lumma` / `Rhadamanthys` 窃密木马或 `Cobalt Strike` 勒索框架。 | — |

### 汇聚信源与样本
* [Proofpoint & Team Cymru: Latrodectus — This Spider Bytes Like Ice (2024-04-04)](https://www.proofpoint.com/us/blog/threat-insight/latrodectus-spider-bytes-ice)
* [Elastic Security Labs: Spring Cleaning with LATRODECTUS — Replacement for IcedID (2024-05-15)](https://www.elastic.co/security-labs/threat-command/spring-cleaning-with-latrodectus)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] ClickFix_202612_FakeCaptcha_SkinFrame_ExchangeActiveSync_WiX_MSI_12fe6129|ClickFix 2026-12 FakeCaptcha / SkinFrame 伪装 Exchange ActiveSync Invoker 3.42MB WiX MSI 实样]]（`12fe61296e87`，`Windows`，永久落盘验证）
