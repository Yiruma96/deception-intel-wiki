---
type: sample-analysis
title: "Windows 2026-11 GuLoader 冒充新加坡星展银行资金转账确认单 DBS_confirmation_of_funds_transfer.bat（丹麦变量 + .NET String.Format 占位符重排混淆实样）"
track: 其他用户行为诱骗
platform: Windows
family: "GuLoader-DBSTransfer-BAT"
sha256: ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91
sample_date: "2026-11-27"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ba1bd66c836037e8/ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91.bat"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-Batch-Dropper", "PowerShell-Silent-Launcher"]
coercion_mechanisms: ["bank-transfer-document-lure"]
evasion_techniques: ["dotnet-string-format-placeholder-reordering", "junk-dotnet-call-padding", "powershell-windowstyle-minimized"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 GuLoader 冒充新加坡星展银行资金转账确认单 DBS_confirmation_of_funds_transfer.bat（丹麦变量 + .NET String.Format 占位符重排混淆实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`GuLoader-DBSTransfer-BAT` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91` |
| **归档 SHA-256（MalwareBazaar）** | `ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91` |
| **原始样本名 / 格式 / 体积** | `DBS_confirmation_of_funds_transfer_11_27_2026_pdf.bat` / `bat` / `7,692` bytes |
| **捕获时间 / 家族标签** | `2026-11-27` / `GuLoader` |
| **本地解压样本路径（永久留存）** | [ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91.bat](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ba1bd66c836037e8/ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91.bat) |
| **本地原始加密归档（永久留存）** | [ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-27 实时捕获的面向亚太跨境财务的 **`GuLoader` 冒充新加坡星展银行（DBS）资金汇款确认函 `DBS_confirmation_of_funds_transfer.bat`**（7,692 字节）。批处理内嵌混合 PowerShell 语句，保留 `GuLoader` 标志性丹麦语变量命名（`Takkede`），利用 **`[System.String]::Format(...)`** 格式化占位符将真实下载与 Shellcode 解密命令拆碎重排，以极小 7.6 KB 体积快速躲避静态规则，落地投递 AgentTesla/FormBook/Remcos 等下游凭据窃密器。

### 实测字节级取证证据
- 新加坡 DBS 银行诱饵 + `.NET String.Format` 切片铁证：`DBS_confirmation_of_funds_transfer`、`set 'Takkede=[System.String]::Format(...)'`（7,692 字节）。

## 3. 端到端诱骗与执行链条

发送假星展银行跨境汇款水单 `.bat` 诱骗财务核验双击 -> `cmd.exe` 经 `[System.String]::Format` 拼接执行 PowerShell -> 拉取加密 `GuLoader` Shellcode 投放下游凭据窃密木马。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对银行转账回执命名 `.bat` 内嵌 `[System.String]::Format` 混淆 PowerShell 100% 静态判黑；`HSDR` 阻断 `cmd.exe` 派生 PowerShell 下载并内存执行 Shellcode。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 明文 BAT 命令行可解析，.NET 占位符重排与 PowerShell 静默启动链对静态层可见，但载荷本体不在可见区间。
- **落盘二进制精确校验**：`SHA-256 = ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ba1bd66c836037e8/ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91.bat)

**实证复核摘要**：实样为 7,692 字节明文 BAT，利用 [System.String]::Format 占位符重排与大量无意义 .NET 调用构造混淆，尾部经 syswow64/System32 双路径定位 powershell.exe 并以 -windowstyle minimized 静默启动，呈典型批处理加载器形态。可见字节无密码输入框、网页表单或银行覆盖层，has_pwd_input=false。DBS 转账诱饵名、shellcode 载荷与 GuLoader 家族归属均不在 ground_truth 可验证范围，只能作为情报标签保留。

**本地磁盘实测证据锚点**：
- 实样为 7,692 字节 BAT，magic 为 0d0a406563686f20（回车换行 + @echo），以 @echo off 开头。
- 头部实测 [System[.]String]::Format(' zcrmyn ', 'twzqiialow hyzf', ...) 及 Add-Type、AppendAllText、Convert::ToUInt64 等 .NET 调用被塞入大量无意义参数。
- 尾部实测经 %SystemRoot%\syswow64\WindowsPowerShell\v1[.]0\powershell[.]exe（回退 System32）以 -windowstyle minimized 启动；ground_truth 记录 urls=[]、has_pwd_input=false。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标注 DBS 资金转账确认单文件名与 GuLoader 家族，ground_truth 仅有哈希文件名且 urls 为空，诱饵与家族不可独立验证。
- attack_surface 标『Windows-Shellcode-Loader』，但可见节选只到 PowerShell 静默启动，未提取到 shellcode 或载荷 URL。
- 样本位于『密码框诱导』但 has_pwd_input=false，无任何密码框或网银覆盖层构件，赛道归属错误。
<!-- CLAUDE_AUDIT_END -->
