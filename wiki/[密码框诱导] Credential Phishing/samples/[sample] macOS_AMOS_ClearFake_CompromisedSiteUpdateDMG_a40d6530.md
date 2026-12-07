---
title: "[sample] macOS_AMOS_ClearFake_CompromisedSiteUpdateDMG_a40d6530（ClearFake水坑跨平台分流AMOS实样Update.dmg：1.91MB假浏览器更新磁盘映像诱导Mac访客挂载窃密）"
category: 高危权限诱导
platform: macOS
family: AMOS-ClearFake
sha256: a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3
archive_sha256: a99fa8daa520d1bfba729653a99b2fcf0d83ad0f7e8b2474448e13d88ed487e0
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a40d65307e67af3f\\a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["hidden_answer_osascript_password_prompt", "keychain_and_wallet_harvesting", "http_sendlog_exfiltration"]
coercion_mechanisms: ["fake_system_preferences_password_prompt", "fake_error_dialog"]
evasion_techniques: ["raw_ip_http_c2", "vm_environment_awareness", "unsigned_dmg_distribution"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：ArkUI CustomDialog 伪造「系统偏好设置」密码框（UserIAM 认证宿主伪造）——非系统包名弹出、苹果系统图标、隐藏输入、30 秒超时；对应鸿蒙 PC 上诱导用户输入锁屏或账号密码。"
---
# [sample] macOS_AMOS_ClearFake_CompromisedSiteUpdateDMG_a40d6530（ClearFake水坑跨平台分流AMOS实样Update.dmg：1.91MB假浏览器更新磁盘映像诱导Mac访客挂载窃密）

> **一句话画像**：大规模网站劫持框架 **`ClearFake`** 面向 macOS 访客精准分流投递的 `AmosStealer` 实样 **`Update.dmg`**（1.91 MB 无公证 DMG）：当用户访问被注入恶意脚本的正常网站时，`ClearFake` 根据 User-Agent 识别 macOS 系统并弹出逼真的“浏览器/根证书紧急更新”浮层诱导下载 `Update.dmg`，绕过拦截运行后即刻弹出系统密码框收割凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `AMOS-ClearFake` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Update.dmg` / `2023-11-17` / `1,911,309` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `amos, AmosStealer, ClearFake, dmg, macos` |
| 本地解包实体路径 | [a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a40d65307e67af3f/a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a40d65307e67af3f\a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.dmg`) |
| 本地加密归档包（密码 `infected`） | [a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案]] |

## 2. 实际攻击手法与静态逆向实证

- **`ClearFake` 跨平台自适应投毒实证**：同一被黑网站对 Windows 访客推送 ClickFix 剪贴板命令，对 macOS 访客则推送本实样 `Update.dmg`（`AmosStealer`），凸显“网页打标（`page-tagger`）+ 端侧下载文件图谱（`SG`）+ 行为监控（`HSDR`）”全链路联防的必要性。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_clearfake_waterhole_update_dmg, macos_credential_stealer`
  - 诱导/胁迫机制：`compromised_website_fake_browser_update_overlay_lure`
  - 规避与对抗特征：`os_fingerprinted_clearfake_mac_branch, 1_91mb_unsigned_update_dmg`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截无公证且命名为泛化 `Update.dmg` 的外部网页下载磁盘映像。
  - **HSDR（高敏行为识别）**：阻断挂载后调用 `osascript` 假密码框与批量打包浏览器/钱包文件。
  - **page-tagger / 3B-Agent**：在被黑网页弹出非官方域名的“浏览器紧急更新”遮罩时前置阻断下载。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 解包脚本含带 hidden answer 的 osascript 假系统设置密码框，行为字符串覆盖钱包、钥匙串、浏览器数据与 sendlog 外联，静态层可直接命中，故包含 SG。
- **落盘二进制精确校验**：`SHA-256 = a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a40d65307e67af3f/a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.dmg)

**实证复核摘要**：该 1,911,309 字节 DMG 解包后含 3 个 Mach-O，脚本层可见带 hidden answer 的 osascript 假“系统设置”密码框，并伴随伪错误弹窗。行为字符串同时覆盖 MetaMask、Exodus 等钱包、login[.]keychain-db、SecKeychainSearch、dscl authonly 与 Chrome 数据路径，外联至 hxxp://194[.]169[.]175[.]117/sendlog，与 AMOS 类窃密载荷的公开行为特征一致。原报告所述 ClearFake 水坑分流属于投递侧外部情报，无法从该 DMG 字节直接验证，但样本自身的假密码框与凭据窃取链已获字节级确认。

**本地磁盘实测证据锚点**：
- 解包脚本命中 osascript display dialog：标题为 System Preferences，提示 macOS needs to access System settings…Please enter your password，并带 hidden answer 隐藏输入。
- beh_hits 命中 TelegramH9、MetaMaskH、Exodus WH、/Library/Keychains/login[.]keychain-db、SecKeychainSearch 与 dscl /Local/Default -authonly 等钱包、钥匙串及凭据校验路径。
- 外联 URL 为 hxxp://194[.]169[.]175[.]117/sendlog，并引用 /usr/lib/libcurl[.]4[.]dylib 作为回传组件。

**自查纠偏记录（较旧版报告修正项）**：
- ClearFake 按 UA 分流及“浏览器/根证书紧急更新”浮层属于投递侧 Web 行为，ground_truth 仅覆盖 DMG 载荷字节，无法验证该 Web 层叙事。
- 原 MD 将 page-tagger 列为可解层，但 ground_truth 不含网页文本或截图，page-tagger 的可解性未被样本字节支持。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：ArkUI CustomDialog 伪造「系统偏好设置」密码框（UserIAM 认证宿主伪造）——非系统包名弹出、苹果系统图标、隐藏输入、30 秒超时；对应鸿蒙 PC 上诱导用户输入锁屏或账号密码。
- **界面诱骗规格（UI 复现要素）**：窗口载体：osascript display dialog（原生脚本模态框）[实测字节]。标题伪装："System Preferences"；图标伪装："System:Library:CoreServices:CoreTypes[.]bundle:Contents:Resources:ToolbarAdvanced[.]icns"（苹果系统图标）[实测字节]。逐字文案："macOS needs to access System settings             %s             

Please enter your password[.]"。输入框：default answer "" + hidden answer（密文输入）；按钮：系统默认 Cancel/OK；超时：giving up after 30（30 秒后自动放弃）；%s 为动态应用名占位符 [实测字节]。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): ClearFake 被入侵站点弹出假浏览器更新，投递 1.91 MB 的 Update.dmg；DMG 解包 3,248,640 字节并带背景图，挂载后伪装成更新盘。
- Step 2 (身份伪装/绕过): DMG 内为 Swift+AppKit 应用；以「系统偏好设置」标题和苹果 ToolbarAdvanced 图标弹出原生对话框，借系统身份降低戒心。
- Step 3 (诱骗界面与交互): osascript 弹出 hidden answer 密码框，文案称 macOS 需访问系统设置并要求输入密码；30 秒超时、默认空答案，%s 注入应用名。
- Step 4 (关键系统API/命令调用): Mach-O 导入 _OBJC_CLASS_$_NSTask（具备拉起 shell 能力）、libcurl.4（HTTP 外传能力）与 std::filesystem recursive_directory_iterator（递归遍历用户目录收集文件）。
- Step 5 (窃密/持久化/外传): 按 MD attack_surface 标注收集钥匙串/钱包/浏览器凭据并走 raw IP HTTP 回传；静态 JSON 截断处未给出实际端点，标注[同族动态行为参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- dmg.scripts[0] 直接给出完整 osascript：display dialog "macOS needs to access System settings ... Please enter your password[.]"，with title "System Preferences"、with icon file "...ToolbarAdvanced[.]icns"、hidden answer、giving up after 30。
- 内层 Mach-O（x86_64，ncmds=38，sym_count=1022）导入 _OBJC_CLASS_$_NSTask 与 libcurl.4，具备命令执行与 HTTP 通信能力。
- 导入 __ZNSt3__14__fs10filesystem28recursive_directory_iteratorC1ERKNS1_4pathENS1_17directory_optionsEPNS_10error_codeE 等符号，具备递归文件遍历能力。
- DMG 元数据：status=ok、decompressed_bytes=3248640、has_bg_image=true；内层 Mach-O runtimes=[Swift]、frameworks 含 AppKit/Foundation。

> **静态 vs 动态边界诚实声明**：假密码框的原文、标题、图标、hidden answer 与 30 秒超时均由 DMG 脚本明文字节直接证实；密码提交后的具体窃密文件清单与 C2 端点未在截断的静态 JSON 中出现，按 AMOS 家族与 MD attack_surface 标注为同族动态参考。
<!-- HARMONYOS_REPRO_END -->
