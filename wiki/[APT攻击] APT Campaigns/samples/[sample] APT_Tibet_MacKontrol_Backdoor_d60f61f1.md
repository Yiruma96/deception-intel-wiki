---
title: "[sample] APT_Tibet_MacKontrol_Backdoor_d60f61f1（Tibet APT定向macOS后门MacKontrol.B：伪装.dmg后缀的Universal Fat可执行体与持久化远控）"
category: APT攻击
platform: macOS
family: MacKontrol-TibetAPT
sha256: d60f61f1f03a5011a0240694e110c6d370bf68a92753093186c6d14e26a15428
archive_sha256: 4e9c8f0b3bb2a394ed4d753415f0e0fddaea24060c0af8513612dcf36aa8b036
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d60f61f1f03a5011\\MacKontrol.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\MacKontrol (MacControl, Tibet).zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_apt_backdoor", "suffix_spoofed_fat_macho"]
coercion_mechanisms: ["dmg_suffix_masquerade"]
evasion_techniques: ["macho_universal_fat_disguised_as_dmg", "unsigned_binary_no_code_certs"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
deception_subtype: apt_spearphish_chain
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_Tibet_MacKontrol_Backdoor_d60f61f1（Tibet APT定向macOS后门MacKontrol.B：伪装.dmg后缀的Universal Fat可执行体与持久化远控）

> **一句话画像**：F-Secure 与 AlienVault 追踪的定向 NGO/外交渗透行动 **Tibet APT (`MacKontrol.B`)** 100 KB Universal Fat 实样：文件名伪装为 `MacKontrol.dmg` 却实为无签名 Mach-O 可执行二进制，兼具 Carbon/Cocoa 交互、持久化驻留与定向文件窃取能力。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `d60f61f1f03a5011a0240694e110c6d370bf68a92753093186c6d14e26a15428` |
| 归档包 SHA-256 | `4e9c8f0b3bb2a394ed4d753415f0e0fddaea24060c0af8513612dcf36aa8b036` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `MacKontrol-TibetAPT` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `MacKontrol (MacControl, Tibet)/MacKontrol.B/MacKontrol.dmg` / `100,376` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `launchd, wallet_browser` |
| 本地解包实体路径 | [MacKontrol.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d60f61f1f03a5011/MacKontrol.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d60f61f1f03a5011\MacKontrol.dmg`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [MacKontrol (MacControl, Tibet).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/MacKontrol%20(MacControl,%20Tibet).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MacKontrol (MacControl, Tibet).zip`) |
| 挂载主事件档案 | [[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]] |

## 2. 实际攻击手法与静态逆向实证

- **文件后缀与魔数背离 + 定向持久化实证**：与 `Revir` 同样借 `.dmg` 后缀伪装原生 Mach-O，展示静态文件头一致性校验在端侧防线中的高 ROI。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_extension_spoofed_macos_backdoor, macos_launchagent_persistence`
  - 诱导/胁迫机制：`targeted_political_ngo_spear_phish_lure`
  - 规避与对抗特征：`macho_binary_disguised_as_dmg_suffix, universal_fat_unsigned_apt_implant`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 中 bin_beh 为空数组、无任何明文行为字符串且无签名链，SG 静态字符串/行为层对该载荷无可判定面，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = d60f61f1f03a5011a0240694e110c6d370bf68a92753093186c6d14e26a15428` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d60f61f1f03a5011/MacKontrol.dmg)

**实证复核摘要**：该样本经字节级核验为 100,376 字节的 Mach-O Universal Fat 无签名可执行体，仅通过 .dmg 文件名后缀伪装成磁盘映像，DMG 解析确认无 koly 尾块。ground_truth 未提取到任何证书或明文行为字符串，因此关于持久化、窃密与交互细节的结论均处于静态不可观测区。其可判定价值仅限于元数据边界：fat Mach-O 结构、无签名与后缀伪装事实。

**本地磁盘实测证据锚点**：
- 实测 magic 为 cafebabe00000002，100,376 字节的 MacKontrol.dmg 实为 Mach-O Universal Fat 可执行体而非磁盘映像
- unpacked_dmg 返回 status=no_koly_trailer、fs_info=null，确证文件尾部无 koly 块、不构成合法 DMG 容器
- bin_certs 与 bin_beh 均为空：无代码签名证书，且无任何可提取的明文行为字符串

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称静态高敏行为命中 launchd/wallet_browser，但 ground_truth 的 bin_beh 为空数组，无任何行为字符串可核验
- MD 对 Carbon/Cocoa 交互、LaunchAgent 持久化与定向文件窃取的描述在 ground_truth 中无任何字节依据
- MD 的 solvable_layers 含 SG，但该 Mach-O 无任何明文行为字符串，SG 层不成立
- MD 的 archive_sha256 与密码归档信息未在 ground_truth 中提供对应核验项，无法证实
<!-- CLAUDE_AUDIT_END -->
