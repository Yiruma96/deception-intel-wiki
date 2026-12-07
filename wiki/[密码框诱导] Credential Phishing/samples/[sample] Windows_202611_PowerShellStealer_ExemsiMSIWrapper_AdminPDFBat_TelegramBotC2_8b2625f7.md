---
type: sample-analysis
title: "Windows 2026-11 PowerShellStealer 商业未注册 MSI Wrapper 封装 phpwXqfkj.msi（EXEMSI.COM 提权运行 PDF.bat + Telegram Bot answerCallbackQuery 交互控机实样）"
track: "密码框诱导"
platform: "Windows"
family: "PowerShellStealer-TelegramBot-MSI"
sha256: "8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87"
sample_date: "2026-11-28"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8b2625f7b6696f51/8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87.msi"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87.zip"
parent_page: "[事件] 高仿Telegram紧急通知频道预览页与第三方登录门户分流窃取账号会话.md"
attack_surface: ["Windows-MSI-CommercialWrapper-Abuse", "Telegram-Bot-Interactive-C2"]
coercion_mechanisms: ["fake-pdf-msi-wrapper-uac-admin-elevation-lure"]
evasion_techniques: ["unregistered-exemsi-msi-wrapper-packaging", "telegram-bot-api-answerCallbackQuery-c2"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
