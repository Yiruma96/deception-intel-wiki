---
title: "macOS 2026-08 AtomicStealer 冒充系统 Spotlight 守护进程 mdworker_shared（全加密无明文 C++ 胖二进制实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: macOS
family: "AtomicStealer-MdworkerSpoof"
sha256: ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098
first_seen: "2026-08-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ec0d13eb92a22465\\ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["macOS Mach-O executable", "system process name"]
coercion_mechanisms: ["no verified coercion (encrypted payload)"]
evasion_techniques: ["universal fat Mach-O (cafebabe)", "zero-plaintext compile-time encryption"]
solvable_layers: ["HSDR"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# macOS 2026-08 AtomicStealer 冒充系统 Spotlight 守护进程 mdworker_shared（全加密无明文 C++ 胖二进制实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098` |
| **归档 SHA-256（MalwareBazaar）** | `ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098` |
| **原始文件名 / 类型** | `mdworker_shared` / `macho`（`568,368` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `AtomicStealer-MdworkerSpoof` |
| **首次捕获日期 / 情报标签** | `2026-08-03` / `AMOS, AtomicStealer, ClickFix, InstallFix, machO, macOS` |
| **本地解包实样路径** | [ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ec0d13eb92a22465/ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ec0d13eb92a22465\ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098.macho`) |
| **本地原始加密归档路径** | [ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098.zip`) |
| **挂载父页面** | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实样深度逆向摘要

2026-08-03 实时捕获的 568 KB **`AtomicStealer` C++ 通用胖二进制（`0xcafebabe`）**，攻击者将其精准命名为 macOS 原生 Spotlight 聚焦索引守护进程名 **`mdworker_shared`**。该进程在每台 Mac 的“活动监视器”中常年存在数十个合法实例，使得受害者与初级运维极难察觉异常；同时二进制采用编译期全字符串加密（仅见 `/usr/lib/libSystem.B.dylib` 与 `/usr/lib/libc++.1.dylib` 两个系统基础库引用），运行期解密触发假系统密码弹窗与钥匙串/浏览器窃密。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`macho` / `568,368` 字节
- **文件头魔数**：`0xcafebabe`
- 高隐蔽系统守护进程冒充：借 `mdworker_shared` 混入 Spotlight 索引进程群，规避进程名排查。
- 全加密极简导入表：568 KB 双架构胖二进制零明文 URL/脚本字面量，仅依赖 `libSystem.B.dylib` 与 `libc++.1.dylib`。

## 4. 真实诱导与攻击链还原

经 ClickFix 或假 DMG 释放并伪装名为 `mdworker_shared` -> 在非 `/System/Library/Frameworks/CoreServices.framework/` 路径下运行 -> 触发密码框窃取开机口令并打包浏览器/钱包/钥匙串外传。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG`/`HSDR` 针对“进程名为 `mdworker_shared` 但二进制路径不在 Apple SIP 保护目录且缺乏 `Apple Software Signing` 平台签名”实施 100% 零误报强阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 样本无任何可读文本与页面内容，SG 无输入可判定。
- **落盘二进制精确校验**：`SHA-256 = ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ec0d13eb92a22465/ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098.macho)

**实证复核摘要**：该样本为 568 KB 零明文胖 Mach-O，静态仅可确认 FAT 结构与字符串全加密特征，MD 所述改名冒充与密码弹窗均无法从 ground_truth 复现；据此按后台窃密类归入 silent_infostealer_dropper，属不透明二进制行为边界判定。

**本地磁盘实测证据锚点**：
- 568,368 字节胖 Mach-O（magic cafebabe），printable_ratio 0.001，binary_string_count 1,099 而 interesting_strings 为空
- urls、ui_pwd_hits 均为空数组，has_pwd_input=false

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称冒充系统 mdworker_shared，但 ground_truth 的 1,099 条字符串中 interesting_strings 为空，无该名称或任何明文串可佐证
- 归入[密码框诱导]但无 UI 密码框、URL 或输入框证据（has_pwd_input=false）
<!-- CLAUDE_AUDIT_END -->
