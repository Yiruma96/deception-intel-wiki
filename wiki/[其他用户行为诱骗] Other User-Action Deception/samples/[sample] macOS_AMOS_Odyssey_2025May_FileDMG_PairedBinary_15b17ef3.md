---
title: "[sample] macOS_AMOS_Odyssey_2025May_FileDMG_PairedBinary_15b17ef3（2025-05-12 AMOS/Odyssey同日配对File.dmg实样：402KB外层DMG与Wave 30同日169KB Odyssey File内核形成镜像-载荷完整配对）"
category: 密码框诱导
platform: macOS
family: Odyssey-AMOS
sha256: 15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7
archive_sha256: 14ff22a41023172bfe52ec479b6f0f53dc58bcdfedc021fbeb0c2a597a0632a1
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\15b17ef342a4f873\\15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_dmg_delivery", "macho_app_bundle"]
coercion_mechanisms: ["unverified_file_dmg_lure"]
evasion_techniques: ["udzo_zlib_dmg_packing", "no_embedded_certs"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_AMOS_Odyssey_2025May_FileDMG_PairedBinary_15b17ef3（2025-05-12 AMOS/Odyssey同日配对File.dmg实样：402KB外层DMG与Wave 30同日169KB Odyssey File内核形成镜像-载荷完整配对）

> **一句话画像**：**2025-05-12** 捕获的 **`AmosStealer / Odyssey`** 外层容器实样 **`File.dmg`**（402.2 KB 无公证 DMG）：与本库 Wave 30 在**完全同一天（`2025-05-12`）**捕获并逆向的 169 KB `Odyssey` 双架构 C++ Mach-O 实样 `File`（`59c00aab`，`id=File-555549440243acaf4...`）精准形成**“外层 402 KB `File.dmg` 镜像 <-> 内层 169 KB `File` 剥离双架构载荷”的一对一完整配对实证**。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `Odyssey-AMOS` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `File.dmg` / `2025-05-12` / `402,210` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `AmosStealer, dmg, Odyssey` |
| 本地解包实体路径 | [15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/15b17ef342a4f873/15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\15b17ef342a4f873\15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.dmg`) |
| 本地加密归档包（密码 `infected`） | [15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.zip`) |
| 挂载主事件档案 | [[[事件] Poseidon与Odyssey与Banshee盗用XProtect加密算法及Apple公证签名macOS窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **同日外层 DMG 与内层 Mach-O 完美配对**：清晰量化了从下载挂载（`SG` 拦截 402 KB 无公证 `File.dmg`）到执行窃密（`HSDR` 拦截 169 KB 无明文 `File` 二进制）的双层纵深防御衔接。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_file_dmg_container, macos_credential_and_keychain_stealer`
  - 诱导/胁迫机制：`generic_file_dmg_document_disguise_lure`
  - 规避与对抗特征：`402kb_unsigned_file_dmg_wrapping_169kb_fat_binary, same_day_may2025_odyssey_campaign_pair`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：阻断无公证且以泛化文档名 `File.dmg` 交付的 402 KB 镜像，同时识别内层 `File-55554944*` 临时签名。
  - **HSDR（高敏行为识别）**：在运行期捕获其弹出密码框与窃取钥匙串/浏览器凭据。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 解包后仅有 plist 与 3 个 Mach-O 等结构元数据，scripts/urls/certs 为空且无明文行为字符串，SG 无内容可检，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/15b17ef342a4f873/15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.dmg)

**实证复核摘要**：本地字节核验确认该 402,210 字节文件为可解包的 UDZO DMG，解压后 1,398,784 字节，plist 的 CFBundleExecutable 为 File 并含 3 个 Mach-O，但 scripts、urls、certs 均为空，除 Apple plist DTD 外无任何行为字符串。原报告关于「同日 169KB Odyssey 双架构 C++ File 二进制完整配对」以及凭据/钥匙串窃取能力的叙述，均无法在 ground_truth 中获得字节级佐证。静态可解范围仅限容器与应用包结构元数据，行为归属须交由 HSDR/3B-Agent 或动态分析，故剔除 SG 并按实证重写。

**本地磁盘实测证据锚点**：
- 磁盘实样 402,210 字节，SHA-256 与文件名一致（15b17ef3…803d7），magic 78da 表明为 zlib/UDZO 压缩的 DMG 容器。
- DMG 解包成功，解压后 1,398,784 字节，plist 中 CFBundleExecutable 为 File，含 3 个 Mach-O，scripts/urls/certs 均为空。
- beh_hits 仅命中 hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd 这一 plist DTD 声明，未发现 C2 或窃密明文。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称外层 402KB DMG 与同日 169KB Odyssey 双架构 C++ File 二进制形成「一对一完整配对」，但 ground_truth 仅显示 3 个 Mach-O 与 CFBundleExecutable=File，无内层文件大小、架构、哈希或 59c00aab 的字节佐证，配对结论不可验证。
- 原 MD 将样本定性为 macOS 凭据与钥匙串窃取器，但解包结果 scripts=[]、urls=[]、certs=[]，beh_hits 仅一条 Apple plist DTD 地址，未发现任何窃密行为字符串。
- 初筛标记 E2-UNEXTRACTED-DMG 与实测 DMG 已成功解包（status ok，解压 1,398,784 字节）相矛盾，说明初筛标记已过期。
<!-- CLAUDE_AUDIT_END -->
