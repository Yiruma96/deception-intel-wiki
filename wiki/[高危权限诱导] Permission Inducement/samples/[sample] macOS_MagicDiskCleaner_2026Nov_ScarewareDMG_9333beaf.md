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
deception_subtype: macos_tcc_permission_abuse
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为2B·过权索取全盘访问"
harmony_demo_mapping: "黑2B：ArkUI 还原「Magic Disk Cleaner」磁盘清理主界面 → 虚假扫描后弹出「立即授权深度扫描」→ 触发鸿蒙等价的全盘文件访问授权（ohos.permission.ACCESS_USER_FULL_DISK 或文件管理全量访问能力）；可叠加黑3 的「冷启动假磁盘报错 → 跳转设置页」作为同族补充"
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

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2B·过权索取全盘访问`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2B：ArkUI 还原「Magic Disk Cleaner」磁盘清理主界面 → 虚假扫描后弹出「立即授权深度扫描」→ 触发鸿蒙等价的全盘文件访问授权（ohos.permission.ACCESS_USER_FULL_DISK 或文件管理全量访问能力）；可叠加黑3 的「冷启动假磁盘报错 → 跳转设置页」作为同族补充
- **界面诱骗规格（UI 复现要素）**：[同族参考，无静态字节] 窗口载体：双击挂载一个无公证 DMG 后出现的应用图标；标题伪装：Magic Disk Cleaner 5.0.2，图标仿 macOS 磁盘工具，使用拟物化硬盘加闪电或扫帚的造型；逐字文案（取自 FakeCleaner 与 Advanced Mac Cleaner 家族同族行为，非本样本字节）：首屏「发现 37 项系统垃圾与磁盘错误」→ 扫描进度条 →「您的 Mac 存在严重风险，请立即修复」→ 按钮为「Scan」「Clean Now」「Fix All」，其中关闭按钮延迟出现或置灰 → 付费墙「升级到 Pro 以移除全部威胁」。授权引导页描述仿系统「需要访问您的磁盘以完成深度清理」，按钮为「打开系统设置」「允许」

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 6.63MB 无公证 DMG 以「Magic Disk Cleaner 5.0.2」名义分发，双击挂载后显示应用图标，诱导用户拖拽安装并首次运行（无签名、无 Apple 公证，需用户右键打开，这一步即构成 Gatekeeper 点击绕过）
- Step 2 (身份伪装/绕过): 应用命名与图标冒充正规磁盘清理与优化工具，利用「系统垃圾、磁盘错误」的恐惧心理建立可信度；DMG 采用 LZFSE 压缩块以逃避静态体积与字符串筛选
- Step 3 (诱骗界面与交互): 展示虚假扫描结果（数百项虚构的垃圾或风险项）以恐吓用户，再以「深度扫描需要磁盘完全访问」为由弹出授权引导（[同族参考]）
- Step 4 (关键系统API/命令调用): 引导用户前往系统设置的「完全磁盘访问」或「文件和文件夹」面板（[同族参考] x-apple.systempreferences:com.apple.preference.security 跳转；具体 API 因 LZFSE 不可见），部分变体同时以 TCC 查询判断授权状态
- Step 5 (窃密/持久化/外传): 获得磁盘读取能力后收集用户文件与凭据信息，并以付费激活为名索取支付信息或外传数据（[同族参考]；C2 域名与上传路径因压缩块无法静态还原）

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- sha256=9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b，与档案记录一致，文件在盘可复核
- size=6,633,192 字节，单个 DMG 容器
- dmg.status=unsupported:['0x80000007']，decompressed_bytes=0，plists、scripts、inner_machos、dmg_strings 全部为空 —— 证实内层为 LZFSE 压缩块，静态不可展开
- deep_gt.macho=null（未提取到可分析的 Mach-O，签名与 Entitlements 均无静态证据）

> **静态 vs 动态边界诚实声明**：本地字节只能证实一个 6.63MB 的 LZFSE（0x80000007）压缩 DMG 存在，内层应用、弹窗原文、授权请求与 C2 均无法纯静态还原；扫描恐吓文案与「全盘访问」授权引导来自 FakeCleaner/Advanced Mac Cleaner 同族动态参考，已逐条标注，非本样本字节直出。
<!-- HARMONYOS_REPRO_END -->
