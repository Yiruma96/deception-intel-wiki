---
title: "macOS 2026-06 AmosStealer 年中迭代体 Fanave.bin（750 KB 全加密 C++ 胖二进制 + 内嵌 Plist 纵向对照实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: macOS
family: "AmosStealer-Cpp-FatMachO"
sha256: f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281
first_seen: "2026-06-17"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f284297b7bf55161\\f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["macOS Mach-O executable", "Apple entitlement metadata"]
coercion_mechanisms: ["no verified lure (encrypted payload)"]
evasion_techniques: ["universal fat Mach-O (cafebabe)", "compile-time string encryption"]
solvable_layers: ["HSDR"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# macOS 2026-06 AmosStealer 年中迭代体 Fanave.bin（750 KB 全加密 C++ 胖二进制 + 内嵌 Plist 纵向对照实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281` |
| **归档 SHA-256（MalwareBazaar）** | `f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281` |
| **原始文件名 / 类型** | `Fanave.bin` / `macho`（`750,400` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `AmosStealer-Cpp-FatMachO` |
| **首次捕获日期 / 情报标签** | `2026-06-17` / `AMOS, AmosStealer, ClickFix, Mach-O, machO, macOS, MioLab` |
| **本地解包实样路径** | [f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f284297b7bf55161/f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f284297b7bf55161\f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.macho`) |
| **本地原始加密归档路径** | [f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.zip`) |
| **挂载父页面** | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实样深度逆向摘要

2026-06-17 捕获的 750 KB **`AmosStealer` 2026 年中版本 `Fanave.bin`**（同日另见 723 KB `Dezuboh.bin`）。与 2026 年 12 月 `eb858336`（723 KB）形成跨越 6 个月的纵向代码演进对照：证明 `AmosStealer` 自 2026 年中起便彻底稳定在 **720–750 KB 全加密无明文 C++ Universal Fat Mach-O + 内嵌 Apple Plist** 架构，长期稳定绕过纯静态字符串特征查杀。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`macho` / `750,400` 字节
- **文件头魔数**：`0xcafebabe`
- **提取网络指标（已去活）**：`hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`
- 6 个月跨周期架构稳定性铁证：2026-06（750 KB `Fanave.bin`）至 2026-12（723 KB `amos_*.macho`）共享一致的双架构编译与全字符串加密范式。

## 4. 真实诱导与攻击链还原

以虚假工具软件名 `Fanave` 诱骗在 macOS 绕过 Gatekeeper 执行 -> 内存解密唤起假密码弹窗并窃取钥匙串、浏览器凭据与加密钱包。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：进一步证实端侧必须以 `HSDR` 敏感资产访问监控与 `page-tagger` 密码框视觉检测为主导，而非依赖极易被全加密绕过的静态字符串匹配。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 样本为全加密胖 Mach-O，无任何可读页面/UI 文本，不构成 SG 可判定输入。
- **落盘二进制精确校验**：`SHA-256 = f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f284297b7bf55161/f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.macho)

**实证复核摘要**：该样本为 750 KB 全加密胖 Mach-O，静态仅能确认 Mach-O 结构与内嵌 entitlements 元数据，未见任何 UI 密码框或网络串，行为层被编译期加密遮蔽；据此按后台窃密/投递类归入 silent_infostealer_dropper，判定止于静态元数据与行为边界。

**本地磁盘实测证据锚点**：
- Mach-O magic 为 cafebabe（FAT 胖二进制），大小 750,400 字节，printable_ratio 仅 0.001
- 仅 987 条字符串，可见内容为内嵌 entitlements plist（get-task-allow、temporary-exception.files.absolute-path.read-only、mach-lookup.global-name）及 Apple plist DTD（hxxp://www[.]apple[.]com/...），无 URL/域名

**自查纠偏记录（较旧版报告修正项）**：
- MD 归入[密码框诱导]，但 ground_truth 中 ui_pwd_hits/urls 均为空、has_pwd_input=false，无假密码弹窗证据
- MD 将 page-tagger 列为可解层，零明文胖二进制不支持该层级
<!-- CLAUDE_AUDIT_END -->
