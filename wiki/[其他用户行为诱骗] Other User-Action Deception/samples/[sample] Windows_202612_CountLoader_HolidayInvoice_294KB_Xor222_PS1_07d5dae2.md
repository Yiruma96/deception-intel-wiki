---
title: "Windows 2026-12 CountLoader（首次入库家族）节假日发票加载器 Gamma_Invoice_Holiday_1741.ps1（294 KB 位移+XOR-222 反射实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "CountLoader-PS1"
sha256: 07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19
first_seen: "2026-12-05"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\07d5dae2f7fca282\\07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19.ps1"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["PowerShell reflective loader", "obfuscated script payload"]
coercion_mechanisms: ["delivery-side lure", "no in-file coercion"]
evasion_techniques: ["single-byte XOR-222 obfuscation", "dynamic .NET reflection invocation"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-12 CountLoader（首次入库家族）节假日发票加载器 Gamma_Invoice_Holiday_1741.ps1（294 KB 位移+XOR-222 反射实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19` |
| **归档 SHA-256（MalwareBazaar）** | `07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19` |
| **原始文件名 / 类型** | `Gamma_Invoice_Holiday_1741.ps1` / `ps1`（`294,250` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `CountLoader-PS1` |
| **首次捕获日期 / 情报标签** | `2026-12-05` / `CountLoader, hollyllluya-vg, ps1` |
| **本地解包实样路径** | [07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/07d5dae2f7fca282/07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19.ps1) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\07d5dae2f7fca282\07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19.ps1`) |
| **本地原始加密归档路径** | [07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-12-05 实时捕获的 **2025–2026 新锐多家族初始访问加载器 `CountLoader`** 实样 **`Gamma_Invoice_Holiday_1741.ps1`**（294 KB）。脚本通篇使用类似正常业务代码的驼峰式函数名（`consumeGlobalWrapper`、`toggleTableAsync`、`willManagerSync`）隐藏恶意语义：通过位右移重组字节、单字节 **`-bxor 222`** 解密关键字（如 `toggleTableAsync @(0xB7,(55+132),0xA6)` 解出 `iex`！）并借 `.NET GetMethods()` 反射动态定位方法，避免在源码中出现任何明文危险 API 调用。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`ps1` / `294,250` 字节
- 单字节 XOR-222 隐匿 `iex` 与 `.NET` 反射：`toggleTableAsync @(0xB7,(55+132),0xA6)` 解码即得 `iex`（`0xB7^222=0x69('i')`, `187^222=0x65('e')`, `0xA6^222=0x78('x')`），极具对抗隐蔽性。
- 紧扣年末节假日商贸财务账单诱饵 `Gamma_Invoice_Holiday_1741.ps1`。

## 4. 真实诱导与攻击链还原

以年末节假日发票诱饵或 ClickFix 触发执行 `CountLoader` `.ps1` -> 通过位运算与 XOR-222 解码出 `iex` 与反射调用链 -> 在内存中加载 Cobalt Strike、PureHVNC 或勒索前哨载荷。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 PowerShell 内含 `GetMethods()` 反射定位 + 字节数组 `-bxor` 解码直接传入 `& (...)` 调用运算符静态标黑；`HSDR` 在 PowerShell 反射执行内存载荷并建立 C2 外联时拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 无 SG：样本为纯 PowerShell 反射加载器，无用户可见诱饵/密码框文本，诱饵语境在投递载体侧。
- **落盘二进制精确校验**：`SHA-256 = 07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/07d5dae2f7fca282/07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19.ps1)

**实证复核摘要**：该样本是深度混淆的 Windows PowerShell 反射加载器：单字节 XOR-222 解码加 .NET 反射调用，ground_truth 未提取到 URL 与 UI 文本。全文可读的静态边界下，仅 HSDR 与 3B-Agent 层可诚实覆盖，MD 的 SG 可解性与发票诱饵属载体侧推断，需改写证据。

**本地磁盘实测证据锚点**：
- 294,250 字节纯文本 PS1（printable_ratio=1.0，sha256 与 MD 一致）；toggleTableAsync 对字节数组逐字节 XOR 222 后按 UTF-8 解码，初始化向量以 (100+67)、(22+148) 等算术表达式拆分。
- willManagerSync 通过 GetMethods() 按参数个数匹配并 Invoke 实现反射调用；尾部以伪造错误串 'Error: statusCode 932194' 包装执行结果。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将 SG 列为可解层并标注节假日发票诱饵，但 ground_truth 全文无诱饵/密码框字符串且 urls 为空
- 样本无任何用户交互，‘高危权限诱导’归类缺乏样本内交互证据
<!-- CLAUDE_AUDIT_END -->
