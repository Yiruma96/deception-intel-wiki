# [事件] AsyncRAT 滥用 TryCloudflare 临时隧道与假税务发票远控窃密

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2025 · 美国、加拿大、巴西及英/法/西/德语区企业办公终端
* **涉事软件与样本**：`AsyncRAT`（TryCloudflare 随机子域 WebDAV `.URL`/`.LNK`/`.VBS` 链、`Storm-1607` `reports_528647.html` 及 `MintsLoader`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 在报税季群发以发票、税务申报、包裹递送或 Booking.com 异常为主题的商务钓鱼邮件，伪造知名财会软件发件人头部。 | **【伪造 QuickBooks 发件人头部】**<br>发件人头：「Intuit QuickBooks <work@secure.net>」 |
| **2. 诱导进入/下载** | 诱骗用户双击附件中的 `.URL` 网络快捷方式或 HTML 发票，通过 `*.trycloudflare.com` 临时免费隧道从 WebDAV 远程加载 `.LNK`/`.VBS` 脚本。 | — |
| **3. 端内强迫交互** | 后台拉取运行环境与混淆脚本的同时，前台刻意弹出正常 PDF 诱饵文档掩盖异常执行痕迹。 | — |
| **4. 盗刷/收割** | 植入 `AsyncRAT` 建立持久化远控通道，实施键盘记录、凭据窃取与二次载荷投递。 | — |

### 汇聚信源与样本
* [Proofpoint: Threat Actor Abuses Cloudflare Tunnels to Deliver AsyncRAT & XWorm (2024)](https://www.proofpoint.com/us/blog/threat-insight/threat-actor-abuses-cloudflare-tunnels-deliver-rats)
* [Proofpoint: Security Brief — Threat Actors Take Taxes Into Account (2025-01)](https://www.proofpoint.com/us/blog/threat-insight/security-brief-threat-actors-take-taxes-account)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202611_XWorm_ComprobantesDePago_UTF16WideSpacedComment_JS_5121d713|Windows 2026-11 XWorm 西班牙语付款凭证 COMPROBANTES DE PAGO.js（227 KB UTF-16LE 宽字符散词注释膨胀对抗实样）]]（`2026-11-27` | `Windows` | `5121d713ffad`）
- [[samples/[sample] Windows_202611_AsyncRAT_DraftBLDoc_ForgedGodotGDScriptBridgeMIT_JS_ed89b811|Windows 2026-11 AsyncRAT 海运提单草稿 DRAFT-BL-DOC.js（116 KB 伪造开源游戏引擎 godot gdscript bridge MIT 协议源码混淆实样）]]（`2026-11-30` | `Windows` | `ed89b811f3ed`）
- [[samples/[sample] Windows_202604_VenomRAT_InvoicePaymentProcessing_ArabicHindiBanner_JS_d7de7d85|Windows 2026-04 VenomRAT（首次入库商业远控家族）付款发票 Invoice_PaymentProcessing_INV-26.js（阿拉伯语+印地语方框横幅注释伪装多语种混淆实样）]]（`2026-04-14` | `Windows` | `d7de7d851061`）
- [[samples/[sample] Windows_202610_NanoCore_Sacombank_LLMModular_ScheduleServiceCOM_JS_00d3d01d|Windows 2026-10 NanoCore（首次入库远控家族）越南西贡商信银行诱饵 Sacombank_DIEN.js（第 5 例显式 LLM 模块化 JS + Schedule.Service COM 免 schtasks 延时 5 分钟持久化实样）]]（`2026-10-28` | `Windows` | `00d3d01d3a9e`）
- [[samples/[sample] Windows_202611_AsyncRAT_SpanishTransfer_PDFFLNK_EdgeDistraction_HiddenAttrib_21f0a132|Windows 2026-11 AsyncRAT 西班牙语银行转账诱饵 Transferencia_231162026.pdff.lnk（启动 Edge 掩护 + 混写 PowErshElL 下载隐藏可执行体实样）]]（`2026-11-24` | `Windows` | `21f0a1326abe`）
- [[samples/[sample] Windows_202611_XWorm_EmployeePerformance_325MB_MathFraktur_JapaneseJSONBloat_JS_57f86505|Windows 2026-11 XWorm 员工绩效评估 3.25 MB .js（Math-Fraktur 鹰标横幅 + 海量日语假名“日本語ヤバい最高”JSON 膨胀反分词实样）]]（`2026-11-30` | `Windows` | `57f86505e11a`）
- [[samples/[sample] Windows_202611_XWorm_ReqPO_PInvokeHideConsole_StdinPipe_PolyglotTail_JS_92caaab0|Windows 2026-11 XWorm 采购需求单 030 REQ 23ED UHDPO.js（十进制 C# P/Invoke 剥离任务栏+FreeConsole + StandardInput 管道注入 + 自读尾部 XOR 多态实样）]]（`2026-11-30` | `Windows` | `92caaab07b29`）
- [[samples/[sample] Windows_202604_GermanInvoice_TryCloudflare_WebDAV_URLShortcut_04b2be89|Windows 2026-04 德语假发票 TryCloudflare WebDAV 快捷方式 Rechnung_2026_04.pdf.url（寄生 Cloudflare 临时隧道挂载远程目录实样）]]（`04b2be899ff4` · `Windows` · 本地实样已落盘）
- [[samples/[sample] WinVBS_DCRat_2026Nov_4MB_OOPCoverageValidator_c69c9c88|[sample] WinVBS_DCRat_2026Nov_4MB_OOPCoverageValidator_c69c9c88（2026-11-19 DCRat 4.49MB面向对象伪装脚本sostener1.vbs：疑似LLM编写Class CoverageValidator测试类掩护巨量Base64远控）]]（`sha256:c69c9c88311a` · 本地实样已落盘）
- [[samples/[sample] WinJS_AsyncRAT_2026Dec_BanorteBank_FakeGodotLicense_e9ffa7f6|[sample] WinJS_AsyncRAT_2026Dec_BanorteBank_FakeGodotLicense_e9ffa7f6（2026-12-04 墨西哥Banorte银行诱饵BANORTE.js：120KB JScript伪造Godot游戏引擎MIT开源代码头掩护分块拼接与AsyncRAT投递）]]（`sha256:e9ffa7f653e2` · 本地实样已落盘）
- [[samples/[sample] WinBAT_AsyncRAT_2026Nov_Refunds_BatchPSPolyglot_dba0606b|[sample] WinBAT_AsyncRAT_2026Nov_Refunds_BatchPSPolyglot_dba0606b（2026-11-29 AsyncRAT退款主题多态脚本9848945839Refunds.bat：2.56MB Batch-PowerShell双语多态体+自复制update.ps1+System Update窗口伪装）]]（`sha256:dba0606bc7d4` · 本地实样已落盘）
- [[samples/[sample] WinBAT_QuasarRAT_2026Dec_UpdatedSalary_SelfSizeCheck_15cb8b3b|[sample] WinBAT_QuasarRAT_2026Dec_UpdatedSalary_SelfSizeCheck_15cb8b3b（2026-12-05 QuasarRAT假薪资调整批处理UPDATED_SALARY_202627.bat：521KB自校验文件体积反篡改+伪CI/CD发布头+Base64/certutil加载）]]（`sha256:15cb8b3b7ea7` · 本地实样已落盘）
- [[samples/[sample] WinLNK_AsyncRAT_2026Dec_GZipMemStream_c6fc144b|[sample] WinLNK_AsyncRAT_2026Dec_GZipMemStream_c6fc144b（2026-12-03 AsyncRAT地缘政治PDF诱饵LNK：Base64+GZip内存流纯无文件解压远控）]]（`sha256:c6fc144bd337` · 本地实样已落盘）
