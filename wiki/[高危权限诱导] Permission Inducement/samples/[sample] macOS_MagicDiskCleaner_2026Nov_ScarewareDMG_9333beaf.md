---
title: "[sample] macOS_MagicDiskCleaner_2026Nov_ScarewareDMG_9333beaf（2026-11-10 最新假磁盘清理实样Magic Disk Cleaner 5.0.2.dmg：6.63MB无公证DMG诱骗开启磁盘权限与凭据窃密）"
category: 高危权限诱导
platform: macOS
family: FakeCleaner-MagicDisk
sha256: 9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b
archive_sha256: 174a8ad34f3e7aeeea0637aa4b11c154af99315df14290eb5f882a8014464572
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9333beaf83988db3\\9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_dmg_container", "opaque_lzfse_payload"]
coercion_mechanisms: ["unverified_cleaner_scareware_lure"]
evasion_techniques: ["lzfse_compressed_blocks_block_static_extraction", "hash_only_filename_no_original_metadata"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Advanced Mac Cleaner借虚假系统故障诱导安装并故意报出数百项虚构风险恐吓用户付费解锁案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Advanced Mac Cleaner借虚假系统故障诱导安装并故意报出数百项虚构风险恐吓用户付费解锁案.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_MagicDiskCleaner_2026Nov_ScarewareDMG_9333beaf（2026-11-10 最新假磁盘清理实样Magic Disk Cleaner 5.0.2.dmg：6.63MB无公证DMG诱骗开启磁盘权限与凭据窃密）

> **一句话画像**：**2026-11-10**（近一个月内）捕获的最新假磁盘清理工具实样 **`Magic Disk Cleaner 5.0.2.dmg`**（6.63 MB 无公证 DMG）：通过专业化命名与版本号 `5.0.2` 降低戒心，利用用户清理存储空间的刚需自然顺理成章地引导开放 `Full Disk Access` 或输入管理员密码，实为高敏隐私越权/窃密载体。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeCleaner-MagicDisk` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Magic Disk Cleaner 5.0.2.dmg` / `2026-11-10` / `6,633,192` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9333beaf83988db3/9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9333beaf83988db3\9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.dmg`) |
| 本地加密归档包（密码 `infected`） | [9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.zip`) |
| 挂载主事件档案 | [[[事件] Advanced Mac Cleaner借虚假系统故障诱导安装并故意报出数百项虚构风险恐吓用户付费解锁案]] |

## 2. 实际攻击手法与静态逆向实证

- **磁盘清理刚需作为 TCC 完全磁盘访问最自然的社工借口**：相比聊天或视频应用索要全盘访问容易引发警觉，清理工具以“扫描清理大文件”为由骗取 FDA 的成功率极高，必须依赖公证信誉校验与越权读取敏感目录（Keychain/Chrome/Wallet）的行为拦截区分良性工具。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_disk_cleaner_dmg, macos_tcc_full_disk_access_coercion`
  - 诱导/胁迫机制：`disk_space_cleanup_5_0_2_utility_lure`
  - 规避与对抗特征：`6_63mb_unsigned_cleaner_dmg_nov2026, polished_versioned_utility_name`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截无 Apple 公证且来自非 App Store 渠道的假磁盘清理 DMG。
  - **HSDR（高敏行为识别）**：即使清理工具获批磁盘访问，严格拦截其读取 `login.keychain-db`、浏览器密码库与加密钱包文件（严格守住良性清理工具 FPR `< 1%` 边界）。
  - **3B-Agent**：核验清理工具的开发者公证身份并在高敏弹窗处提示。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该 DMG 因不支持的压缩块（含 0x80000007 疑似 LZFSE）解包失败，未取得内部文件系统或任何明文字节/行为字符串，SG 静态层在本轮不可达，故诚实剔除。
- **落盘二进制精确校验**：`SHA-256 = 9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9333beaf83988db3/9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.dmg)

**实证复核摘要**：该样本为 6.63MB 的 macOS DMG 磁盘映像，磁盘实体存在且实测 SHA-256 与文件名一致；因采用不受支持的压缩块（疑似 LZFSE），解包失败，未能取得内部文件系统与任何明文内容。原报告所述假磁盘清理诱骗、Full Disk Access 权限诱导及凭据窃密，均超出 ground_truth 可验证范围，只能作为待证线索而非既成事实。静态分析边界止于 UDIF 容器元数据，SG 层不可达；建议在 macOS hdiutil 等可解包环境中复现后再对诱骗话术与行为定性，当前仅以 HSDR/3B-Agent 语义层维持该样本的归类。

**本地磁盘实测证据锚点**：
- 本地磁盘存在该 DMG 实体，实测大小 6,633,192 字节，实际 SHA-256 为 9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b，与文件名一致。
- 文件头 magic 为 62 76 78 6e（UDIF 压缩块），解包器返回不支持压缩类型 0x2 / 0x80000007 / 0xffffffff，未产出文件系统镜像（fs_info 为 null）。
- 除容器级元数据（存在性、体积、哈希、magic）外，无任何可验证的明文字符串、签名链或网络 IOC。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 以确定性口吻断言『诱导开放 Full Disk Access / 管理员密码』与『凭据窃密载体』，但 ground_truth 未提供任何解包字节、字符串或行为证据支撑该结论。
- 原 MD 标题与正文引用原始文件名『Magic Disk Cleaner 5.0.2.dmg』与捕获时间 2026-11-10，而 ground_truth 仅给出哈希型文件名与字节数，无原始文件名、捕获时间字段可核。
- 原 MD 表述『实样已永久解包落盘』，但 ground_truth 明确 unpacked_dmg.status 为 unsupported_compression:['0x2','0x80000007','0xffffffff']、fs_info 为 null，实际未取得任何解包产物。
- 原 MD 声称『无代码签名 / 未公证镜像』，ground_truth 未包含 codesign 或公证校验结果，签名状态未经验证。
- archive_sha256 与本地加密归档包路径未在 ground_truth 中出现，无法交叉核验。
<!-- CLAUDE_AUDIT_END -->
