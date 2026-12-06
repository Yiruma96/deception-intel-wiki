---
title: "[sample] macOS_AtomicStealer_2026Aug_HelperLinkerSignedFat_c48bd4f6（2026-08-09 AtomicStealer helper实样：setup-55554944链接器Ad-Hoc签名簇+298KB精简C++双架构窃密器）"
category: 密码框诱导
platform: macOS/Mach-O
family: AtomicStealer
sha256: c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69
archive_sha256: 3bb1302bcefa7610e20c19a4ee46bdc62b03ae35b909570b8bf6707685a4ac88
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c48bd4f678a498b9\c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - macos_credential_and_keychain_stealer
  - macos_fake_helper_binary
coercion_mechanisms:
  - generic_helper_setup_binary_camouflage
evasion_techniques:
  - xcode_linker_signed_55554944_adhoc_fingerprint
  - stripped_cpp_universal_fat_298kb
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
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
