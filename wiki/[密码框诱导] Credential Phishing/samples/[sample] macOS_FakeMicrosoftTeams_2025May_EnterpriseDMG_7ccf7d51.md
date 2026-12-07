---
title: "[sample] macOS_FakeMicrosoftTeams_2025May_EnterpriseDMG_7ccf7d51（2025-05-12 仿微软企业会议客户端MicrosoftTeams.dmg：4.74MB无公证DMG体积不足正版3%瞄准企业Mac办公网）"
category: 高危权限诱导
platform: macOS
family: FakeTeams-DMG
sha256: 7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f
archive_sha256: b13591fab9581a9bd0bfcb9d935f4a28f96ef77e170559c4b14d943019388864
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7ccf7d51c42b62fe\\7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["unsigned_macos_installer_dmg", "osascript_forced_password_prompt", "multi_source_credential_harvest"]
coercion_mechanisms: ["fake_system_password_prompt", "incorrect_password_retry_coercion"]
evasion_techniques: ["unsigned_dmg_gatekeeper_bypass", "browser_safe_storage_decrypt", "native_dialog_masquerading"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_FakeMicrosoftTeams_2025May_EnterpriseDMG_7ccf7d51（2025-05-12 仿微软企业会议客户端MicrosoftTeams.dmg：4.74MB无公证DMG体积不足正版3%瞄准企业Mac办公网）

> **一句话画像**：**2025-05-12** 捕获的企业办公通讯仿冒实样 **`MicrosoftTeams.dmg`**（4.74 MB 无公证 DMG）：正版 Microsoft Teams macOS 安装包系由 `Microsoft Corporation` 官方签名的 `.pkg` 且体积逾 200 MB，而本实样仅为 4.74 MB 无公证 `.dmg`，专用于在企业外部客户会议或搜索广告中诱导 Mac 员工绕过拦截植入窃密与远控载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeTeams-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `MicrosoftTeams.dmg` / `2025-05-12` / `4,742,128` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7ccf7d51c42b62fe/7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7ccf7d51c42b62fe\7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.dmg`) |
| 本地加密归档包（密码 `infected`） | [7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.zip`) |
| 挂载主事件档案 | [[[事件] 假冒 Zoom 与 Meet 会议界面弹出网络故障更新倒计时静默植入监控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **格式（`.dmg` vs 官方 `.pkg`）+ 签名 + 体积三重硬冲突**：面向企业安全评审极易量化，单靠 `SG` 头部办公软件基线即可零误报截断。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_enterprise_comm_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`microsoft_teams_enterprise_meeting_join_lure`
  - 规避与对抗特征：`4_74mb_unsigned_teams_dmg_vs_200mb_official, corporate_mac_onboarding_or_meeting_pretext`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：头部企业软件基线直接拦阻非 `Microsoft Corporation` 公证且体积异常偏小的 `MicrosoftTeams.dmg`。
  - **HSDR（高敏行为识别）**：阻断伪 Teams 进程弹密码窗、读钥匙串或持久化驻留。
  - **page-tagger / 3B-Agent**：拦截非 `teams.microsoft.com` 域名的会议客户端下载导流页。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 解包 Mach-O 含 osascript 假密码框、密码重试强制模式、Keychain/浏览器/Telegram/钱包路径等明文行为串，SG 静态字符串层可有效命中，故保留。
- **落盘二进制精确校验**：`SHA-256 = 7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7ccf7d51c42b62fe/7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.dmg)

**实证复核摘要**：本地字节实测证实该 4.74 MB 无签名 DMG 解包后为与 idx=0 同源的 Rust 窃密器（BUILD_NAME Dev7[.]8[.]7），内嵌 osascript 假密码框并带『Incorrect password. Start force mode』重试强制逻辑，明文路径覆盖钥匙串、Chrome/Opera/Brave 凭据解密、Ledger/Trezor 钱包、Telegram Desktop tdata 与 IOPlatformUUID，并有 Start zipping/Start sending 外传流程。『Microsoft Teams 企业会议客户端』品牌与『不足正版 3%』体积对照属外部情报，本地解包串未见 Teams 明文，可保留为背景但不应作为实测证据；page-tagger 层对该 DMG 无页面载体，应予剥离。ui_fake_password_modal 定性成立。

**本地磁盘实测证据锚点**：
- 解包 Mach-O 明文串含『Get password: Incorrect password[.] Start force mode』『BUILD_NAME Dev7[.]8[.]7』『Opened ask-password window』，证实与 idx=0 同源的假密码框窃密构建，且带密码错误重试/强制模式逻辑
- 明文覆盖 Chrome 的 `SELECT origin_url, username`、`saltysalt`/`src/browsers/chrome/modules/decryptors[.]rs`、`Library/Keychains/login[.]keychain`、`Keychain[.]txt`、`/Documents/data/Wallets/`、`Cards[.]txt`、Telegram Desktop `tdata` 与 `ioreg-c IOPlatformExpertDevice`/UUID 采集，证实多源凭据窃取
- 含『Start zipping』『Start sending』的 `passwordswalletscreditsautofillshardwares` 打包外传串与模块 `src/pussy/modules/tg[.]rs`，证实窃密装包与外传链路（C2 仅见截断 `hxxps://e86fcc8fd…`，无法完整复原）

**自查纠偏记录（较旧版报告修正项）**：
- 『MicrosoftTeams』品牌、原文件名与『200MB 正版对照』均属外部情报，解包明文串中无 Teams 品牌字样，无法由本地字节实测验证
- solvable_layers 含 page-tagger，但 DMG 安装包无网页/Block 页面载体，该层缺乏依据，建议移除
- 标题『无公证』仅能由 certs=[] 间接支持，本地未提取到签名或公证字段
<!-- CLAUDE_AUDIT_END -->
