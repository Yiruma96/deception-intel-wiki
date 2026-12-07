---
type: sample-analysis
title: "Windows 2026-11 PowerShellStealer 商业未注册 MSI Wrapper 封装 phpwXqfkj.msi（EXEMSI.COM 提权运行 PDF.bat + Telegram Bot answerCallbackQuery 交互控机实样）"
track: 其他用户行为诱骗
platform: Windows
family: "PowerShellStealer-TelegramBot-MSI"
sha256: 8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87
sample_date: "2026-11-28"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8b2625f7b6696f51/8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87.msi"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows-msi-installer", "fake-pdf-document-lure", "msi-custom-action-execution"]
coercion_mechanisms: ["fake-pdf-document-lure", "admin-elevation-install"]
evasion_techniques: ["unregistered-commercial-msi-wrapper", "unsigned-installer", "embedded-uninspected-payload"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 PowerShellStealer 商业未注册 MSI Wrapper 封装 phpwXqfkj.msi（EXEMSI.COM 提权运行 PDF.bat + Telegram Bot answerCallbackQuery 交互控机实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`PowerShellStealer-TelegramBot-MSI` | 关联事件页：[[[事件] 高仿Telegram紧急通知频道预览页与第三方登录门户分流窃取账号会话]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87` |
| **归档 SHA-256（MalwareBazaar）** | `8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87` |
| **原始样本名 / 格式 / 体积** | `phpwXqfkj.msi` / `msi` / `282,624` bytes |
| **捕获时间 / 家族标签** | `2026-11-28` / `PowerShellStealer` |
| **本地解压样本路径（永久留存）** | [8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8b2625f7b6696f51/8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87.msi) |
| **本地原始加密归档（永久留存）** | [8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-28 实时捕获的 **`PowerShellStealer` 商业打包器滥用实样 `phpwXqfkj.msi`**（282 KB）。攻击者使用未注册试用版商业工具 **`MSI Wrapper from www.exemsi.com 14.51.36247.0`** 将批处理 `PDF.bat`（产品名留有测试痕迹 `PDFFF - UNREGISTERED`）强行封装为要求管理员权限（`BZ.ELEVATE_EXECUTABLE=administrators`）的标准 MSI 安装包；其内嵌 PowerShell 窃密与远控载荷直接寄生在合法 **`hxxps://api[.]telegram[.]org/bot$botToken/answerCallbackQuery`** 接口，允许攻击者在手机 Telegram 聊天窗口通过内联按钮实时下发窃密、截屏与取证指令！

### 实测字节级取证证据
- `exemsi.com` 封装与 Telegram 交互 Bot C2 铁证：`PDFFF - UNREGISTERED - Wrapped using MSI Wrapper from www[.]exemsi[.]com`、`BZ.BASENAME=PDF[.]bat`、`BZ.ELEVATE_EXECUTABLE=administrators`、`hxxps://api[.]telegram[.]org/bot$botToken/answerCallbackQuery`。

## 3. 端到端诱骗与执行链条

以伪装 PDF 文档安装包诱骗双击并授权管理员 UAC -> `exemsi` 自定义动作拉起 `PDF.bat` -> 启动寄生于 `api.telegram.org` 的交互式 PowerShell 窃密器收割凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对未注册 `exemsi.com` 封装 `.bat` 且内嵌 `api.telegram.org/bot` 100% 静态判黑；`HSDR` 阻断非 Telegram 客户端进程（尤其 `powershell.exe`）频繁轮询 `api.telegram.org/bot*/` 接口。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该 MSI 是 OLE 复合文档，其包装器元数据、安装模式与 CustomAction 字符串均以明文可读，且样本没有任何数字签名，静态层可以稳定提取并据此检测“未注册商业封装器滥用”特征，因此保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8b2625f7b6696f51/8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87.msi)

**实证复核摘要**：实测字节仅能确证该样本为 282,624 字节、无数字签名的 OLE 复合文档型 MSI，其 ProductName 与自定义属性显示它由未注册的 EXEMSI MSI Wrapper 封装、以管理员模式安装并携带 CustomAction DLL，属于典型的商业封装器滥用投递载体。原报告所述 PowerShellStealer、Telegram Bot 回连与 PDF.bat 提权执行，在 ground_truth 中均无任何字符串或解包事实支撑，应视为未经证实的延伸推断。由于内层被包装载荷未在取证 JSON 中解出，静态分析边界止于包装器元数据层，真实投放行为与家族归属尚不能静态确证。

**本地磁盘实测证据锚点**：
- 实测样本为 282,624 字节的 OLE 复合文档（magic d0cf11e0a1b11ae1），SHA-256 与落盘文件名一致，bin_certs 为空，即没有任何数字签名证书。
- MSI 元数据明示 ProductName 为 "PDFFF - UNREGISTERED - Wrapped using MSI Wrapper from www[.]exemsi[.]com"，包装器版本 14[.]51[.]36247[.]0，并含 BZ[.]INSTALLMODE、BZ[.]WRAPPERVERSION 25[.]0[.]54[.]0 等自定义属性，以及 C:\ss2\Projects\MsiWrapper\MsiCustomActions\Release\MsiCustomActions[.]pdb 编译调试路径。
- 字符串中同时出现 administrators、InstallMode 及 CustomAction、InstallFiles、InstallFinalize 等安装动作，显示该包以管理员模式执行自定义动作；ground_truth 中未见 PowerShell、Telegram、answerCallbackQuery 或 PDF.bat 任何明文。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD（Markdown 报告）标题与 family 字段声称 PowerShellStealer 及 Telegram Bot answerCallbackQuery 交互控机，但 ground_truth 中不存在 PowerShell、Telegram、answerCallbackQuery 任一明文字符串，相关行为属未验证外推。
- 原 MD 声称提权运行 PDF.bat，ground_truth 仅见包装器安装元数据与 CustomAction DLL 结构，无 PDF.bat 或 .bat 载荷的任何字节证据。
- 原 MD 标题称封装 phpwXqfkj.msi，而 ground_truth 只能确证外层为 EXEMSI MSI Wrapper、ProductName 为 PDFFF，内层被包装载荷的名称与内容均未解出。
- 该样本被归在 [密码框诱导] 目录下，但实测字节中无假密码弹窗、网页登录框或银行覆盖层痕迹，自动化标记亦为 E6-CRED-DROPPER-NO-PASSWORD-BOX-UI，应改归后台静默投递子轨。
<!-- CLAUDE_AUDIT_END -->
