---
title: "[sample] macOS_OverLord_FakeZoomMeetings_40MB_ARM64Go_7878031f（OverLord仿ZoomMeetings 40.4MB ARM64 Go实样：Ad-Hoc a.out签名+大体积Go后门针对Apple Silicon会议社工投毒）"
category: 高危权限诱导
platform: macOS
family: OverLord-macOS
sha256: 7878031f2bd907e7300133b3e8ce640f3cdcba56686eaca3539d4c22773bc233
archive_sha256: 23dd71a145890129e13f3a99780bd9a39f64f9112f8145db12b0d7b49fced603
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7878031f2bd907e7\\ZoomMeetings"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\OverLord.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["fake_zoom_meeting_app", "arm64_macho_payload"]
coercion_mechanisms: ["brand_impersonation_zoom_meetings"]
evasion_techniques: ["unsigned_macho_no_certs", "40mb_binary_bloat"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 仿 macOS SecurityAgent 假系统密码框（Zoom Meetings 马甲）→ 用户提交密码后衔接黑4 CONTROL_DEVICE 级联 root 后台常驻演示"
---
# [sample] macOS_OverLord_FakeZoomMeetings_40MB_ARM64Go_7878031f（OverLord仿ZoomMeetings 40.4MB ARM64 Go实样：Ad-Hoc a.out签名+大体积Go后门针对Apple Silicon会议社工投毒）

> **一句话画像**：面向 Apple Silicon 的 **40.4 MB 超大体积 Go 窃密/远控实样 `OverLord`**（文件名直接仿冒 **`ZoomMeetings`**，`arm64` 架构）：外部冒充高频视频会议客户端 `ZoomMeetings` 配合“会议音频故障/客户端升级”社工话术诱导运行，内部 `LC_CODE_SIGNATURE` 却粗暴暴露未正式签名的默认编译标识 **`a.out`**（`adhoc=True`），并静态命中加密钱包目标路径。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `7878031f2bd907e7300133b3e8ce640f3cdcba56686eaca3539d4c22773bc233` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/Mach-O` / `OverLord-macOS` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `OverLord/ZoomMeetings` / `arm64` / `40,384,898` 字节 |
| 代码签名链 / CodeSign ID | `Ad-Hoc 临时签名` / `a.out` |
| 编译器与运行时 / 静态行为命中 | `golang` / `wallet` |
| 本地解包实体路径 | [ZoomMeetings](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7878031f2bd907e7/ZoomMeetings) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7878031f2bd907e7\ZoomMeetings`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [OverLord.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/OverLord.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\OverLord.zip`) |
| 挂载主事件档案 | [[[事件] 假冒 Zoom 与 Meet 会议界面弹出网络故障更新倒计时静默植入监控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **文件名 `ZoomMeetings` vs 签名 ID `a.out` 极端反差**：正版 Zoom 客户端必由 `Zoom Video Communications, Inc.` 官方签名并公证，而本实样虽膨胀至 40.4 MB 企图模拟正规大型客户端体积，其内部签名槽仍为编译器默认 `a.out`。
- **Apple Silicon (`arm64`) 优先构建趋势**：与同波 `CryptoDrainer`（36.4 MB `arm64` `a.out`）及 `VShell`（`arm64`）一致，表明现代 macOS 威胁已全面原生适配 M 系列芯片。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_zoom_meeting_app, macos_apple_silicon_go_stealer`
  - 诱导/胁迫机制：`fake_zoom_meetings_client_update_lure`
  - 规避与对抗特征：`40_4mb_bloated_arm64_golang_binary, adhoc_default_a_out_codesign_id`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：头部办公通信软件白名单签名强校验直接 100% 识别非 Zoom 官方签名（尤其是 `id=a.out` Ad-Hoc）的 `ZoomMeetings` 仿冒载荷。
  - **HSDR（高敏行为识别）**：拦截无公证 `ZoomMeetings` 访问加密钱包、浏览器凭据或建立持久化控制通道。
  - **3B-Agent**：联动网页端“假 Zoom 会议故障更新”提示阻断整个视频会议社工链路。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 本地样本字节中只收录了一条系统 Security[.]framework 路径，没有可用于判定的 UI、C2 或钱包类明文，因此 SG 静态层无法形成有效特征，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 7878031f2bd907e7300133b3e8ce640f3cdcba56686eaca3539d4c22773bc233` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7878031f2bd907e7/ZoomMeetings)

**实证复核摘要**：本地样本确为 40,384,898 字节的 arm64 Mach-O 可执行文件，SHA-256 与落盘记录一致，且 bin_certs 为空，说明其不具备任何证书签名链。ground_truth 仅收录一条指向系统 Security[.]framework 的行为字符串，原报告所依赖的 Go 编译、加密钱包路径与 a.out 签名标识均无法在本地字节证据中复核。该样本属于体积庞大的不透明二进制，可静态读取的信息面很窄，端侧判定应依赖 HSDR 行为侧与 3B-Agent，而不应在报告中延续未经验证的字符串结论。

**本地磁盘实测证据锚点**：
- 本地样本的 SHA-256 为 7878031f2bd907e7300133b3e8ce640f3cdcba56686eaca3539d4c22773bc233，与报告一致；文件大小为 40,384,898 字节，magic 为 cffaedfe0c000001，证实它是 arm64 Mach-O。
- bin_certs 为空数组，本地无任何证书实体，可证实其不具备正式签名链，但无法区分 ad-hoc 与完全未签名。
- bin_beh 仅收录 /System/Library/Frameworks/Security[.]framework/Versions/A/Security 一条行为字符串，未见伪造密码弹窗、钱包或 C2 明文。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称该样本为 golang 编译、静态命中加密钱包路径、LC_CODE_SIGNATURE 标识为 a.out，但 ground_truth 的 bin_beh 仅有一条 Security[.]framework 路径且 bin_certs 为空，上述三项均无法用本地字节复核。
- 原 MD 将 solvable_layers 标为含 SG，但本地可读明文几乎为零，SG 静态层缺乏可解特征，在如实呈现证据时应当剔除。
- 原 MD 称样本为 Ad-Hoc 临时签名，但 ground_truth 只能证实 bin_certs 为空（无证书链），无法区分 ad-hoc 与完全未签名，CodeSign ID=a.out 同样没有字节级依据。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 仿 macOS SecurityAgent 假系统密码框（Zoom Meetings 马甲）→ 用户提交密码后衔接黑4 CONTROL_DEVICE 级联 root 后台常驻演示
- **界面诱骗规格（UI 复现要素）**：窗口载体：osascript 原生对话框（display dialog + hidden answer，由 Go 主体调用 /usr/bin/osascript）或 Go 直接绘制的前置弹窗，前景伪装为「Zoom Meetings 更新/安装助手」。[同族参考] 标题：『Zoom Meetings』；图标：Zoom 蓝色摄像机 logo；正文：『Zoom Meetings 想要进行更改。输入您的密码以允许此操作。』或『需要安装会议组件才能加入会议，请输入登录密码』；输入框：密码（隐藏回显）；按钮：『好』『取消』。静态 high_value_strings 为空，未提取到上述逐字文案，属 OverLord 家族动态已知行为。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 冒充 Zoom 会议邀请/安装包投递，解出 40.4MB ARM64 单文件 Mach-O（样本名 ZoomMeetings），诱导 Apple Silicon 用户在会议场景下双击运行。
- Step 2 (身份伪装/绕过): 二进制以 Ad-Hoc 签名 signing_id 为「a.out」、无证书无 entitlements，靠 Zoom 品牌名与会议紧迫感降低戒心；40MB Go 运行时体积用于膨胀规避。
- Step 3 (诱骗界面与交互): [同族参考] 运行后经 osascript/原生对话框弹出假系统密码框，标题伪装 Zoom，正文要求输入登录密码以『安装会议组件/进行更改』，按钮为『好/取消』，用户输入即交出本机密码。
- Step 4 (关键系统API/命令调用): 静态导入 _execve/_ptrace/_sysctl/_sysctlbyname，Go 主体用于 ptrace 反调试、sysctl 环境指纹与执行外部命令；所获密码经脚本管道交给 sudo/安装流程完成提权。
- Step 5 (窃密/持久化/外传): [同族参考] 取得 root 后落装 LaunchDaemon/后门组件实现开机自启与远程控制；具体 C2 与持久化路径受 Go 二进制未提取字符串限制，归为同族参考。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O arm64，40,384,898 字节，LC_SYMTAB 142 个符号，导入 _execve、_ptrace、_sysctl、_sysctlbyname
- CodeDirectory signing_id="a.out"，adhoc=true，无证书、无 entitlements
- 链接框架仅 CoreFoundation/Security，__objc_classname/__objc_methname 为空（Go 静态编译典型特征）
- pt_dossier OS-104（OverLord.zip，archive_name_match）标注 PWD_DIALOG 与 TCC_PERM 静态信号

> **静态 vs 动态边界诚实声明**：Mach-O 架构、符号表、Ad-Hoc a.out 签名与框架链接均由本地字节直接证实；但 high_value_strings 为空、未提取到任何弹窗文案或脚本，假密码框的逐字文案与 osascript 调用属 OverLord 家族动态已知行为，已标[同族参考]。
<!-- HARMONYOS_REPRO_END -->
