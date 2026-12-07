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
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A + Gatekeeper 侧载拟真：鸿蒙 PC 模拟挂载带背景图的镜像（File.app + Applications 快捷方式拖拽安装），安装后弹假系统密码框，叠加 MASQ_HIDDEN 延迟突袭节奏"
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

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A + Gatekeeper 侧载拟真：鸿蒙 PC 模拟挂载带背景图的镜像（File.app + Applications 快捷方式拖拽安装），安装后弹假系统密码框，叠加 MASQ_HIDDEN 延迟突袭节奏
- **界面诱骗规格（UI 复现要素）**：[实测] 外层 File.dmg 自带背景图（has_bg_image=true），Info.plist 可执行名简化为「File」，内层三份 Mach-O 均 Ad-Hoc 签名 File-555549440243acaf445a3a6b86562a46fdcb1a4a；[同族参考] Odyssey/AMOS 挂载后以正规安装盘视觉引导拖拽入 Applications，随后弹假系统密码框（「macOS 需要你的密码以继续」类文案）；pt_dossier（exact_sha256 精确命中）标注 M1_DMG_GATEKEEPER_LURE 与 MASQ_HIDDEN，但 verbatim_dialogs 为空，逐字文案须按同族参考复现

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 投递 402KB File.dmg（udzo zlib 压缩），双击挂载为 Finder 安装窗口
- Step 2 (身份伪装/绕过): DMG 背景图拟真 + 可执行名「File」，pt_dossier 标注 M1_DMG_GATEKEEPER_LURE——引导右键「打开」/「仍要打开」绕过 Gatekeeper 首次运行拦截
- Step 3 (诱骗界面与交互): [同族动态行为参考] 运行后弹假系统密码框；MASQ_HIDDEN 表明延迟到用户放下戒心后才突袭
- Step 4 (关键系统API/命令调用): 内层 Mach-O 均仅导入 `_system`，经 shell 拉起 osascript 弹窗，无 ObjC 类/方法
- Step 5 (窃密/持久化/外传): [同族动态行为参考] Odyssey/AMOS 家族窃取凭据后回传 C2，字符串加密静态不可见

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- dmg.has_bg_image = true，DMG 解包成功（decompressed_bytes=1398784），plist executable="File"
- 内层 Mach-O CodeDirectory signing_id = "File-555549440243acaf445a3a6b86562a46fdcb1a4a"，adhoc=true，无证书无 Entitlements
- 内层三份切片均仅导入 `_system`，objc_classes/objc_methods 为空，含 x86_64 + arm64 双架构
- pt_dossier match_type=exact_sha256（catalog_id MB-c008，static_signals=MASQ_HIDDEN，attack_patterns=M1_DMG_GATEKEEPER_LURE）

> **静态 vs 动态边界诚实声明**：DMG 结构、背景图、内层签名与 `_system` 导入由本地字节静态证实；运行期假密码框原文因载荷加密不可见，归位依据为 pt_dossier exact_sha256 精确匹配（MASQ_HIDDEN / M1_DMG_GATEKEEPER_LURE）与 Odyssey 家族动态已知行为。
<!-- HARMONYOS_REPRO_END -->
