---
title: "[sample] macOS_AtomicStealer_2026Aug_HelperLinkerSignedFat_c48bd4f6（2026-08-09 AtomicStealer helper实样：setup-55554944链接器Ad-Hoc签名簇+298KB精简C++双架构窃密器）"
category: 密码框诱导
platform: macOS
family: AtomicStealer
sha256: c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69
archive_sha256: 3bb1302bcefa7610e20c19a4ee46bdc62b03ae35b909570b8bf6707685a4ac88
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c48bd4f678a498b9\\c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["macOS Universal Fat Mach-O payload", "opaque binary without static strings"]
coercion_mechanisms: ["no observable user-facing lure in static bytes"]
evasion_techniques: ["stripped or encoded strings", "dual-architecture universal fat binary"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_AtomicStealer_2026Aug_HelperLinkerSignedFat_c48bd4f6（2026-08-09 AtomicStealer helper实样：setup-55554944链接器Ad-Hoc签名簇+298KB精简C++双架构窃密器）

> **一句话画像**：**2026-08-09** 捕获的 `AtomicStealer` 精简 C++ Universal Fat 实样 `helper`（298 KB）：携带典型 Apple 链接器自动生成的 Ad-Hoc 签名指纹 **`setup-55554944b320f5469db13eaaab284373f37ec9aa`**（`55554944` 即 ASCII `UUID` 前缀），通过极简无明文字符串与系统辅助进程名 `helper` 伪装，在用户经假 DMG 或 ClickFix 放行后执行密码收集与钱包外传。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `AtomicStealer` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `helper` / `2026-08-09` / `297,968` 字节 |
| 二进制架构 / 代码签名 ID / 签名状态 | `Universal Fat` / `setup-55554944b320f5469db13eaaab284373f37ec9aa` / `Ad-Hoc 临时签名` |
| 静态行为命中 | `stripped_or_encoded_binary` |
| 本地解包实体路径 | [c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c48bd4f678a498b9/c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c48bd4f678a498b9\c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.macho`) |
| 本地加密归档包（密码 `infected`） | [c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.zip`) |
| 挂载主事件档案 | [[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **跨家族 `-55554944` 链接器 Ad-Hoc 签名族实证**：与本波次同期捕获的 `Poseidon`（`payload-55554944...`）及 `Odyssey`（`File-55554944...`）共享完全一致的 Xcode/ld64 链接器自动临时签名特征，且体积全部压至 168–356 KB 的极简 C++ `libc++` 双架构 Mach-O。
- **静态明文极度精简**：二进制内经过符号剥离与字符串隐藏，单靠静态关键字无法识别其弹窗话术，必须结合签名指纹与动态行为链联防。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_credential_and_keychain_stealer, macos_fake_helper_binary`
  - 诱导/胁迫机制：`generic_helper_setup_binary_camouflage`
  - 规避与对抗特征：`xcode_linker_signed_55554944_adhoc_fingerprint, stripped_cpp_universal_fat_298kb`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在 macOS 下载/临时目录或未公证 DMG 中检出携带 `-55554944` 链接器临时签名却命名为 `helper`/`setup` 的 C++ Universal Fat 可执行文件。
  - **HSDR（高敏行为识别）**：拦截未公证 `helper` 进程启动后发起的 `osascript` 密码框循环、钥匙串读取及压缩打包外传。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 297,968 字节 fat Mach-O 的 bin_beh 为空、无任何明文行为字符串，SG 静态字符串/规则层缺乏可判定输入，只能依赖行为侧。
- **落盘二进制精确校验**：`SHA-256 = c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c48bd4f678a498b9/c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.macho)

**实证复核摘要**：该样本为 297,968 字节双架构 Universal Fat Mach-O helper 载荷；静态取证未提取到证书链或任何明文行为字符串，属编译期剥离后的不透明二进制。原报告所述 Ad-Hoc 链接器签名指纹、精简 C++ 实现及密码/钱包窃取行为均无法由 ground_truth 字节验证，只能作为来源侧家族假设保留。按零信任口径应剔除 SG 静态层，仅在 HSDR/3B-Agent 行为侧讨论其可解性，诱骗形态在本静态边界内不可证实。

**本地磁盘实测证据锚点**：
- 文件 c48bd4f6...macho，297,968 字节，magic cafebabe00000002（nfat_arch=2），为双架构 Universal Fat Mach-O。
- ground_truth bin_certs 与 bin_beh 均为空数组，未提取到证书链及任何明文行为字符串。
- actual_sha256 与文件名一致 c48bd4f678a498b9...21ed69，样本真实落盘。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD声称 Ad-Hoc 链接器签名指纹 setup-55554944b320f5469db13eaaab284373f37ec9aa，但 ground_truth bin_certs 为空且未提供 codesign 字段，该签名标识无法由实测字节验证。
- 原MD声称静态行为命中 stripped_or_encoded_binary 并具备密码收集/钱包外传能力，但 bin_beh 为空数组，无任何明文行为字符串可支撑。
- 原MD将 SG 列为可解层，与该 fat Mach-O 无明文行为字符串的实测边界矛盾。
- 原MD称其为精简 C++ 实现，ground_truth 仅证实 cafebabe 双架构，语言与符号状态无字段可验证。
<!-- CLAUDE_AUDIT_END -->
