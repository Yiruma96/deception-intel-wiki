---
title: "[sample] macOS_MacSweeper_FakeCleanerPwd_8886e98b（MacSweeper流氓清理软件：以清理系统缓存为由诱导输入管理员密码并强推付费）"
category: 密码框诱导
platform: macOS
family: MacSweeper
sha256: 8886e98ba9d80f4fe02e8d6a95909cab71266ba40a74dbb93b7fcea9563880b2
archive_sha256: 6c0a0bac73e119be889960395ea3c1bfe93c2b01b931200cfb004e7fd29620ea
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8886e98ba9d80f4f\\MacSweeper"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\MacSweeper.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_rogue_cleaner_scareware", "admin_authorization_prompt_abuse"]
coercion_mechanisms: ["admin_password_prompt_under_false_pretense", "scareware_payment_conversion"]
evasion_techniques: ["unsigned_universal_fat_binary"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_MacSweeper_FakeCleanerPwd_8886e98b（MacSweeper流氓清理软件：以清理系统缓存为由诱导输入管理员密码并强推付费）

> **一句话画像**：macOS 早期标志性恐吓清理木马 `MacSweeper`（Universal Fat，451 KB）：夸大系统缓存与隐私风险，以 **`password to continue System Caches removal.`** 话术配合 `AuthorizationExecuteWithPrivileges` 诱导受害者交出管理员密码，并引导至 `mac-imunizator[.]net/buy.php` 付费勒索。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `8886e98ba9d80f4fe02e8d6a95909cab71266ba40a74dbb93b7fcea9563880b2` |
| 归档包 SHA-256 | `6c0a0bac73e119be889960395ea3c1bfe93c2b01b931200cfb004e7fd29620ea` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `MacSweeper` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `MacSweeper/MacSweeper` / `451,960` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `auth_exec_privs, browser_or_wallet_theft, launchd_persist` |
| 本地解包实体路径 | [MacSweeper](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8886e98ba9d80f4f/MacSweeper) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8886e98ba9d80f4f\MacSweeper`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [MacSweeper.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/MacSweeper.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MacSweeper.zip`) |
| 挂载主事件档案 | [[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]] |

## 2. 实际攻击手法与静态逆向实证

- **清理恐吓话术与提权耦合实证**：Mach-O 内直出 `password to continue System Caches removal.`、`AuthorizationExecuteWithPrivileges` 及 `mac-imunizator[.]net/buy.php?user=`，是“假优化工具借口索密”跨十年演进谱系的源头实证。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_scareware_cleaner_ui, macos_auth_exec_privs`
  - 诱导/胁迫机制：`fake_system_cache_cleanup_password_coercion, scareware_fake_threat_billing_lure`
  - 规避与对抗特征：`universal_fat_unsigned_scareware, launchd_persistence`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `3B-Agent` + `HSDR` + `SG`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 载荷为未加密的 Mach-O Universal Fat，明文引用 Security.framework 并含 mac-imunizator[.]net 购买与统计 URL，静态层可判其恐吓清理与付费转化属性，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 8886e98ba9d80f4fe02e8d6a95909cab71266ba40a74dbb93b7fcea9563880b2` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8886e98ba9d80f4f/MacSweeper)

**实证复核摘要**：字节核验确认 MacSweeper 为未签名的 Mach-O Universal Fat 恐吓清理程序，Security.framework 引用与 mac-imunizator[.]net 的购买、帮助、统计端点支撑其“诱导授权+付费转化”模式。ground_truth 未包含密码提示原文、launchd 持久化或钱包窃取字符串，相关表述属于未闭环推断。样本非加密二进制，静态层可解，但口令诱导 UI 的具体形态仍需反汇编或动态验证。

**本地磁盘实测证据锚点**：
- 磁盘实体 MacSweeper 实测 451,960 字节，SHA-256 与报告一致（8886e98b…563880b2），为 bin_certs 为空的 Mach-O Universal Fat。
- 明文引用 /System/Library/Frameworks/Security[.]framework/Versions/A/Security，与借系统授权机制索取管理员口令的行为面吻合。
- 含 hxxp://mac-imunizator[.]net/buy[.]php?user=、help[.]php?user= 与 hxxp://stats[.]mac-imunizator[.]net/get[.]php，显示付费转化与统计回传链路。

**自查纠偏记录（较旧版报告修正项）**：
- 报告引用的密码提示原文 “password to continue System Caches removal.” 未在 ground_truth 字符串集中出现，无法核验。
- `launchd_persist`、`browser_or_wallet_theft` 与 `AuthorizationExecuteWithPrivileges` 具体调用无 ground_truth 事实支撑；实测仅见 Security.framework 路径与购买/统计 URL。
- “以清理系统缓存为由诱导输入管理员密码”的具体 UI 话术需反汇编或动态验证，当前仅有框架引用可作旁证。
<!-- CLAUDE_AUDIT_END -->
