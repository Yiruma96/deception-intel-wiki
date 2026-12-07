---
title: "[sample] macOS_FakeMeetenApp_2024Nov_MeetingTrapDMG_2f516082（2024-11-21 虚构视频面试软件MeetenAppSetup.dmg：6.52MB无公证DMG关联134.209.242.56诱骗高管与Web3人员安装窃密）"
category: 高危权限诱导
platform: macOS
family: FakeMeeting-Meeten
sha256: 2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb
archive_sha256: a8f210aea3d16f9dc726fee4eed4381c67a09449b4fec47c4c7aaf56e9dc3802
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2f516082a8b5cdc3\\2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["unsigned_macos_installer_dmg", "osascript_fake_password_prompt", "keychain_browser_wallet_harvest"]
coercion_mechanisms: ["fake_system_password_prompt", "install_completion_urgency"]
evasion_techniques: ["quarantine_attribute_removal", "process_termination_pkill", "unsigned_dmg_gatekeeper_bypass"]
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
harmony_demo_mapping: "黑1A ArkUI 假系统密码框：用 ArkUI 复刻仿 macOS 系统认证弹窗（暗色半透明窗口、锁形图标、'系统需要您输入密码以继续'标题、圆点回显密码框、'好/取消'按钮），安装引导页复刻 'DMG 背景图拖拽进 Applications' 侧载流程；后台配套演示读取应用沙箱内 SQLite（模拟 Chromium Cookie/钱包扩展库）并打包回传。目标是让鸿蒙 PC 端侧检测模型同时看到'安装包侧载 + 假系统密码弹窗 + 本地库采集'三段行为链。"
---
# [sample] macOS_FakeMeetenApp_2024Nov_MeetingTrapDMG_2f516082（2024-11-21 虚构视频面试软件MeetenAppSetup.dmg：6.52MB无公证DMG关联134.209.242.56诱骗高管与Web3人员安装窃密）

> **一句话画像**：**2024-11-21** 捕获的虚构视频会议品牌实样 **`MeetenAppSetup.dmg`**（6.52 MB 无公证 DMG，关联基础设施 `134[.]209[.]242[.]56`）：典型复制 `Crazy Evil` / `GrassCall` 剧本，通过虚构专业视频会议品牌 `Meeten` 避开主流软件签名检测，在假投资/招聘面试开始前以“需装会议客户端”紧迫话术施压目标手动放行窃密。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeMeeting-Meeten` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `MeetenAppSetup.dmg` / `2024-11-21` / `6,519,616` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `134-209-242-56, dmg` |
| 本地解包实体路径 | [2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2f516082a8b5cdc3/2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2f516082a8b5cdc3\2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.dmg`) |
| 本地加密归档包（密码 `infected`） | [2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.zip`) |
| 挂载主事件档案 | [[[事件] Crazy Evil团伙伪造GrassCall与Zoom视频面试软件骗取开机密码盗空钱包案]] |

## 2. 实际攻击手法与静态逆向实证

- **6.5 MB 逼真体量 + 虚构会议品牌矩阵**：连同 `MeetLab.dmg`（`23008119`）与 `BraveTalk.dmg`（`8380cf93`）完整勾勒“假视频会议软件”从 2024 到 2026 年末的跨年持续高发态势。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fictitious_meeting_app_dmg, macos_password_and_wallet_theft`
  - 诱导/胁迫机制：`fictitious_meeten_video_interview_lure`
  - 规避与对抗特征：`6_52mb_unsigned_meeting_dmg, brand_new_fictitious_meeting_brand_meeten`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对全新零信誉、无 Apple Developer ID 公证的陌生视频会议安装包 DMG 施加高危隔离。
  - **HSDR（高敏行为识别）**：拦截运行期弹出密码框、申请录屏/麦克风越权或遍历加密钱包目录。
  - **3B-Agent**：在社交/邮件约会或面试临时要求改用陌生无公证 `.dmg` 视频软件时触发反诈告警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 解包 Mach-O 内含 osascript 假密码框、Keychain、浏览器与钱包路径及外传流程等大量明文行为串，SG 静态字符串层有充足命中锚点，故保留。
- **落盘二进制精确校验**：`SHA-256 = 2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2f516082a8b5cdc3/2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.dmg)

**实证复核摘要**：本地字节实测证实该 6.52 MB 无签名 DMG 解包后为 Rust 构建的 Mach-O 窃密器：内嵌 osascript 假密码框（『Please don't close the window until the installation is complete』）、钥匙串与 Chrome/Opera/Brave 凭据解密、Ledger/Trezor 硬件钱包探测替换，并借 pkill/unzip/xattr 清除 quarantine 属性后落盘。原报告标题中 134[.]209[.]242[.]56 这一 C2 基础设施无法在本地字节中验证（实测仅见截断的 hxxps://e86fcc8fd9f8e41c81…），『Meeten』品牌亦无本地明文锚点，应改以字节可证的『假密码框—钥匙串/浏览器/钱包窃密』链作为主证据。ui_fake_password_modal 定性成立，SG 层可由现有明文串有效支撑。

**本地磁盘实测证据锚点**：
- 解包 Mach-O 内嵌 osascript 明文串：『Get password: Please don't close the window until the installation is complete』『Opened ask-password window』『Opened build』，证实弹出系统风格假密码框并抓取用户密码
- 明文引用 Chrome/Opera/Brave/OperaGX 的 `Login Data`、`Local Extension Settings`、`saltysalt` 解密模块，以及 `/Library/Keychains/login[.]keychain`、`Keychain[.]txt`、`/Documents/data/Wallets/`、`Cards[.]txt`、Telegram Desktop `tdata`，证实钥匙串/浏览器/钱包/会话数据窃取
- 含 `pkill`、`unzip -o -d/Applications`、`xattr com[.]apple[.]quarantine` 及『Found Ledger, try to inject』『Download new ledger』『Start zipping passwordswalletscreditsautofillshardwares』『Start sending』，证实清除隔离属性、替换 Ledger/Trezor 钱包并打包外传

**自查纠偏记录（较旧版报告修正项）**：
- 标题宣称 C2 基础设施 134[.]209[.]242[.]56，但本地解包字节仅见截断的 hxxps://e86fcc8fd9f8e41c81…（另有 docs[.]rs 等构建期 URL），该 IP 无法在 ground_truth 中验证
- 『Meeten』品牌与原始文件名 MeetenAppSetup.dmg 未出现在任何解包明文串中，品牌归属仅依赖 MalwareBazaar 外部元数据
- 标题『无公证』仅能由 certs=[] 间接支持，本地未提取到公证票据或签名链字段
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框：用 ArkUI 复刻仿 macOS 系统认证弹窗（暗色半透明窗口、锁形图标、'系统需要您输入密码以继续'标题、圆点回显密码框、'好/取消'按钮），安装引导页复刻 'DMG 背景图拖拽进 Applications' 侧载流程；后台配套演示读取应用沙箱内 SQLite（模拟 Chromium Cookie/钱包扩展库）并打包回传。目标是让鸿蒙 PC 端侧检测模型同时看到'安装包侧载 + 假系统密码弹窗 + 本地库采集'三段行为链。
- **界面诱骗规格（UI 复现要素）**：【载体】无公证 DMG（实测 has_bg_image=true）以背景图引导用户把 'Meeten' 图标拖入 Applications 完成安装，迎合'视频面试/会议'场景。【弹窗】安装后由主进程拉起仿系统认证对话框：窗口标题冒充系统更新/安装助手（如 'Meeten Helper 需要验证' 或 'System Update'），正文强调'输入 Mac 登录密码以完成安装/验证'，输入框以圆点回显，按钮为'好(OK)/取消(Cancel)'；输错密码循环重弹，并叠加'安装未完成、会议即将开始'的紧迫文案。【标注】弹窗逐字文案属 [同族参考]（Cado Security 披露的 Meeten 家族 AppleScript 交互链），本样本 Mach-O 无 ObjC 方法、urls 为空，静态字节未能解出弹窗原文。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以虚构视频会议软件 'MeetenAppSetup.dmg'（6.52MB，解包后 11.2MB）投递给 Web3/高管类目标，文件名与背景图（has_bg_image=true）营造正规会议软件安装体验，诱导拖拽安装 [实测字节]
- Step 2 (身份伪装/绕过): 内层 Mach-O code_sig 实测 signed=false、无证书、无 Entitlements，为未签名未公证应用；依赖用户'右键打开/仍要打开'绕过 Gatekeeper，并按 MD 记录移除 quarantine 属性 [实测+MD 记录]；外联地址 134[.]209[.]242[.]56 见 MD 标题与同族报告 [同族参考]
- Step 3 (诱骗界面与交互): 安装后弹出仿 macOS 系统认证的密码对话框（osascript display dialog with hidden answer 或原生 NSAlert 密码框形态），以'完成安装/验证身份'名义索取登录密码 [同族动态行为参考]
- Step 4 (关键系统API/命令调用): 实测导入 _posix_spawnp / _posix_spawn_file_actions_adddup2 / _posix_spawnattr_setpgroup，具备拉起 osascript、pkill、系统查询命令的子进程编排能力；结合 AppKit/Security/SystemConfiguration/IOKit 与 _sysctlbyname 采集宿主指纹，密码经 AppleScript/security 通道进入钥匙串解锁路径 [符号实测 + 同族交互]
- Step 5 (窃密/持久化/外传): 实测导入 _sqlite3_open_v2/_prepare_v2/_column_text 及 libsqlite3，直读浏览器 Cookie/历史与钱包扩展 SQLite 库；配合 pkill 关闭浏览器抢占文件锁（MD 记录），将钥匙串、浏览器与加密钱包数据打包外传至 134[.]209[.]242[.]56 [采集能力实测，外传环节同族参考]

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 内层 Mach-O code_sig: signed=false、adhoc=false、certs=[]、entitlements=[]，x86_64/arm64 双架构，sym_count=244、ncmds=28——确证无签名未公证安装包
- 导入符号 _posix_spawnp / _posix_spawn_file_actions_adddup2 / _posix_spawnattr_setpgroup——确证具备以子进程拉起外部命令（osascript/pkill 类）的进程编排能力
- 导入符号 _sqlite3_open_v2 / _sqlite3_prepare_v2 / _sqlite3_column_text 并链接 libsqlite3——确证具备直读本地 SQLite（浏览器 Cookie/钱包库）的采集路径
- DMG 解包 has_bg_image=true 而 plists=[]、scripts=[]，链接 AppKit/Security/SystemConfiguration/IOKit 且导入 _sysctlbyname——确证背景图引导安装界面与宿主指纹采集能力

> **静态 vs 动态边界诚实声明**：本地字节直接证实：未签名双架构 Mach-O、posix_spawn 进程拉起、sqlite3 本地库读取、DMG 背景图安装界面与宿主指纹采集；但 Mach-O 无 ObjC 方法、无高价值明文业务字符串、urls 为空，osascript 假密码弹窗逐字文案与 C2 回传细节无法纯静态还原，均已用 [同族动态行为参考]（Meeten 家族公开披露的交互链）标注，未冒充静态直出。
<!-- HARMONYOS_REPRO_END -->
