---
title: "[sample] macOS_MB_CommandBuild_LinkerSigned55554944_Fat_fdcd5d21（本地MB库macOS窃密实样commandbuild：443KB C++双架构Mach-O与commandbuild-55554944链接器临时签名指纹）"
category: 密码框诱导
platform: macOS
family: AMOS-LinkerSigned-Cluster
sha256: fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96
archive_sha256: a9daff7d50c668f8b27202a634aca6fee33800626754ff113ab20db0d885dc1e
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\fdcd5d218a0cc440\\fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_universal_binary", "credential_access_unverified"]
coercion_mechanisms: ["silent_execution_without_verified_user_lure"]
evasion_techniques: ["universal_fat_two_arch_binary", "no_plaintext_strings_or_certs"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] macOS_MB_CommandBuild_LinkerSigned55554944_Fat_fdcd5d21（本地MB库macOS窃密实样commandbuild：443KB C++双架构Mach-O与commandbuild-55554944链接器临时签名指纹）

> **一句话画像**：本地 MalwareBazaar macOS 恶意样本库捕获的 442.8 KB Universal Fat C++ 窃密载荷 `commandbuild`：代码签名槽直接暴露黑产构建名 **`commandbuild-5555494484aea808191c4ee193e897855c89951d`**（与 Wave 30 实测 `AtomicStealer`/`Poseidon`/`Odyssey` 属于同一 `-55554944` 链接器临时签名极简 C++ 窃密谱系），静态全量隐藏明文字符串与 C2，面向双架构 Mac 实施口令与浏览器凭据窃取。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `AMOS-LinkerSigned-Cluster` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96.macho` / `Universal Fat` / `442,752` 字节 |
| 代码签名链 / CodeSign ID | `Ad-Hoc 临时签名` / `commandbuild-5555494484aea808191c4ee193e897855c89951d` |
| 编译器与运行时 / 静态行为命中 | `cpp` / `packed_or_container_payload` |
| 本地解包实体路径 | [fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96.macho](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fdcd5d218a0cc440/fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fdcd5d218a0cc440\fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96.macho`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96.zip`) |
| 挂载主事件档案 | [[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **规模化量化 `-55554944` 链接器临时签名集群**：本样本与 `setup-55554944`、`payload-55554944`、`File-55554944` 构成强统计一致的 2025–2026 macOS MaaS 窃密器构建指纹群，可直接支撑评审委员会关于“静态指纹对黑产 C++ 窃密器家族覆盖率”的实证数据。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_credential_and_keychain_stealer, macos_clickfix_or_dmg_stage2`
  - 诱导/胁迫机制：`fake_terminal_command_build_execution_lure`
  - 规避与对抗特征：`443kb_stripped_cpp_universal_fat, linker_signed_commandbuild_55554944_adhoc`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：针对下载/临时目录中携带 `*-55554944<hex>` 链接器临时签名且命名含 `commandbuild`/`payload`/`setup` 的 C++ Universal Fat 载荷触发高危阻断。
  - **HSDR（高敏行为识别）**：在运行期捕获其派生 `osascript` 隐藏密码框、`dscl` 验密或打包浏览器/钱包文件。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_beh 为空数组，没有解出任何明文字符串或行为命中；bin_certs 也为空，没有签名标识可核；SG 静态层在此不透明载荷上缺乏可验证内容，故剔除 SG 静态层的结论。
- **落盘二进制精确校验**：`SHA-256 = fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fdcd5d218a0cc440/fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96.macho)

**实证复核摘要**：本地字节确认样本为 442,752 字节的 2 架构 Universal Fat Mach-O，但 bin_beh 与 bin_certs 均为空，未解出任何明文字符串、URL、行为命中或签名证书。原报告所称 commandbuild-55554944 链接器签名身份、AMOS 同谱系与 C++ 凭据窃取能力均无法在 ground_truth 中核实。就现有实证而言，只能将其视为不透明双架构二进制，不能据此确认假密码框或任何用户诱骗界面，因此应改判至静默窃密子赛道，并剔除 SG 静态层的结论。

**本地磁盘实测证据锚点**：
- 实样 fdcd5d21...macho 在本地存在，大小为 442,752 字节，magic cafebabe00000002 表明它是含 2 个架构切片的 Universal Fat Mach-O。
- bin_beh 为空数组，未从本地字节解出任何明文字符串或行为命中。
- bin_certs 为空数组，ground_truth 未记录任何签名证书信息。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称样本具有链接器临时签名 commandbuild-5555494484aea808191c4ee193e897855c89951d，并归入 AMOS-LinkerSigned-Cluster 谱系，但 ground_truth 的 bin_certs 为空，因此签名指纹与谱系归属均无法核实。
- 原 MD 称其为 C++ 窃密载荷，并称静态全量隐藏明文字符串与 C2；但实际 bin_beh 为空，没有解出任何字符串，因此 C2 地址与凭据窃取行为均无实证。
- 原 MD 将样本与 ClickFix/DMG 二阶段调用关联，属于推断；ground_truth 中没有任何 URL、脚本或行为命中可以佐证该分发链。
<!-- CLAUDE_AUDIT_END -->
