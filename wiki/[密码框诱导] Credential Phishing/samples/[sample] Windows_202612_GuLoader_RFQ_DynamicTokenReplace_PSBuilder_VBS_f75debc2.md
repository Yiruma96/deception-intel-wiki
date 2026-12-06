---
title: "Windows 2026-12 GuLoader 询价单 RFQ1100221.vbs（functiCapsn 词内令牌替换拼接 PowerShell 实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "GuLoader-TokenReplace-VBS"
sha256: "f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58"
first_seen: "2026-12-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f75debc287ea2834\f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58.vbs"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-WSH-VBScript-PSBuilder", "Windows-Credential-Stealer-Delivery"]
coercion_mechanisms: ["rfq-commercial-quotation-b2b-pretext"]
evasion_techniques: ["in-word-substring-token-replacement-obfuscation", "math-abs-dead-code-chaff"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-12 GuLoader 询价单 RFQ1100221.vbs（functiCapsn 词内令牌替换拼接 PowerShell 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58` |
| **归档 SHA-256（MalwareBazaar）** | `f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58` |
| **原始文件名 / 类型** | `RFQ1100221-03122621.vbs` / `vbs`（`56,545` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `GuLoader-TokenReplace-VBS` |
| **首次捕获日期 / 情报标签** | `2026-12-03` / `GuLoader, vbs` |
| **本地解包实样路径** | [f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f75debc287ea2834/f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f75debc287ea2834\f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58.vbs`) |
| **本地原始加密归档路径** | [f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58.zip`) |
| **挂载父页面** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实样深度逆向摘要

2026-12-03 实时捕获的商贸询价单诱饵 **`RFQ1100221-03122621.vbs`**（`GuLoader`）。该脚本在 VBScript 字符串变量 `Involvements` 中逐段拼装内嵌 PowerShell 代码，并刻意用随机词根 **`Caps`** 替换掉 PowerShell 关键字中的元音字母 `o`（例如将 `function` 改写为 **`functiCapsn`**、将 `Iodations` 改写为 `ICapsdatiCapsns`），运行期只需一次 `Replace(..., "Caps", "o")` 即可还原完整 PowerShell 内存加载器投放 `GuLoader` 与凭据窃密器，精准规避明文 `function`/`powershell` 静态正则。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`vbs` / `56,545` 字节
- 词内元音令牌替换铁证：`Involvements = Involvements & "$pupas = [Math]::Abs(-26391); functiCapsn ICapsdatiCapsns($trepunktsselen179, ..."`，并延续 `GuLoader` 标志性北欧/丹麦词表变量名（`$trepunktsselen`）。

## 4. 真实诱导与攻击链还原

以日期编号询价单 `RFQ1100221-03122621.vbs` 诱骗双击 -> VBScript 通过全局 `Replace` 还原被拆分替换的 PowerShell 载荷 -> 无文件反射注入 `GuLoader` 壳与下游窃密木马。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.vbs` 内大规模字符串拼接 `$var = [Math]::Abs(...)` + 高频 `Replace()` 还原脚本特征静态判黑；`HSDR` 在 `wscript.exe` 派生 `powershell.exe` 申请可执行内存时强拦截。
