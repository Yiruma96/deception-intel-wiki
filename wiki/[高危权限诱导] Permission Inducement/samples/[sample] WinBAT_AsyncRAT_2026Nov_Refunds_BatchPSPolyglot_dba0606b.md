---
title: "[sample] WinBAT_AsyncRAT_2026Nov_Refunds_BatchPSPolyglot_dba0606b（2026-11-29 AsyncRAT退款主题多态脚本9848945839Refunds.bat：2.56MB Batch-PowerShell双语多态体+自复制update.ps1+System Update窗口伪装）"
category: 高危权限诱导
platform: Windows/BAT
family: AsyncRAT
sha256: dba0606bc7d44cdd1cedfc73d43977c0a6bf789627a496bf1404e33e9cb9749f
archive_sha256: 05866e256b70cce33ca3a634b121721107c56b188fa43b68205d5df7cd52b631
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\dba0606bc7d44cdd\dba0606bc7d44cdd1cedfc73d43977c0a6bf789627a496bf1404e33e9cb9749f.bat"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\dba0606bc7d44cdd1cedfc73d43977c0a6bf789627a496bf1404e33e9cb9749f.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_batch_powershell_polyglot
  - windows_rat_deployment
coercion_mechanisms:
  - finance_refunds_document_lure
  - system_update_console_title_camouflage
evasion_techniques:
  - utf8_bom_batch_ps_comment_polyglot_self_copy
  - 2_56mb_variable_stitching_obfuscation
  - c_temp_update_ps1_staging
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
---

# [sample] WinBAT_AsyncRAT_2026Nov_Refunds_BatchPSPolyglot_dba0606b（2026-11-29 AsyncRAT退款主题多态脚本9848945839Refunds.bat：2.56MB Batch-PowerShell双语多态体+自复制update.ps1+System Update窗口伪装）

> **一句话画像**：**2026-11-29** 捕获的 **2.56 MB 财务退款主题 Batch/PowerShell 双语法多态体实样** `9848945839Refunds.bat`：文件头巧用 UTF-8 BOM + `<# : @echo off` 实现单一文件同时合法兼容批处理与 PowerShell 解析，运行后将控制台标题伪装为 **`System Update`**，把自身完整复制到 `C:\Temp\update.ps1` 并借逐字母环境变量拼接（`sEt ...=e&& sEt ...=n&&`）在内存还原加载 `AsyncRAT`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `dba0606bc7d44cdd1cedfc73d43977c0a6bf789627a496bf1404e33e9cb9749f` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/BAT` / `AsyncRAT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `9848945839Refunds.bat` / `2026-11-29` / `2,559,882` 字节 |
| 文件形态 / 静态特征命中 | `bat` / `frombase64string, iex` |
| 本地解包实体路径 | [dba0606bc7d44cdd1cedfc73d43977c0a6bf789627a496bf1404e33e9cb9749f.bat](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/dba0606bc7d44cdd/dba0606bc7d44cdd1cedfc73d43977c0a6bf789627a496bf1404e33e9cb9749f.bat) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\dba0606bc7d44cdd\dba0606bc7d44cdd1cedfc73d43977c0a6bf789627a496bf1404e33e9cb9749f.bat`) |
| 本地加密归档包（密码 `infected`） | [dba0606bc7d44cdd1cedfc73d43977c0a6bf789627a496bf1404e33e9cb9749f.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/dba0606bc7d44cdd1cedfc73d43977c0a6bf789627a496bf1404e33e9cb9749f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\dba0606bc7d44cdd1cedfc73d43977c0a6bf789627a496bf1404e33e9cb9749f.zip`) |
| 挂载主事件档案 | [[[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **`<# : @echo off` 自复制双语法多态体（Polyglot）**：无需外部下载二阶段脚本，直接 `Copy /y "%~f0" "C:\Temp\update.ps1"` 将同一文件切换解释器运行，同时利用 2.56 MB 巨量逐字符 `set` 变量混淆拖垮传统静态正则扫描。
- **退款单据 + 假系统更新双层伪装**：邮件交付层冒充财务退款单，点击闪现控制台则以 `title System Update` 降低警觉。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_batch_powershell_polyglot, windows_rat_deployment`
  - 诱导/胁迫机制：`finance_refunds_document_lure, system_update_console_title_camouflage`
  - 规避与对抗特征：`utf8_bom_batch_ps_comment_polyglot_self_copy, 2_56mb_variable_stitching_obfuscation, c_temp_update_ps1_staging`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中 `<# : @echo off` Batch/PS 多态体魔数 + `%~f0` 自复制为 `.ps1` + 超大体积（2.56 MB）单字符 `set` 混淆批处理。
  - **HSDR（高敏行为识别）**：拦截由退款文件名 `.bat` 自复制至 `C:\Temp\update.ps1` 并启动内存加载器。
  - **3B-Agent**：结合“财务退款单”语境拦截非文档格式的多态脚本。
