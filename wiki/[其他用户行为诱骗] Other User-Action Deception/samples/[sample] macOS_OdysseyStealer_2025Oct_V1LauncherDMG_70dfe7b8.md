---
title: "[sample] macOS_OdysseyStealer_2025Oct_V1LauncherDMG_70dfe7b8（2025-10-13 OdysseyStealer v1 Launcher.dmg实样：285KB无公证极简DMG容器配合假验证与密码框窃密）"
category: 密码框诱导
platform: macOS
family: Odyssey
sha256: 70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47
archive_sha256: dfb3d542734b038c7cd58a5046fc3e4331bb7fff21d23a6f7f501ca510d8bae7
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\70dfe7b8c2b45016\\70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_dmg_multi_macho_container", "stealer_delivery_unverified"]
coercion_mechanisms: ["unverified_launcher_social_lure"]
evasion_techniques: ["minimal_285kb_dmg", "zlib_compressed_chunks", "no_embedded_certificates"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] macOS_OdysseyStealer_2025Oct_V1LauncherDMG_70dfe7b8（2025-10-13 OdysseyStealer v1 Launcher.dmg实样：285KB无公证极简DMG容器配合假验证与密码框窃密）

> **一句话画像**：**2025-10-13** 捕获的 **`OdysseyStealer v1`** 实样 **`Launcher.dmg`**（284.8 KB 无公证 DMG）：与 Wave 30 捕获的 `Odyssey` 169 KB 极简 C++ Universal Fat 内核（`59c00aab`）精准印证外层 285 KB 轻型 DMG 容器包裹 169 KB 剥离 C++ 双架构窃密体的工业化封装比例，面向搜索广告与 ClickFix 渠道批量分发。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `Odyssey` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Launcher.dmg` / `2025-10-13` / `284,770` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, macOS, OdysseyStealer, v1` |
| 本地解包实体路径 | [70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/70dfe7b8c2b45016/70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\70dfe7b8c2b45016\70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.dmg`) |
| 本地加密归档包（密码 `infected`） | [70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.zip`) |
| 挂载主事件档案 | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实际攻击手法与静态逆向实证

- **精准匹配“285 KB 外层 DMG -> 169 KB 双架构核心”的工业封装模型**：并与同批 `PoseidonStealer` `Launcher.dmg`（`82bda195`，325 KB）共用相同文件名 `Launcher.dmg`，反映俄罗斯语系 macOS MaaS 生态高度趋同的构建模板。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_launcher_dmg, macos_credential_and_keychain_stealer`
  - 诱导/胁迫机制：`generic_launcher_dmg_gatekeeper_bypass_lure`
  - 规避与对抗特征：`285kb_minimal_odyssey_v1_dmg, generic_launcher_filename_reuse`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截无公证、不足 500 KB 且命名为 `Launcher.dmg` 的下载镜像。
  - **HSDR（高敏行为识别）**：阻断镜像内双架构无明文载荷在运行期弹出系统密码框并读取钥匙串与浏览器凭据。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — DMG 解包后仅见 3 个 Mach-O，plists、scripts、certs、urls、beh_hits 全为空，无可提取的假验证或密码框文本特征，SG 静态层不成立。
- **落盘二进制精确校验**：`SHA-256 = 70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/70dfe7b8c2b45016/70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.dmg)

**实证复核摘要**：本地实样为 284,770 字节的 zlib 压缩 DMG（magic 78 da，解包块类型含 0x80000005），解包后文件系统 1,255,424 字节、内含 3 个 Mach-O，但 plists、scripts、certs、urls、beh_hits 全为空。原报告关于“假验证与密码框窃密”的叙事在 ground_truth 中无任何字节级支撑，内层 169KB 内核的交叉引用亦未获哈希验证。按零信任口径只能确认其为携带多 Mach-O 载荷的极简 DMG 容器，应归入无已验证 UI 诱骗的静默窃密投递子轨，SG 静态层剔除。

**本地磁盘实测证据锚点**：
- 实样落盘 284,770 字节，actual_sha256 与文件名一致（70dfe7b8…5ddc47）。
- magic 78 da 为 zlib 流，解包块类型含 0x80000005（zlib 压缩块），解压后文件系统 1,255,424 字节。
- 解包结果仅含 3 个 Mach-O；plists、scripts、certs、urls、beh_hits 均为空。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD宣称“假验证与密码框窃密”，但 ground_truth 的 beh_hits、plists、scripts、urls 均为空，无任何假密码弹窗或验证 UI 的静态证据。
- 原MD将内层载荷交叉引用为 169KB C++ Universal Fat 内核（59c00aab），但 ground_truth 仅显示 macho_count=3，未提供内层哈希或架构，无法核实。
- 原MD宣称“无公证镜像”，ground_truth 的 certs=[] 仅表明未发现内嵌证书，未提供公证或签名校验结果。
- 自动化初筛标记 E2-UNEXTRACTED-DMG 与实测 unpacked_dmg status=ok（decompressed_size=1,255,424）相矛盾。
<!-- CLAUDE_AUDIT_END -->
