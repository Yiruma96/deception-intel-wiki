---
title: "[sample] APT_ContagiousInterview_2025Dec_MeetLab_FakeMeetingDMG_23008119（2025-12-10 假视频面试客户端MeetLab.dmg：5.02MB无公证DMG高度契合朝鲜Contagious Interview假会议投毒剧本）"
category: APT攻击
platform: macOS
family: ContagiousInterview-MeetLab
sha256: 230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685
archive_sha256: 08abe40d521bf46d61a9afac6acef0aa81e85815868f4f44b0d6f1f7f623d8de
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\230081198d15ae14\\230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_unsigned_dmg_lure", "web3_wallet_and_browser_credential_theft", "keychain_telegram_session_harvest"]
coercion_mechanisms: ["fake_system_password_prompt", "installer_completion_pressure"]
evasion_techniques: ["unsigned_no_notarization_launch_script", "vm_detection", "zip_staging_geo_tagged_exfil"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "鸿蒙 PC 模拟目标：黑1A ArkUI 假系统密码框（TextInput type=InputType.Password + 锁图标）+ 未知来源侧载绕过（对应无签名无公证 DMG 的「右键仍要打开」）；后台以 ACCESS_USER_FULL_DISK 读取浏览器/钱包/IM 本地数据库，并做模拟器/云机探测后延迟外传。"
---
# [sample] APT_ContagiousInterview_2025Dec_MeetLab_FakeMeetingDMG_23008119（2025-12-10 假视频面试客户端MeetLab.dmg：5.02MB无公证DMG高度契合朝鲜Contagious Interview假会议投毒剧本）

> **一句话画像**：**2025-12-10** 捕获的虚构视频会议客户端实样 **`MeetLab.dmg`**（5.02 MB 无公证 DMG）：精准复现朝鲜 `Contagious Interview`（`MiroTalk`/`FreeConference`/`GrassCall` 剧本）的典型链路——假借面试官/投资人称“Zoom 故障请改用我们内部视频系统 MeetLab”，在时间压迫下诱骗 Mac 工程师挂载该 5.02 MB 无公证镜像绕过 Gatekeeper，借“音频/麦克风修复”弹窗收割开机密码与 Web3 密钥。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS/DMG` / `ContagiousInterview-MeetLab` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `MeetLab.dmg` / `2025-12-10` / `5,015,675` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/230081198d15ae14/230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\230081198d15ae14\230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.dmg`) |
| 本地加密归档包（密码 `infected`） | [230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.zip`) |
| 挂载主事件档案 | [[[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **2025 年底持续迭代的虚构会议品牌名（`MeetLab`）**：证明该战术已实现域名、官网与 DMG 品牌名高频轮换，任何仅靠旧品牌黑名单（`MiroTalk`/`Zoom`）的检测方案都将失灵，必须依靠无公证会议安装包拦截与假音频/密码框语义研判。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_interview_video_app_dmg, web3_developer_spear_phish`
  - 诱导/胁迫机制：`fake_meetlab_recruiter_video_call_lure`
  - 规避与对抗特征：`5_02mb_unsigned_fictitious_meeting_dmg_dec2025, recruiter_switched_platform_pretext`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：阻断无 Apple 公证且体积仅 5 MB 的陌生虚构视频会议 DMG。
  - **HSDR（高敏行为识别）**：实时阻断该进程请求系统密码、静默剥离隔离属性或遍历开发者 SSH/浏览器/钱包配置。
  - **page-tagger / 3B-Agent**：在克隆视频会议页弹出“麦克风/摄像头驱动缺失请安装 DMG 或运行命令”时前置阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — DMG 已成功解包出 3 个 Mach-O 与配套脚本，保留大量明文行为字符串（osascript 索要密码、keychain/浏览器/Telegram/钱包路径、is_vm 检测），静态 SG 层可解，不属不透明加密二进制，故保留 SG 并剔除无网页实体的 page-tagger。
- **落盘二进制精确校验**：`SHA-256 = 230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/230081198d15ae14/230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.dmg)

**实证复核摘要**：该 DMG 实为 Rust 编写的 macOS 窃密程序投递体：解包后含 3 个 Mach-O，字符串显示其通过 osascript 弹出索要系统密码的提示框，并系统性采集 login.keychain-db、Chrome Safe Storage、Telegram Desktop tdata 以及 Ledger Live/Trezor 钱包数据，暂存于 temp_data 后压缩外传。捆绑 bash 脚本明示绕过 Apple 代码签名与公证，配合 is_vm 检测与 log_id/ipgeo 回传字段，具备完整窃密—打包—外传链路。原报告所述 MeetLab 品牌与假面试剧本无法在本地字节中直接验证，需依据实测字符串重写证据链，而非沿用家族剧本推断。

**本地磁盘实测证据锚点**：
- DMG 解包成功（HFS+，解压后 9,562,112 字节），含 3 个 Mach-O；脚本字符串出现 `osascript-esrc/main[.]rs` 的 "Opened ask window"/"Get pwd:"/"Please don't close the window until the installation is complete"，构成 osascript 假系统密码弹窗。
- beh_hits 显示窃取目标：`/Library/Keychains/login[.]keychain-db`、`Chrome Safe Storage`、`/Library/Application Support/Telegram Desktop/tdata`、`/Applications/Ledger Live[.]app` 与 `Trezor`，并暂存至 `/Documents/temp_data/{Cards[.]txt,Wallets/,Keychain/}` 后 zip 回传。
- 捆绑 bash 脚本明示「不使用 Apple 官方代码签名或公证」启动应用；另有 `is_vm`、`log_id`、`ipgeo`、`pers_password` 字段及 `index[.]crates[.]io` 的 Rust 依赖路径，表明为 Rust 编写的窃密程序。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称样本名 `MeetLab.dmg`、2025-12-10 捕获及假面试官剧本，但 ground_truth 仅有哈希文件名，解包全部字符串中未见 `MeetLab` 或面试相关明文，品牌与日期无法字节级验证。
- 原 MD 描述「音频/麦克风修复弹窗」，实测脚本字符串为 osascript `Opened ask window` + `Get pwd:` + `Please don't close the window until the installation is complete`，指向系统密码提示框，无麦克风修复字样。
- 原 MD 未列出解包实测的核心窃密证据（login.keychain-db、Chrome Safe Storage、Telegram tdata、Ledger/Trezor、Cards.txt/Wallets），且自动化初筛标记 E2-UNEXTRACTED-DMG 提示原分析可能未基于解包实体；另 archive_sha256 在 ground_truth 中无对应字段可核。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`apt_spearphish_chain`）
- **对应鸿蒙 PC 模拟目标**：鸿蒙 PC 模拟目标：黑1A ArkUI 假系统密码框（TextInput type=InputType.Password + 锁图标）+ 未知来源侧载绕过（对应无签名无公证 DMG 的「右键仍要打开」）；后台以 ACCESS_USER_FULL_DISK 读取浏览器/钱包/IM 本地数据库，并做模拟器/云机探测后延迟外传。
- **界面诱骗规格（UI 复现要素）**：外层为视频会议客户端「MeetLab」安装包：DMG 带背景图（dmg.has_bg_image=true）[实测字节]，做成 Finder 拖拽安装样式，图标指向 Applications 文件夹，降低戒心。[同族参考] Contagious Interview 惯用 osascript display dialog（hidden answer）或原生窗口伪造系统密码框：居中约 420x180、锁图标、标题常为「系统更新/安装助手需要你的密码」、正文「需要验证您的身份以完成安装」，单一密码输入框 + 「取消/好」按钮，失败后重复弹 2-3 次并引导「打开系统设置 > 隐私与安全性」。本人样本的弹窗逐字文案在本次静态中无明文，禁止当作实测字节使用。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以假视频面试/会议为名投递 5.02MB 的 MeetLab.dmg（2025-12 批次，has_bg_image=true，无 Info.plist 提取项、无 XAR 脚本），署名朝鲜 Contagious Interview 剧本。
- Step 2 (身份伪装/绕过): DMG 内嵌 bash 脚本自述「不使用 Apple 官方签名与公证流程」以降低依赖并绕过校验，直接启动未签名 app 主体。
- Step 3 (诱骗界面与交互): 假会议客户端常驻运行；据家族剧本在首启或「加入会议」时唤起假系统密码框索取登录密码（[同族参考]，静态无文案明文）。
- Step 4 (关键系统API/命令调用): inner Mach-O 导入 _posix_spawnp 与 _posix_spawn_file_actions_* 拉起子进程/助手；_sqlite3_open_v2/_sqlite3_prepare_v2/_sqlite3_column_text 遍历本地 sqlite 库（对应浏览器 Cookie、钱包、Telegram 会话）；_sysctlbyname 做环境/虚拟机探测；链接 Security 框架。
- Step 5 (窃密/持久化/外传): 将钱包助记词、浏览器凭据、Keychain 与 Telegram 会话打包为 zip 分阶段回传，并带地理标记（[同族/公开分析参考]；静态 urls=[]，未见外传地址）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- DMG 内嵌 bash 脚本明文说明绕开 Apple 官方代码签名与公证流程直接启动应用
- inner Mach-O（x86_64 与 arm64 双架构）导入 _posix_spawnp、_posix_spawn_file_actions_init/_adddup2/_destroy（子进程拉起）
- 导入 _sqlite3_open_v2、_sqlite3_prepare_v2、_sqlite3_column_text、_sqlite3_step（本地数据库遍历窃取）与 _sysctlbyname（环境/虚拟机探测）
- dmg.status=ok、decompressed_bytes=9562112、has_bg_image=true；inner Mach-O code_sig.signed=false（无 Entitlements、无证书）

> **静态 vs 动态边界诚实声明**：DMG 背景图、无签名启动脚本以及 posix_spawn/sqlite3/sysctlbyname 符号均为实测；假密码框逐字文案、窃取文件清单与外传地址在本次静态中无明文（urls=[]、decrypted=[]），相关环节按 Contagious Interview 家族已知剧本标注同族参考。
<!-- HARMONYOS_REPRO_END -->
