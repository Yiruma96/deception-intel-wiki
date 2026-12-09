# [事件] Remcos RAT 外贸采购单与船运文档位图隐写无文件远控链

* **攻击类型**：高危权限诱导 / 防御规避（Defense Evasion）与无文件远控窃密
* **活跃时间与地区**：2024 年底–2026 年 1 月 · 土耳其金融业、亚洲物流业、越南船运及全球 Windows 企业用户（Unit 42 于 2024 年底至 2025 年初追踪到超过 250 封同源定向垃圾邮件；FortiGuard Labs 于 2026 年 1 月 14 日披露最新船运文档无文件变体）
* **涉事软件与样本**：最终恶意载荷 `Remcos RAT`（含 v7.0.4 Pro，代理名 `RemoteHost`，互斥体 `Rmc-LCCCTQ`），同源位图隐写投放链亦分发 `Agent Tesla` 与 `XLoader`；伪装载体包括篡改自合法 32 位 `.NET` 工具 `Windows Forms OCR` 的 RFQ/PO 采购可执行附件（典型样本 SHA-256：`ac5fc65ae9500c1107cdd72ae9c271ba9981d22c4d0c632d388b0d8a3acb68f4`；Remcos 关联样本：`3b83739da46e20faebecf01337ee9ff4d8f81d61ecbb7e8c9d9e792bb3922b76`、`8146be4a98f762dce23f83619f1951e374708d17573f024f895c8bf8c68c0a75`、`9ed929b60187ca4b514eb6ee8e60b4a0ac11c6d24c0b2945f70da7077b2e8c4b`），以及仿冒越南船运提单草案的 Word 文档 `BL DRAFT ITL13746259.docx`（`7798059D678BCA13EEEEBB44A8DB3588E4AA287701AEDE94B094B18F33B58F84`）、远程模板 `w.doc`（`A35DD25CD31E4A7CCA528DBFFF37B5CDBB4076AAC28B83FD4DA397027402BADD`）、隐写图片 `optimized_MSI.png`（内嵌仿冒 `Microsoft.Win32.TaskScheduler` 的 `.NET` 模块）与无文件 Remcos 载荷（`94CA3BEEB0DFD3F02FE14DE2E6FB0D26E29BEB426AEE911422B08465AFBD2FAA`）；关键 C2 包括 `myhost001.myddns[.]me:9373`、`103.198.26[.]222:9373`、`67.203.7[.]163:3320`、`176.65.144[.]154:3077` 及 `216.9.224.26:51010`（TLS）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：外贸采购单与船运更新邮件精准投递

* **行为序列与强迫交互**：
  1. **案例 A（Unit 42，2024 年底–2025 年初）**：攻击者向土耳其金融业与亚洲物流行业发送超过 250 封定向恶意邮件，使用目标地区母语撰写邮件主题，所附 `.exe` 文件名精准伪装为采购询价单（RFQ）、采购订单（PO）、被攻陷发件企业名称或特定金融交易日期。
  2. **案例 B（FortiGuard Labs，2026 年 1 月）**：攻击者伪装成越南某船运公司发送钓鱼邮件，以核对最新船运文件为由附带提单草案 Word 文档 `BL DRAFT ITL13746259.docx`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Unit 42 追踪波次以目标地区母语编造采购询价单（RFQ）、采购订单（PO）及特定交易日期邮件主题，诱导收件人查收附件。
> * FortiGuard Labs 捕获的越南船运主题邮件伪装成船运公司通知，催促收件人打开所附 Word 提单草案以查看更新后的船运单据。

#### 阶段 2：诱导打开附件与远程模板漏洞触发

* **行为序列与强迫交互**：
  1. 在 **Unit 42 采购单链路**中，受害者双击伪装业务单据的 `.exe` 附件后，该基于合法 `.NET` 应用程序（如 `Windows Forms OCR`）改造的宿主文件直接启动多阶段内存中解包流程。
  2. 在 **FortiGuard 船运文档链路**中，受害者使用 Microsoft Word 打开 `BL DRAFT ITL13746259.docx` 时，文档内部 `settings.xml.rels` 配置的远程模板（`attachedTemplate`）自动经两级短链跳转（`go-shorty[.]killcod3[.]com` → `tnvs[.]de` → `66[.]179[.]94[.]117/157/w/w.doc`）拉取恶意 RTF 文件 `w.doc`。
  3. Word 自动解析 `w.doc` 内畸形公式对象，触发旧版公式编辑器（`EQNEDT32.EXE`）的 `CVE-2017-11882` 远程代码执行漏洞，静默下载并运行混淆 VBScript 脚本，避免出现显式宏启用提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：图像/位图资源隐写解包、无文件注入与持久化

* **行为序列与强迫交互**：
  1. **位图资源多阶段隐写解包（Unit 42 链路）**：初始 `.NET` 进程（如 `xgDV.exe`）从清单资源中读取位图资源 `sv`，在内存中反射加载为二阶段加载器 `TL.dll`（部分样本使用 `Captive.dll`）；随后再次通过反射调用提取第二份位图资源 `rbzR` 加载三阶段 `Montero.dll`，最终解密其内嵌字节数组资源 `uK5APqTdSG` 释放并执行 `Remcos RAT`、`Agent Tesla` 或 `XLoader`。
  2. **图像尾部隐写与无文件进程镂空（FortiGuard 链路）**：VBScript 通过隐藏 PowerShell 进程从 `idliya[.]com` 拉取表面正常的图片 `optimized_MSI.png`，解码提取附加在图像尾部的 `.NET` 模块（程序集伪装为系统组件 `Microsoft.Win32.TaskScheduler`）并直接反射载入 PowerShell 内存。
  3. **驻留与无文件激活**：该 `.NET` 模块在 Windows 计划任务中注册名为 `5V3EBWmhxc` 的每分钟循环任务以重复拉起本地 VBScript 副本维持持久化，同时从 `idliya[.]com/arquivo_20251130221101.txt` 拉取经编码混淆的 `Remcos 7.0.4 Pro` 载荷并在内存中直接完成解码，借进程镂空（Process Hollowing）注入新建的合法系统进程 `colorcpl.exe` 执行，全程避免最终 RAT 落地磁盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Unit 42 披露的一阶段 .NET 位图隐写解包架构，初始宿主 xgDV.exe 从清单资源提取 sv 加载 TL.dll（Unit 42 Figure 1）](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--be6ad2da94_01cf1bac.png)

![阶段 3 实景（报告原图）：Unit 42 披露的二阶段解包架构，TL.dll 进一步从原始宿主提取位图资源 rbzR 并在内存中加载 Montero.dll（Unit 42 Figure 3）](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--be6ad2da94_95d0132b.png)

#### 阶段 4：无文件远控上线与企业敏感资产收割

* **行为序列与强迫交互**：
  1. `Remcos` 载荷在系统进程内激活后解密自身 `SETTINGS` 资源配置块（含 57 项功能开关与 TLS 证书参数），按固定报文头结构加密回连 C2 服务器（如 `216.9.224.26:51010`），上报主机名、用户名、地理位置、系统版本、内存/CPU 信息及当前活跃窗口标题。
  2. 攻击者通过 Remcos 控制台调度六大类远控功能模块（系统管理、监控窃密、网络代理、实时交互、扩展清理及代理自控），持续实施键盘记录、周期性屏幕截屏、摄像头与麦克风窃听、浏览器历史/密码/Cookie 恢复、系统 `hosts` 访问阻断、SOCKS5 代理隧道搭建以及进一步权限提升。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **主题化语义伪装与位图隐写（Unit 42 逆向）**：攻击者将恶意载荷藏匿于良性 32 位 `.NET` 程序内嵌位图资源中，并把方法与参数系统性重命名为海洋科考主题词汇（如 `AbyssalScan`、`MarineExploration`、`VerifyOxygenSaturation`）以规避启发式规则与人工审阅，结合多层反射加载与加密变换实现逐级无文件还原。
* **远程模板漏洞与无文件进程镂空（FortiGuard 逆向）**：利用外部文档模板机制将漏洞载荷与原始附件分离以绕过静态邮件扫描；中间 `.NET` 加载器仿冒 `Microsoft.Win32.TaskScheduler` 身份同时承担计划任务持久化与内存载荷投放，最终未加壳的 32 位 VC++ `Remcos 7.0.4 Pro` 载荷仅驻留于合法系统进程 `colorcpl.exe` 内存中并通过 TLS 加密通信。
* **防御与检测要点**：动态分析与端侧检测可通过 `.NET` 托管调试接口（`ICorDebugManagedCallback`）挂钩资源读取（`ResourceManager::GetObject`）与内存程序集加载（`Assembly::Load`）以还原隐写载荷；企业终端应彻底修补或禁用旧版公式编辑器（封堵 `CVE-2017-11882`）、限制 Office 自动加载外部远程模板，并重点监控脚本解释器触发无文件进程镂空及高频计划任务创建行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Palo Alto Unit 42: Stealthy .NET Malware — Hiding Remcos Payloads as Bitmap Resources](https://unit42.paloaltonetworks.com/malicious-payloads-as-bitmap-resources-hide-net-malware)
  * [FortiGuard Labs: New Remcos Campaign Distributed Through Fake Shipping Document (2026-01)](https://www.fortinet.com/blog/threat-research/new-remcos-campaign-distributed-through-fake-shipping-document)
