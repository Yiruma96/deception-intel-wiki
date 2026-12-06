---
title: "[sample] macOS_MB_ResightMac_UniversalCppStealer_3fa5c736（本地MB库macOS实样resightmac：811KB C++双架构Ad-Hoc无明文窃密载荷）"
category: 密码框诱导
platform: macOS/Mach-O
family: ResightMac-Stealer
sha256: 3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e
archive_sha256: f5e57bd1222ba51039c761f6311f79f4f4de903e89787c1eeea8c0fd6184601a
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3fa5c736efc543db\3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_credential_and_keychain_stealer
  - macos_unsigned_universal_fat_binary
coercion_mechanisms:
  - fake_mac_utility_resightmac_masquerade
evasion_techniques:
  - 811kb_stripped_cpp_universal_fat
  - adhoc_codesign_resightmac_zero_cleartext
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] macOS_MB_ResightMac_UniversalCppStealer_3fa5c736（本地MB库macOS实样resightmac：811KB C++双架构Ad-Hoc无明文窃密载荷）

> **一句话画像**：本地 MalwareBazaar macOS 恶意库实样 **`resightmac`**（811.0 KB Universal Fat C++，`adhoc=True`、`id=resightmac`）：采用 `libc++` 双架构编译并对全部字符串、弹窗话术与外传域名做高强度隐藏（静态明文关键词零暴露），作为无开发者公证的中型原生窃密载荷配合社工引导在目标终端执行。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `ResightMac-Stealer` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho` / `Universal Fat` / `811,040` 字节 |
| 代码签名链 / CodeSign ID | `Ad-Hoc 临时签名` / `resightmac` |
| 编译器与运行时 / 静态行为命中 | `cpp` / `packed_or_container_payload` |
| 本地解包实体路径 | [3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3fa5c736efc543db/3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3fa5c736efc543db\3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.zip`) |
| 挂载主事件档案 | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实际攻击手法与静态逆向实证

- **中型无明文 C++ 双架构窃密器实证**：在 `169 KB`（`Odyssey`）至 `5.1 MB`（`AMOS`）之间补齐 `811 KB` 中等体积无明文 C++ 实样，进一步量化 2025–2026 macOS 窃密器静态脱敏比例——凸显运行期 `HSDR` 行为监控对静态加密载荷的不可替代性。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_credential_and_keychain_stealer, macos_unsigned_universal_fat_binary`
  - 诱导/胁迫机制：`fake_mac_utility_resightmac_masquerade`
  - 规避与对抗特征：`811kb_stripped_cpp_universal_fat, adhoc_codesign_resightmac_zero_cleartext`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对来自外部下载/终端执行的无公证 Ad-Hoc Universal Fat 高熵 C++ 载荷提升风险权重。
  - **HSDR（高敏行为识别）**：在运行期捕获其调用 `osascript`/原生密码框、读取浏览器 SQLite 与钱包文件及压缩外传，完成动态兜底闭环。
