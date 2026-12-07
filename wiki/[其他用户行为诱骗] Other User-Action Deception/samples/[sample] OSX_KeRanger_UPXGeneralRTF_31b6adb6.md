---
title: "[sample] OSX_KeRanger_UPXGeneralRTF_31b6adb6（供应链污染Transmission镜像：UPX加壳Mach-O伪装成General.rtf文稿）"
category: 高危权限诱导
platform: macOS
family: OSX.KeRanger
sha256: 31b6adb633cff2a0f34cefd2a218097f3a9a8176c9363cc70fe41fe02af810b9
archive_sha256: 6b592f84ab3121abc7f1111d18886c1819f85476b09759e8afba2088987617aa
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\31b6adb633cff2a0\\inner_extracted\\31b6adb6_General.rtf"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\KeRanger.zip"
attack_surface: ["upx_packed_macho", "rtf_extension_masquerade", "bundled_transmission_dmg"]
coercion_mechanisms: ["trusted_transmission_installer_lure"]
evasion_techniques: ["upx_macho_packing", "rtf_extension_disguise"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.KeRanger]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] OSX_KeRanger_UPXGeneralRTF_31b6adb6（供应链污染Transmission镜像：UPX加壳Mach-O伪装成General.rtf文稿）

> **一句话核心结论**：真实 Objective-See `KeRanger.zip` 实测恶意载荷 `General.rtf`（`31b6adb633cf`，4.26 MB 归档），藏身被入侵的知名下载工具 Transmission 合法签名 DMG 内，实为经 UPX 加壳（`upx[.]sf[.]net`）的 Mach-O 勒索二进制，潜伏 3 天后加密全盘文件。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `31b6adb633cff2a0f34cefd2a218097f3a9a8176c9363cc70fe41fe02af810b9` |
| 归档包 SHA-256 / 体积 | `6b592f84ab3121abc7f1111d18886c1819f85476b09759e8afba2088987617aa` / `4,264,173` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.KeRanger** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX.KeRanger混入带合法开发者签名的Transmission官方磁盘映像绕过Gatekeeper加密勒索案]] |
| 归档内核心路径 | `KeRanger/General.rtf` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `packed_or_minimal_static_strings` |
| 本地实体归档路径（密码 `infect3d`） | [KeRanger.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/31b6adb633cff2a0/inner_extracted/31b6adb6_General.rtf) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\31b6adb633cff2a0\inner_extracted\31b6adb6_General.rtf`) |

## 2. 实测逆向证据与攻击手法剖析

- **文稿后缀 + UPX 加壳双重伪装**：名为 `General.rtf` 的资源文件实为 x86_64 Mach-O 且经 UPX 压缩（动态库路径被压缩变形），混入合法签名的官方安装包绕过 Gatekeeper。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_supply_chain_trojanized_dmg`, `macos_ransomware`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`official_transmission_dmg_supply_chain_trust`
- **对抗规避手法（`evasion_techniques`）**：`rtf_filename_macho_camouflage`, `upx_macho_packing`, `72h_delayed_encryption_timer`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — General.rtf 实为 UPX 加壳的 64 位 Mach-O，beh_hits 为空、仅存 UPX 加载器串与 hxxp://upx[.]sf[.]net，缺乏可解析明文语义，故不应标注 SG。
- **落盘二进制精确校验**：`SHA-256 = 31b6adb633cff2a0f34cefd2a218097f3a9a8176c9363cc70fe41fe02af810b9` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/31b6adb633cff2a0/inner_extracted/31b6adb6_General.rtf)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：General.rtf 实为 139,264 字节的 64 位 Mach-O，文本段含 UPX! 标记且仅暴露 hxxp://upx[.]sf[.]net，行为串为空，属 UPX 加壳的不透明二进制；同包 Transmission-2.90.dmg 构成供应链投递载体。静态字节只能证明“RTF 名义后缀 + 可执行 Mach-O + UPX 壳”的结构伪装，勒索加密、72 小时计时等运行时行为无法由 ground_truth 验证，签名与具体 CPU 架构亦缺字段支撑。因此该样本的 SG 静态层不成立，应仅保留 HSDR/3B-Agent 行为观测，并按“加壳载荷（家族勒索属性待行为确认）”口径重写。

**本地磁盘实测证据锚点**：
- 解包 zip 共 3 项：KeRanger/General.rtf（139,264 字节）、KeRanger/readme.txt、KeRanger/Transmission-2.90.dmg（5,213,026 字节）；General.rtf 的 SHA-256 为 31b6adb6…，魔数 cffaedfe 表明其为 64 位 Mach-O 而非真正的 RTF 文档。
- 该二进制 text_head 含 __PAGEZERO/__TEXT/__LINKEDIT 与 UPX! 标记，唯一可见 URL 为 hxxp://upx[.]sf[.]net，beh_hits 与 certs 均为空，符合 UPX 加壳不透明样本特征。
- 同包 Transmission-2.90.dmg 魔数为 425a6831（bzip2 压缩的 DMG 容器），大小 5,213,026 字节，说明载荷寄生于安装镜像同包投递。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告将架构定为 x86_64 并称无签名 id=N/A：ground_truth 仅给出魔数 cffaedfe（64 位 Mach-O）与空 certs，无 CPU 类型与签名链字段，架构及签名状态无法验证。
- 原报告称“72 小时延迟加密计时器”：UPX 加壳且 beh_hits 为空，字节中无计时或加密相关明文，应删除或降级为家族背景描述。
- 原报告将 SG 列为可解层：该样本已加壳且无行为字符串，应剔除 SG，仅保留 HSDR/3B-Agent。
- 原报告称归档体积 4,264,173 字节：ground_truth 未提供归档总大小，且包内 Transmission-2.90.dmg 单项即 5,213,026 字节（bzip2 压缩容器，难以再压缩），该体积口径存疑。
- 目录归类为高危权限诱导，但字节层面未见权限申请或提权诱骗 UI，实为供应链投递的加壳载荷。
<!-- CLAUDE_AUDIT_END -->
