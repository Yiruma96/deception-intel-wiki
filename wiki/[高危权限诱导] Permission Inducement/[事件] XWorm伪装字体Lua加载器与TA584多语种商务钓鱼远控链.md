# [事件] XWorm 伪装字体 Lua 加载器与 TA584 多语种商务钓鱼远控链

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 英国、德国、美国、澳大利亚及全球企业（TA584 持续活跃至 2026 年 3 月 Lua 加载器波次）
* **涉事软件与样本**：`XWorm`（v5+ 模块化远控、`P0WER` 配置、伪装 `.ttf` 字体 Lua 加载器与 `xwrm3.1.vbs`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 针对英、德、美等目标企业以本地母语发送招聘、发票付款、税务或商务合作钓鱼邮件制造紧迫感。 | **【多语种本地化发票与招聘商务诱饵】**<br>（一手报告以脱敏截图呈现，未逐字转写） |
| **2. 诱导进入/下载** | 诱骗用户打开加密压缩包内脚本、TryCloudflare 快捷方式或按 ClickFix 假验证执行剪贴板命令。 | — |
| **3. 端内强迫交互** | 经高度混淆脚本或伪装成 TrueType 字体（`.ttf`）的低检出率 Lua 加载器将 `XWorm` 载荷注入系统合法进程内存运行。 | — |
| **4. 盗刷/收割** | 激活模块化插件执行凭据窃取、远程控制及通过可移动磁盘横向扩散。 | — |

### 汇聚信源与样本
* [Proofpoint: Can't Stop, Won't Stop — TA584 Innovates Initial Access Delivering XWorm (2026)](https://www.proofpoint.com/us/blog/threat-insight/cant-stop-wont-stop-ta584-innovates-initial-access)
* [FortiGuard Labs: The TTF Trap — A Global Campaign of a Low-Detection Lua Loader (2026-03)](https://www.fortinet.com/blog/threat-research/the-ttf-trap-a-global-campaign-of-a-low-detection-lua-loader)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] WinVBS_XWorm_2026Dec_PurchaseOrderXlsVBS_384077a9|[sample] WinVBS_XWorm_2026Dec_PurchaseOrderXlsVBS_384077a9（2026-12-05 XWorm外贸采购单双扩展名Purchase order and company details_0303_xls.vbs：混淆VBScript与提权加载远控）]]（`sha256:384077a90363` · 本地实样已落盘）
- [[samples/[sample] WinLNK_XWorm_2026Nov_ScancopyPOLNK_d4970278|[sample] WinLNK_XWorm_2026Nov_ScancopyPOLNK_d4970278（2026-11-11 XWorm假扫描件采购单OrderPO_LG7658.lnk：描述伪装Scancopy_pdf+最小化cmd/certutil）]]（`sha256:d497027812a5` · 本地实样已落盘）
