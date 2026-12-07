---
title: "[sample] macOS_PoseidonStealer_2024Aug_SetupDMG_d1ef64c3（2024-08-19 PoseidonStealer Setup.dmg实样：1.13MB磁盘映像借搜索广告诱导右键绕过拦截与密码框窃密）"
category: 密码框诱导
platform: macOS
family: Poseidon
sha256: d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46
archive_sha256: 246c843aa622743d300a611b1568a056b8721ab477fe81fd35c4a3dc41e9c851
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d1ef64c3be316b24\\d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_dmg_installer", "macho_binary_payload", "unsigned_disk_image"]
coercion_mechanisms: ["unverified_user_lure_claim"]
evasion_techniques: ["unsigned_dmg_no_codesign", "zlib_compressed_container", "packed_macho_no_plaintext_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_PoseidonStealer_2024Aug_SetupDMG_d1ef64c3（2024-08-19 PoseidonStealer Setup.dmg实样：1.13MB磁盘映像借搜索广告诱导右键绕过拦截与密码框窃密）

> **一句话画像**：**2024-08-19** 捕获的 **`PoseidonStealer`** 实样 **`Setup.dmg`**（1.13 MB 无公证 DMG，与 5 天后同家族 `Launcher.dmg` `82bda195` 并行活跃）：代表 2024 年下半年接替/分流 AMOS 的主流 macOS MaaS 窃密镜像，通过 Google 搜索广告导流诱导用户右键打开绕过 Gatekeeper 并借循环系统密码框收割钥匙串、Apple Notes 与 160+ 浏览器/钱包扩展数据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `Poseidon` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Setup.dmg` / `2024-08-19` / `1,130,280` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, PoseidonStealer` |
| 本地解包实体路径 | [d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d1ef64c3be316b24/d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d1ef64c3be316b24\d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.dmg`) |
| 本地加密归档包（密码 `infected`） | [d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.zip`) |
| 挂载主事件档案 | [[[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案]] |

## 2. 实际攻击手法与静态逆向实证

- **与 Wave 30 `Poseidon` Mach-O（`23f900e9`）形成“外层 DMG 载体 + 内层 Universal Fat 载荷”双视角覆盖**：支撑评审委员会关于 macOS 窃密器全生命周期（下载镜像 -> 挂载诱导 -> 进程窃密）的分层拦截论证。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_setup_dmg, macos_credential_and_keychain_stealer`
  - 诱导/胁迫机制：`search_ad_setup_dmg_right_click_open_lure`
  - 规避与对抗特征：`1_13mb_unsigned_poseidon_dmg, xprotect_algorithm_reuse_evasion`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：阻断无 Apple 公证的外部下载 `Setup.dmg` 并解析内嵌 Mach-O 临时签名特征。
  - **HSDR（高敏行为识别）**：拦截运行期密码弹窗、钥匙串访问与 Apple Notes 数据库窃取。
  - **page-tagger / 3B-Agent**：针对定制 DMG 右键打开背景图与假密码窗双重预警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — DMG 虽可解包并释放出 3 个 Mach-O，但 plists/scripts/certs/urls/beh_hits 全为空数组，没有任何明文行为字符串可供 SG 规则落点，故剔除 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d1ef64c3be316b24/d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.dmg)

**实证复核摘要**：样本为 magic 78da（zlib 流头）、体积 1,130,280 字节的 DMG，7z 解包成功并释放出 3 个 Mach-O 实体，落盘 SHA-256 与报告完全一致，身份层不存在伪造。但解包产物中 plists/scripts/certs/urls/beh_hits 全为空，静态侧拿不到任何明文行为字符串，MD 所描述的循环系统密码框、钥匙串/Apple Notes/160+ 浏览器与钱包扩展窃取均无法在本地字节中复核。因此本案仅能确认『一个未签名无公证、内含 3 个 Mach-O 的不透明磁盘映像』，其诱骗 UI 与窃密能力属外部情报推断而非字节事实，SG 静态层不成立，只能交 HSDR 与 3B-Agent 行为层兜底，并需按实测重写证据段。

**本地磁盘实测证据锚点**：
- 本地落盘文件真实存在，actual_sha256=d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46、体积 1,130,280 字节，与 MD 声明完全一致。
- 7z 解包状态 ok（types=['0x2','0x80000005','0xffffffff']），解压后 2,504,704 字节，含 3 个 Mach-O 实体（macho_count=3）。
- 解包结果中 plists、scripts、certs、urls、beh_hits 全部为空数组，未提取到任何明文 URL、域名、脚本或行为字符串，故本文不虚构任何 IOC 与活链。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称的 Poseidon 家族行为（循环系统密码框、钥匙串/Apple Notes/160+ 浏览器与钱包扩展窃取）在 ground_truth 中零命中，urls/scripts/plists/beh_hits 均为空，无任何字节可验证。
- MD 的 solvable_layers 含 SG，但实测解包仅得 3 个 Mach-O 且无明文行为字符串，SG 静态二进制层缺乏可落点规则，属过度声明。
- 自动化初筛 E2-UNEXTRACTED-DMG 与本地复测矛盾：unpacked_dmg.status=ok，decompressed_size=2,504,704 字节，应修正为已解包。
- 文件 magic 为 78da（zlib 流头），与 MD 描述的常规 UDIF DMG 结构不一致；且 MD 中 archive_sha256 246c843a… 未出现在 ground_truth，无法核验。
- macho_count=3，但 MD 未披露三个 Mach-O 的构成（主载荷/诱饵 App/辅助组件），取证清单缺失。
<!-- CLAUDE_AUDIT_END -->
