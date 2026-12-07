---
title: "[sample] macOS_AMOS_2025Jul_TradingViewHomoglyph_Tradlngvlew_8bfdd239（2025-07-07 AMOS双字母同形域名tradlngvlew[.]com投毒T_View-desktop.dmg：瞄准金融加密交易员窃取钥匙串与钱包）"
category: 密码框诱导
platform: macOS
family: AMOS-TradingView
sha256: 8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f
archive_sha256: 3ea68eddf17d750345e8cb5d57f89fe1789cb0aa1b4c351ba7156f0bbd2e4e54
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8bfdd239da6948b4\\8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_dmg_delivery", "lzfse_encoded_payload"]
coercion_mechanisms: ["dmg_mount_and_launch_lure"]
evasion_techniques: ["lzfse_compression_blocks_unpack", "no_readable_static_surface"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
deception_subtype: ui_fake_password_modal
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_AMOS_2025Jul_TradingViewHomoglyph_Tradlngvlew_8bfdd239（2025-07-07 AMOS双字母同形域名tradlngvlew[.]com投毒T_View-desktop.dmg：瞄准金融加密交易员窃取钥匙串与钱包）

> **一句话画像**：**2025-07-07** 捕获的金融交易圈定向 `AmosStealer` 实样 **`T_View-desktop.dmg`**（1.36 MB 无公证 DMG）：其投递域名采用极难察觉的双字符形似伪造 **`tradlngvlew[.]com`**（用小写 `l` 同时替换 `tradingview` 中两处 `i`）叠加 `-verification-us-com` 权威后缀，专门诱骗加密与证券交易员下载假 TradingView 客户端并在输入开机密码后盗空钱包与交易所会话。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `AMOS-TradingView` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `T_View-desktop.dmg` / `2025-07-07` / `1,363,980` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `AmosStealer, dmg, tradlngvlew.com-verification-us-com` |
| 本地解包实体路径 | [8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8bfdd239da6948b4/8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8bfdd239da6948b4\8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.dmg`) |
| 本地加密归档包（密码 `infected`） | [8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实际攻击手法与静态逆向实证

- **无衬线字体下 `l` 与 `I/i` 视觉欺骗实证**：`tradlngvlew[.]com` 在浏览器地址栏与社交私信预览中极易被误读为正版 `tradingview[.]com`，配合仅 1.36 MB 无公证 `T_View-desktop.dmg` 形成高净值人群精准收割链。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_trading_client_dmg, typosquat_homoglyph_domain_delivery`
  - 诱导/胁迫机制：`tradingview_desktop_verification_lure, l_for_i_double_homoglyph_tradlngvlew_domain`
  - 规避与对抗特征：`double_l_replaces_i_domain_spoofing, 1_36mb_unsigned_amos_dmg`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：结合 URL 视觉形似检测（`tradlngvlew` -> `tradingview`）与缺失 `TradingView, Inc.` 官方公证的 1.36 MB `T_View*.dmg` 秒级阻断。
  - **HSDR（高敏行为识别）**：拦截挂载执行后的 `osascript` 循环密码框与钱包目录打包外传。
  - **page-tagger / 3B-Agent**：在克隆 TradingView 下载/验证落地页前置拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该 DMG 含不受支持的 0x80000007（LZFSE）压缩块，解包失败且 fs_info 为 null，不存在可供 SG 规则匹配的明文静态面，故剔除 SG，仅保留 HSDR 与 3B-Agent 行为边界层。
- **落盘二进制精确校验**：`SHA-256 = 8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8bfdd239da6948b4/8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.dmg)

**实证复核摘要**：该样本为 1,363,980 字节的 DMG，哈希与体积在本地磁盘可核验；但其数据块包含不受支持的 0x80000007（LZFSE）压缩类型，解包失败、fs_info 为空，静态面仅剩文件级元数据。原报告所述 tradlngvlew[.]com 同形域名投递、AMOS 钥匙串/钱包窃取与密码框诱导均无法在本地字节层复核，属于典型的不透明二进制边界。按零信任口径应将可解层收缩为 HSDR 与 3B-Agent，并把具体行为链降级为外部情报口径。

**本地磁盘实测证据锚点**：
- 本地磁盘实样 SHA-256 为 8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f，体积 1,363,980 字节，扩展名为 .dmg，文件真实存在。
- DMG 解包工具返回 unsupported_compression:['0x2','0x80000007','0xffffffff']，fs_info 为 null，未取得任何文件系统或内部二进制内容。
- 由于 0x80000007（LZFSE）压缩块无法解压，原报告所述 tradlngvlew[.]com 同形域名投递、AMOS 钥匙串窃取与假密码弹窗均无法在本字节层复核。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称实样已永久解包落盘，但本地解包返回 unsupported_compression:['0x2','0x80000007','0xffffffff'] 且 fs_info 为 null，未生成任何解包内容。
- 原报告引用的投递域名 tradlngvlew[.]com 与 -verification-us-com 后缀在本地取证 JSON 中无任何对应字节证据。
- 原报告 archive_sha256（3ea68e 开头）未包含在本地取证 JSON 中，无法复核。
<!-- CLAUDE_AUDIT_END -->
