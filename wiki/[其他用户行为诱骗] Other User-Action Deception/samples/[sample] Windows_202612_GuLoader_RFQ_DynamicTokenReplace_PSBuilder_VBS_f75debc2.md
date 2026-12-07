---
title: "Windows 2026-12 GuLoader 询价单 RFQ1100221.vbs（functiCapsn 词内令牌替换拼接 PowerShell 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "GuLoader-TokenReplace-VBS"
sha256: f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58
first_seen: "2026-12-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f75debc287ea2834\\f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows-wsh-vbscript-dropper", "powershell-string-construction", "credential-stealer-delivery"]
coercion_mechanisms: ["b2b-rfq-quotation-pretext"]
evasion_techniques: ["in-word-token-insertion-obfuscation", "string-concatenation-powershell-staging", "dictionary-word-chaff-comments"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为明文 VBScript，词内令牌注入与 PowerShell 字符串拼接骨架可直接静态解析，SG 层适用且应保留。
- **落盘二进制精确校验**：`SHA-256 = f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f75debc287ea2834/f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58.vbs)

**实证复核摘要**：该样本是 56,545 字节的明文 VBScript，静态可见以词内令牌注入（`functiCapsn`、`ICapsdatiCapsns` 等）与字符串拼接逐步构造 PowerShell 指令，尾部带 `'' SIG ''` 脚本签名块。ground_truth 的 `urls` 为空且 `has_pwd_input=false`，无假密码框、网页登录框或银行覆盖层，应判定为静默投递型窃密加载器。RFQ 商业询价主题与 GuLoader 家族归属仅见于原报告，无法由本地字节复核。

**本地磁盘实测证据锚点**：
- 落盘实样 56,545 字节，魔术字节 `496e766f6c76656d` 即 `Involvem`，为可读明文 VBScript。
- 首段可见 `functiCapsn ICapsdatiCapsns` 形式的词内令牌注入，以及 `Involvements = Involvements & "$pupas = [Math]::Abs(-26391); ..."` 的字符串拼接，逐步构造 PowerShell 指令。
- 尾部以 `'' SIG '' ... End signature block` 结束；ground_truth 中 `urls` 为空、`has_pwd_input=false`，无任何密码框或网页登录界面。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的『GuLoader』家族与『凭据窃密投递』定性在 ground_truth 中仅见 VBS 拼接 PowerShell 的加载骨架，`urls` 为空，无 C2/下载地址或凭据采集字符串可复核。
- 原文件名 `RFQ1100221-03122621.vbs`（B2B 询价单主题）未在 ground_truth 中出现（实为哈希名），该商业社工主题不可证。
- 尾部 `'' SIG ''` 脚本签名块确实存在，但 ground_truth 未提供签名有效性或伪造证据，原报告对签名性质的延伸断言超出字节范围；`has_pwd_input=false` 亦与『密码框诱导』目录分类矛盾。
<!-- CLAUDE_AUDIT_END -->
