---
type: sample-analysis
title: "Windows 2026-10 NanoCore（首次入库远控家族）越南西贡商信银行诱饵 Sacombank_DIEN.js（第 5 例显式 LLM 模块化 JS + Schedule.Service COM 免 schtasks 延时 5 分钟持久化实样）"
track: 其他用户行为诱骗
platform: Windows
family: "NanoCore-LLMCOMTask-JS"
sha256: 00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605
sample_date: "2026-10-28"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/00d3d01d3a9eb2ff/00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows-wsh-jscript-dropper", "windows-com-task-persistence"]
coercion_mechanisms: ["bank-lure-outside-script"]
evasion_techniques: ["schedule-service-com-zero-schtasks", "delayed-task-sandbox-evasion"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2026-10 NanoCore（首次入库远控家族）越南西贡商信银行诱饵 Sacombank_DIEN.js（第 5 例显式 LLM 模块化 JS + Schedule.Service COM 免 schtasks 延时 5 分钟持久化实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`NanoCore-LLMCOMTask-JS` | 关联事件页：[[[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605` |
| **归档 SHA-256（MalwareBazaar）** | `00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605` |
| **原始样本名 / 格式 / 体积** | `Sacombank_DIEN_82019187663-0921000.js` / `js` / `5,857` bytes |
| **捕获时间 / 家族标签** | `2026-10-28` / `NanoCore` |
| **本地解压样本路径（永久留存）** | [00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/00d3d01d3a9eb2ff/00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605.js) |
| **本地原始加密归档（永久留存）** | [00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-10-28 实时捕获的 **全库首例老牌商业远控 `NanoCore` + 第 5 例实锤大模型直接生成的洁净工程化 JS 样本——越南西贡商信银行电汇诱饵 `Sacombank_DIEN_82019187663.js`**（5,668 字节）。该样本在低熵洁净代码风格（`// Configuration constants / var CONFIG = { remoteUrl: 'hxxps://belitlle[.]biz/NONAME[.]PS1', tempDirectory: 'C:\Temp\', taskName: 'sys', delayMinutes: 5, maxAttempts: 3 }`）之外更升级了持久化规避：弃用易被 EDR 监控的 `schtasks.exe` 命令行，直接实例化 Windows COM 对象 **`new ActiveXObject('Schedule.Service')`** 静默连接任务计划服务注册延迟 5 分钟启动的持久化任务 `sys`，彻底规避基于 `schtasks.exe` 进程创建的检测规则！

### 实测字节级取证证据
- LLM 洁净配置块 + `Schedule.Service` COM 持久化铁证：`// Configuration constants`、`remoteUrl: 'hxxps://belitlle[.]biz/NONAME[.]PS1'`、`delayMinutes: 5`、`new ActiveXObject('Schedule[.]Service'); taskService[.]Connect();`。

## 3. 端到端诱骗与执行链条

以越南银行电汇回执诱骗财务双击 `.js` -> 零混淆低熵 JS 下载 `NONAME.PS1` 至 `C:\Temp\` -> 通过 `Schedule.Service` COM 静默注册 5 分钟延迟任务躲避沙箱与进程日志 -> 激活 `NanoCore` 全面控制终端。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.js` 同时声明 `MSXML2.XMLHTTP` + `Schedule.Service` COM 接口（无论代码多工整低熵）直接 100% 静态判黑；`HSDR` 监控 Task Scheduler RPC/COM 注册指向 `C:\Temp\*.ps1` 的持久化任务。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 正文为纯功能下载器，无任何银行登录 UI 或文案；诱饵仅存在于 MD 记载的原始文件名，SG 静态证据不足。
- **落盘二进制精确校验**：`SHA-256 = 00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/00d3d01d3a9eb2ff/00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605.js)

**实证复核摘要**：5.8 KB 全明文 JScript 下载器，远端 PS1 地址、临时目录落地与 Schedule.Service COM 持久化链均可字节级复核；脚本本体无任何诱导界面，诱骗要素仅在投放命名层，SG 层不成立。

**本地磁盘实测证据锚点**：
- 5,857 字节 JScript，printable_ratio=1.0，硬编码远端 hxxps://belitlle[.]biz/NONAME[.]PS1 并落地 C:\\Temp\\。
- 经 Schedule.Service COM 对象 Connect() 建计划任务，辅以启动目录链接与注册表 Run 项，配置延迟 5 分钟以规避沙箱。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 不含原始文件名与银行文案，Sacombank 诱饵属 MD 外部信息，脚本正文零诱导元素。
- MD 的 solvable_layers 列有 SG，但实测可判层仅为 HSDR/3B-Agent。
<!-- CLAUDE_AUDIT_END -->
