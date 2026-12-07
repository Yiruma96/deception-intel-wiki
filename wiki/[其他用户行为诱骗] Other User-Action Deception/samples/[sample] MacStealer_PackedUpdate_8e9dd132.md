---
title: "[sample] MacStealer_PackedUpdate_8e9dd132（4.18MB全字符串加密Ad-Hoc伪更新Universal Fat窃密载荷）"
category: 密码框诱导
platform: macOS
family: MacStealer-Generic
sha256: 8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0
first_seen: 2026-05-24
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8e9dd132e044d2d4\\8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.zip"
attack_surface: ["macos_universal_fat_macho", "opaque_native_stealer_payload"]
coercion_mechanisms: ["no_verified_coercion_evidence"]
evasion_techniques: ["universal_fat_binary", "no_plaintext_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 密码框诱导, MacStealer-Generic]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] MacStealer_PackedUpdate_8e9dd132（4.18MB全字符串加密Ad-Hoc伪更新Universal Fat窃密载荷）

> **一句话核心结论**：2026-05-24 捕获的 4.18 MB Universal Fat macOS 窃密载荷 `update`（Ad-Hoc 标识 `setup-5555...`），全文件仅露出 1 条系统动态库明文串，实证 2026 年原生 macOS 窃密器已普遍采用编译期全串加密对抗静态特征库。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0` |
| 威胁家族 / 平台 | **MacStealer-Generic** / macOS |
| 捕获日期（MalwareBazaar） | `2026-05-24` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]] |
| 原始样本名 / 体积 | `update` / `4,186,528` 字节 |
| 本地样本实体路径 | [8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8e9dd132e044d2d4/8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8e9dd132e044d2d4\8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.macho`) |
| 本地加密归档包（密码 `infected`） | [8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **极端静态不可见性**：4,186,528 字节的 Universal Fat（双架构）C++ 二进制仅链接 `libSystem.B.dylib` 与 `libc++.1.dylib`，全文件针对常见窃密关键词扫描仅命中 1 条系统库路径，无任何明文 AppleScript、URL 或钱包路径。
- **典型 Ad-Hoc 随机标识特征**：代码签名段呈 Ad-Hoc 临时签名（`flags=0x2`，identifier `setup-555549445f14d851c0d138df80c8a8be4f09fd96`，无任何 Developer ID 证书链），且文件名伪装成通用软件升级器 `update`。
- **对评审委员会的量化启示**：此类“大体积膨胀 + 全字符串加密 + Ad-Hoc 临时签名”的 macOS 载荷直接印证纯静态特征引擎（`SG` 单层）存在必然盲区，必须依托端侧运行时行为监控（`HSDR`）与弹窗进程归属核验兜底。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 仅可凭 Ad-Hoc `setup-5555...` + 高熵字符串段输出中低置信度可疑评分，无法独立定罪 | 弱辅助（静态盲区） |
| `HSDR` | 运行期解密触发密码弹窗、系统配置探测或浏览器/钥匙串敏感文件访问时实时捕获 | **核心拦截层** |
| `3B-Agent` | 结合落地来源（DMG/假更新页/右键打开引导）完成上下文闭环判定 | **协同命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_software_update_filename`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_binary`, `adhoc_setup_uuid_codesign`, `near_total_compile_time_string_encryption`, `binary_padding_4mb`
- **可解决分层（`solvable_layers`）**：`HSDR`, `SG`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 4.18MB Universal Fat Mach-O 的 bin_beh 与 bin_certs 均为空，没有任何可供 SG 规则匹配的明文行为串或签名元数据，SG 静态层没有附着点，必须剔除。
- **落盘二进制精确校验**：`SHA-256 = 8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8e9dd132e044d2d4/8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.macho)

**实证复核摘要**：该样本确为 4,186,528 字节 Universal Fat Mach-O，落盘文件名与实算哈希一致，实体真实。但静态侧仅能确认文件形态：证书集合与行为串均为空，原报告所述 Ad-Hoc 标识 `setup-5555…`、DMG 假 System Preferences 密码框及钥匙串回传均无法由本样本字节复核。在字符串近乎全加密、静态不可解的前提下，只能将其界定为不透明原生窃密载荷并按行为边界归档，SG 静态层不应计入，样本级诱骗子类应回退为后台窃密载荷而非已证实的假密码框诱导。

**本地磁盘实测证据锚点**：
- 磁盘实体为 4,186,528 字节 Mach-O（magic `cafebabe00000002`，Universal Fat 双架构），实算 SHA-256 `8e9dd132…` 与落盘文件名完全一致，样本真实存在。
- 静态提取结果 `bin_certs=[]`、`bin_beh=[]`：未解析出签名证书、行为字符串或任何 URL，原报告所称 Ad-Hoc 标识、钥匙串窃取与回传行为在字节层无对应证据。
- ground_truth 仅记录该单体文件，未见 DMG 容器或假密码弹窗相关 UI 资源，`[密码框诱导]` 归类只能依赖母事件外部情报而非本样本实测。

**自查纠偏记录（较旧版报告修正项）**：
- E7 对应缺陷：原 MD 将 SG 列为可解层，但 ground_truth 的 bin_beh 为空、无任何明文行为串，SG 静态判定缺乏附着点，属于层级过度声明。
- 原 MD 声称 CodeDirectory 为 Ad-Hoc 标识 `setup-5555…`，但 ground_truth 未提供任何 codesign 标识字段且 bin_certs 为空，该标识无法从实测字节复核。
- 母事件称经 DMG 弹出假 System Preferences 密码框并回传 Telegram，但落盘实体仅为单个 `.macho`，ground_truth 中无 DMG 载体、osascript/UI 文本或网络地址，诱骗链与回传行为均不能由本样本字节证实。
<!-- CLAUDE_AUDIT_END -->
