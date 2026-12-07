---
title: "Windows 2025-01 SmokeLoader（首次入库家族）105 KB 跨引擎 VBS Loader.vbs（动态写出 %jmw% 空变量割裂混淆 %TEMP%\c.bat 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "SmokeLoader-VBS2BAT"
sha256: b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38
first_seen: "2025-01-30"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b7bfd0ecc11d4b3a\\b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSH-VBS", "TEMP-batch-drop"]
coercion_mechanisms: ["generic-loader-execution"]
evasion_techniques: ["empty-envvar-char-splitting", "batch-dropper-obfuscation"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2025-01 SmokeLoader（首次入库家族）105 KB 跨引擎 VBS Loader.vbs（动态写出 %jmw% 空变量割裂混淆 %TEMP%\c.bat 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38` |
| **归档 SHA-256（MalwareBazaar）** | `b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38` |
| **原始文件名 / 类型** | `Loader.vbs` / `vbs`（`105,631` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `SmokeLoader-VBS2BAT` |
| **首次捕获日期 / 情报标签** | `2025-01-30` / `156-253-250-62, Smoke Loader, SmokeLoader, vbs` |
| **本地解包实样路径** | [b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b7bfd0ecc11d4b3a/b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b7bfd0ecc11d4b3a\b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38.vbs`) |
| **本地原始加密归档路径** | [b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2025-01-30 捕获的 **全库首例老牌强反分析加载器 `SmokeLoader`** 105 KB 跨引擎脚本实样 `Loader.vbs`（`b7bfd0ec`）。脚本借助 `Scripting.FileSystemObject` 在系统 `%TEMP%` 目录动态生成 `c.bat`，并向每一行命令的相邻字符之间插入未定义空变量（**`%jmw%@%jmw%e%jmw%c%jmw%h%jmw%o%jmw%` -> `@echo off`** 及 `!gnozh!` 延迟变量）割裂静态特征，随后调用 `WScript.Shell.Run tempPath & "\c.bat", 1, True` 投放 `SmokeLoader` 并进一步分发窃密器或勒索软件。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`vbs` / `105,631` 字节
- **文件头魔数**：`0x0d0a2020`
- VBS 动态生成空变量割裂批处理实证：`CreateTextFile(tempPath & "\c[.]bat")` + `%jmw%@%jmw%e%jmw%c%jmw%h%jmw%o%jmw%` + `exec.Run tempPath & "\c[.]bat"`。

## 4. 真实诱导与攻击链还原

诱骗双击 `Loader.vbs` -> 写盘 105 KB 重度混淆 `%TEMP%\c.bat` -> 调用 `cmd.exe` 执行还原并加载 `SmokeLoader` -> 反沙箱后下载多款下游凭据窃密载荷。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.vbs` 内 `CreateTextFile` 写出含高频 `%var%` 单字割裂的 `.bat` 并立即 `Shell.Run` 静态 100% 定黑；`HSDR` 阻断 `wscript.exe` 在 `%TEMP%` 释放并执行 `.bat`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本不含任何社工诱骗文案或 UI 密码框（has_pwd_input=false、urls 为空），SG 层无可判定要素，故剔除。
- **落盘二进制精确校验**：`SHA-256 = b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b7bfd0ecc11d4b3a/b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38.vbs)

**实证复核摘要**：该样本为纯文本可读 VBS（printable_ratio=1.0），在 %TEMP% 动态生成并执行经空变量割裂混淆的批处理，属典型 SmokeLoader 风格的加载器/投递器，而非权限诱导或 UI 密码框类诱骗。静态边界为仅依据文本头尾与元数据核验，未完整反混淆 105 KB 批处理载荷，未观测到实际 C2 或落地 URL。

**本地磁盘实测证据锚点**：
- VBS 经 Scripting.FileSystemObject 在 %TEMP% 写出 c.bat，并以 WScript.Shell 的 exec.Run 执行，且通过 cmd /min 重启自身实现跨引擎执行（text_head/text_tail 实测）。
- 批处理行大量插入 %jmw%、%adi% 等空环境变量割裂关键字（如 off/echo/DEFINED Xoal）并配合延迟展开变量二次混淆；sha256 与 MD 一致，printable_ratio=1.0。

**自查纠偏记录（较旧版报告修正项）**：
- 批次归类为[高危权限诱导]，但实测为 Windows VBS→BAT 加载器，无权限诱导话术、无 UI 界面，应改归加载器/投递器子轨。
- ui_pwd_hits 仅含 cvv/bank 字面串且 has_pwd_input=false，无真实密码输入框；urls 为空，未见 C2 或落地域名。
- MD parent_page 指向 MuddyWater 劫持邮箱诱装 Atera/SimpleHelp RMM 战役，与本样本 SmokeLoader-VBS2BAT 家族归属不一致。
<!-- CLAUDE_AUDIT_END -->
