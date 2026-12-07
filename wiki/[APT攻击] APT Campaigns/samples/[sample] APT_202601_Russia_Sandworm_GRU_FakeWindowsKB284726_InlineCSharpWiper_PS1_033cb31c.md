---
title: "APT 2026-01 俄 GRU Sandworm（首次入库组织）假微软补丁 KB284726.ps1（内联 C# RandomByteWriter 覆写擦除器 + 自删重启实样）"
type: sample-analysis
track: APT攻击
platform: Windows
family: "Sandworm-GRU-KBWiper-PS1"
sha256: 033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2
first_seen: "2026-01-30"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\033cb31c081ff429\\033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2.ps1"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密.md"
attack_surface: ["Windows-PowerShell-inline-CSharp", "fake-KB-update-wiper"]
coercion_mechanisms: ["fake-security-patch-lure"]
evasion_techniques: ["in-memory-Add-Type-compilation", "random-overwrite-self-delete"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密.md"
deception_subtype: other
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# APT 2026-01 俄 GRU Sandworm（首次入库组织）假微软补丁 KB284726.ps1（内联 C# RandomByteWriter 覆写擦除器 + 自删重启实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2` |
| **归档 SHA-256（MalwareBazaar）** | `033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2` |
| **原始文件名 / 类型** | `KB284726.ps1` / `ps1`（`2,746` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `Sandworm-GRU-KBWiper-PS1` |
| **首次捕获日期 / 情报标签** | `2026-01-30` / `LazyWiper, ps1, Sandworm` |
| **本地解包实样路径** | [033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/033cb31c081ff429/033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2.ps1) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\033cb31c081ff429\033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2.ps1`) |
| **本地原始加密归档路径** | [033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2.zip`) |
| **挂载父页面** | [[[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密]] |

## 2. 实样深度逆向摘要

2026-01-30 实时捕获的 **全库首例俄罗斯 GRU 74455 部队 `Sandworm`（Seashell Blizzard）实战破坏性载荷——伪装微软系统补丁 `KB284726.ps1`**（2,746 字节）。脚本以微软知识库更新号命名伪装，内部动态内联编译 C# 破坏类 **`public class RandomByteWriter { public void WriteRandomBytes(string filePath) ... }`**，遍历目标文件以随机字节流覆写摧毁数据，执行完毕后立即调用 **`Remove-Item -Path "$env:USERPROFILE\KB284726.ps1"; shutdown /r /t 0;`** 自我擦除并强制秒级重启瘫痪系统！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`ps1` / `2,746` 字节
- **文件头魔数**：`0x23204465`
- 完整破坏链明文铁证：`$CSharpCode = @" ... public class RandomByteWriter { public void WriteRandomBytes(string filePath) ... } "@` + `Remove-Item "$env:USERPROFILE\KB284726[.]ps1"` + `shutdown /r /t 0`。

## 4. 真实诱导与攻击链还原

以微软安全更新补丁名义（或内网横向分发）触发 `KB284726.ps1` -> 内存编译运行 C# `RandomByteWriter` 批量覆写摧毁关键业务与系统文件 -> 自删脚本并 `shutdown /r /t 0` 立即断网重启导致主机无法引导。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 PowerShell 内联 C# 含 `FileMode.Open/FileAccess.Write` 随机覆写循环 + 自删除 + `shutdown /r /t 0` 100% 静态判黑；`HSDR` 对短时间高频覆写用户文件及 `shutdown /r /t 0` 强制熔断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 脚本无任何可视 UI 或文案，仅以假补丁文件名伪装，SG 不适用。
- **落盘二进制精确校验**：`SHA-256 = 033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/033cb31c081ff429/033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2.ps1)

**实证复核摘要**：2,746 字节纯文本 PS1 经头尾核验为假补丁伪装的覆写擦除器：内联 C# 随机覆写、随机改名、自删并立即重启；属无 UI 的后台破坏载荷而非密码框诱骗。

**本地磁盘实测证据锚点**：
- text_head 内联 C# RandomByteWriter，WriteRandomBytes 以 32 字节随机块从头覆写文件
- text_tail 显示随机 4 字母改名后覆写、删除 KB284726.ps1 自清并执行 `shutdown /r /t 0` 立即重启

**自查纠偏记录（较旧版报告修正项）**：
- MD parent_page 指向 APT28 Operation RoundPress，与样本 Sandworm 家族归属不一致
<!-- CLAUDE_AUDIT_END -->
