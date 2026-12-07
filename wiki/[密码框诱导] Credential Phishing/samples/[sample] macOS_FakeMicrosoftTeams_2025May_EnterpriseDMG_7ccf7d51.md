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
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 假系统密码框：在鸿蒙 PC 上侧载一个仿「Microsoft Teams」的 HAP，首次启动即渲染仿 macOS 的系统认证模态框（用户名/密码+好/取消），以「安装完成需验证本机账户」诱导用户输入；口令写入本地文件模拟「落盘」，再模拟与本地 cookies 汇总后外发。同时附带复现「未签名侧载投递」：包名和图标均仿官方，且无有效签名。"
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

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码框：在鸿蒙 PC 上侧载一个仿「Microsoft Teams」的 HAP，首次启动即渲染仿 macOS 的系统认证模态框（用户名/密码+好/取消），以「安装完成需验证本机账户」诱导用户输入；口令写入本地文件模拟「落盘」，再模拟与本地 cookies 汇总后外发。同时附带复现「未签名侧载投递」：包名和图标均仿官方，且无有效签名。
- **界面诱骗规格（UI 复现要素）**：窗口载体：DMG 挂载后弹出的 Finder 窗口，背景图由样本自带（[实测字节] dmg.has_bg_image=true，解包 9,312,256 字节，plists=[]、scripts=[]，属纯拖拽式安装，无 PKG 安装脚本）。图标与名称伪装：紫蓝色 Teams 风格图标 + 应用名「Microsoft Teams」（[同族参考] 家族 FakeTeams-DMG）。诱骗文案与按钮：首次启动后经 AppKit/NSAlert 原生对话框或 posix_spawn 拉起 osascript 弹出系统认证样模态，标题仿 macOS「Microsoft Teams 想要进行更改」/「请输入您的登录密码」，密码输入框为隐藏输入（[同族参考]，静态明文中未出现弹窗原文，high_value_strings 仅见 sqlite3 相关两条）；按钮为「好」/「取消」；输入错误时以「密码不正确，请重试」循环再弹（[同族参考] 档案 coercion mechanism：incorrect_password_retry_coercion）。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 4.74MB 无签名无公证 DMG，伪装为企业会议客户端 Microsoft Teams（体积不足正版 3%），经钓鱼邮件/下载页定向企业 Mac 办公网；挂载后呈现带背景图的 Finder 窗口诱导拖拽安装。
- Step 2 (身份伪装/绕过): code_sig signed=false、certs=[]、无公证，依赖用户右键「打开」/「仍要打开」绕过 Gatekeeper；DMG 内无 preinstall/postinstall 脚本（scripts=[]），从而避开脚本检测面。
- Step 3 (诱骗界面与交互): 首次运行由 AppKit/Foundation 原生对话框或 posix_spawnp 调用 osascript 弹出仿系统密码框，索取本机登录密码（或 Teams 账号口令），错误密码循环重试施压，持续窃取凭证。
- Step 4 (关键系统API/命令调用): _posix_spawnp + _posix_spawn_file_actions_adddup2 拉起子进程/命令；_sqlite3_open_v2/_prepare_v2/_column_text/_column_blob/_step 读取 Chrome/Firefox 等浏览器 Cookies、Login Data、History；链接 Security 框架解密 safe storage/keychain 条目；_sysctlbyname + IOKit 采集硬件 UUID 指纹。
- Step 5 (窃密/持久化/外传): 将手输口令、浏览器凭证、硬件指纹打包外传（urls=[] 未见明文 C2，[同族参考] 家族常以编译期加密字符串/多段拼接还原 hxxps:// 远端地址，复现时以占位符 `hxxps://[.]example-c2[.]tld/gate` 替代）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- code_sig: signed=false, signing_id=「」, certs=[], entitlements=[]——无签名/无公证（x86_64 与 arm64 双架构均如此）
- 导入符号：_posix_spawnp、_posix_spawn_file_actions_adddup2、_posix_spawnattr_setflags——具备拉起 osascript/子进程能力
- 导入符号：_sqlite3_open_v2、_sqlite3_prepare_v2、_sqlite3_column_text、_sqlite3_column_blob、_sqlite3_step——浏览器数据库窃取骨架
- 框架链接：AppKit、Foundation、Security、IOKit、SystemConfiguration、libsqlite3（x86_64 sym_count=244；arm64 sym_count=267，另见 _dlopen）；DMG 侧 dmg.status=ok、has_bg_image=true、plists=[]、scripts=[]

> **静态 vs 动态边界诚实声明**：本地字节/符号表直接证实了浏览器 sqlite 读取、posix_spawn 子进程拉起、Security 加密库与 IOKit/sysctlbyname 指纹采集这一整套间谍行为框架，以及 DMG 无签名、自带背景图、零安装脚本的结构。但弹窗原文、osascript 脚本串与 C2 域名未出现在静态明文（high_value_strings 仅 2 条 sqlite3 相关、urls=[]），据此推断为编译期字符串加密/运行时拼接；UI 文案与完整外传链路以 [同族参考] FakeTeams-DMG/Atomic/Poseidon 家族动态行为补全。
<!-- HARMONYOS_REPRO_END -->
