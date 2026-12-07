---
type: sample-analysis
title: "Windows 2026-11 GuLoader 冒充新加坡星展银行资金转账确认单 DBS_confirmation_of_funds_transfer.bat（丹麦变量 + .NET String.Format 占位符重排混淆实样）"
track: "密码框诱导"
platform: "Windows"
family: "GuLoader-DBSTransfer-BAT"
sha256: "ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91"
sample_date: "2026-11-27"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ba1bd66c836037e8/ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91.bat"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-CMD-Batch-Dropper", "Windows-Shellcode-Loader"]
coercion_mechanisms: ["singapore-dbs-bank-funds-transfer-confirmation-lure"]
evasion_techniques: ["dotnet-string-format-placeholder-reordering", "danish-variable-batch-ps-hybrid"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
