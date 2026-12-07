---
title: "[sample] macOS_NotnullOSX_SystemClient_GoUniversalDscl_ff7f0c39（notnullOSX双架构29.1MB Go窃密后门：伪装com.system.client签名ID+dscl验密+加密钱包窃取与跨架构覆盖）"
category: 密码框诱导
platform: macOS
family: notnullOSX
sha256: ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9
archive_sha256: 95328f6b1136e01b06a3e9d7fd9597b13d03badef4c86bdd3e3dd969d21d34fe
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ff7f0c39aa90ed8f\\ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\notnullOSX.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["universal_fat_go_implant", "security_framework_linkage"]
coercion_mechanisms: ["no_static_coercion_evidence"]
evasion_techniques: ["dual_arch_universal_fat", "no_signature_certs_extracted"]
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
harmony_demo_mapping: "黑1A·ArkUI 假系统密码框（以 signing_id 冒充系统组件“com.system.client”的“System Client”身份弹窗索取密码）；后续链路映射黑2B·ohos.permission.ACCESS_USER_FULL_DISK 全盘读取与黑4·CONTROL_DEVICE 级联控制（pt_dossier inferred_harmony_permissions）"
---
# [sample] macOS_NotnullOSX_SystemClient_GoUniversalDscl_ff7f0c39（notnullOSX双架构29.1MB Go窃密后门：伪装com.system.client签名ID+dscl验密+加密钱包窃取与跨架构覆盖）

> **一句话画像**：29.1 MB Universal Fat 双架构 Go 窃密/后门实样 **`notnullOSX`**（`ff7f0c39aa90`）：通过 Ad-Hoc 签名伪造系统客户端标识 **`com.system.client`**，静态命中 **`dscl`** 本地口令校验、`sw_vers` 系统侦察、`.tar.gz` 打包与加密钱包目标字符串，覆盖 Intel 与 Apple Silicon 全系列 Mac 终端。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `notnullOSX` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `notnullOSX/ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9` / `Universal Fat` / `29,108,560` 字节 |
| 代码签名链 / CodeSign ID | `Ad-Hoc 临时签名` / `com.system.client` |
| 编译器与运行时 / 静态行为命中 | `golang` / `wallet` |
| 本地解包实体路径 | [ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ff7f0c39aa90ed8f/ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ff7f0c39aa90ed8f\ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [notnullOSX.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/notnullOSX.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\notnullOSX.zip`) |
| 挂载主事件档案 | [[[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包]] |

## 2. 实际攻击手法与静态逆向实证

- **与 `CryptoDrainer` / `OverLord` 共同印证大型 Go macOS 窃密器潮**：三者均达 29–40 MB 级 Go 二进制体积且使用 Ad-Hoc 签名伪装 `com.system.client`/`com.apple.verified`/`ZoomMeetings`，证实 Go 语言凭借交叉编译与静态链接已成为 2024–2026 macOS 恶意软件首选工程栈之一。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_dscl_password_verification_stealer, macos_wallet_theft_implant`
  - 诱导/胁迫机制：`com_system_client_daemon_camouflage`
  - 规避与对抗特征：`29_1mb_universal_fat_golang_binary, adhoc_codesign_com_system_client`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截无 Apple 公证却使用 `com.system.client` 伪系统标识的 29 MB Universal Fat Go 可执行文件。
  - **HSDR（高敏行为识别）**：监控无签名 Go 进程调用 `dscl` 校验口令、打包 `.tar.gz` 钱包目录并外传。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 的 bin_beh 仅有一条 Security[.]framework 系统框架路径，无任何恶意行为明文串可供静态规则层命中，按零信任原则剔除 SG，避免盲目标注。
- **落盘二进制精确校验**：`SHA-256 = ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ff7f0c39aa90ed8f/ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9)

**实证复核摘要**：该样本经本地磁盘实测确为 29.1 MB 的双架构 Universal Fat Mach-O（cafebabe00000002），哈希与落盘记录一致，可信度仅止于文件身份层面。行为取证极为稀薄：bin_beh 仅提取到一条 Security[.]framework 系统路径引用，bin_certs 为空，原报告所依赖的 dscl 验密、钱包目标字符串、.tar.gz 打包以及 com.system.client 签名标识，在本次 ground_truth 中均无对应字节。此类大型 Go 编译产物在字符串层近乎不透明，静态判定应诚实收敛至元数据与行为边界，不应继续沿用无法复核的 IOC 叙事，亦不应将其标注为可被 SG 覆盖的样本。

**本地磁盘实测证据锚点**：
- 实样 SHA-256 与磁盘实测值完全一致（ff7f0c39aa90ed8f...），体积 29,108,560 字节，magic 为 cafebabe00000002，确证为双架构 Universal Fat Mach-O。
- bin_beh 仅命中一条路径：/System/Library/Frameworks/Security[.]framework/Versions/A/Security，为系统安全框架引用，本身不构成恶意行为特征。
- bin_certs 为空数组，取证层面未取得任何代码签名证书或签名 ID 元数据。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD声称静态命中 dscl 本地口令校验、sw_vers 系统侦察、.tar.gz 打包与加密钱包目标字符串，但 ground_truth 的 bin_beh 仅有 Security[.]framework 一条，上述 IOC 全部无法复核。
- 原MD声称 Ad-Hoc 临时签名且 CodeSign ID 为 com.system.client，但 ground_truth 的 bin_certs 为空数组，未提取到任何签名证书链，该签名标识无字节支撑。
- 原MD的 coercion_mechanisms『com_system_client_daemon_camouflage』与 attack_surface『macos_dscl_password_verification_stealer / macos_wallet_theft_implant』均超出实测证据边界。
- 归入[密码框诱导]目录缺乏静态 UI 诱导证据：ground_truth 中无 osascript、弹窗、网页登录框或覆盖层相关字符串，deception_subtype 暂无法定档。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码框（以 signing_id 冒充系统组件“com.system.client”的“System Client”身份弹窗索取密码）；后续链路映射黑2B·ohos.permission.ACCESS_USER_FULL_DISK 全盘读取与黑4·CONTROL_DEVICE 级联控制（pt_dossier inferred_harmony_permissions）
- **界面诱骗规格（UI 复现要素）**：窗口载体：系统原生认证对话框（osascript display dialog 隐藏输入样式）[同族参考]；身份伪装：ad-hoc 签名标识为 com.system.client，进程/窗口标题呈现“System Client”冒充 Apple 系统客户端组件；诱骗文案 [同族参考，静态未直出]：“System Client 需要您的密码才能继续。”；密码输入框+好/取消，提交后本地 dscl 校验密码并暂存；复现要点：窗口无图标或使用系统齿轮图标，营造“系统级进程”观感。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1（投递与入口）：29.1MB universal fat（x86_64+arm64）Mach-O 落地后双击执行，无公证/无开发者证书（certs=[]），首次运行需用户自行绕过 Gatekeeper [同族参考]。
- Step 2（身份伪装/绕过）：ad-hoc 签名，signing_id 精确实测为 com.system.client，冒充系统客户端组件；双架构覆盖 Intel 与 Apple Silicon，以加密钱包窃取后门形态驻留（签名实测，用途见 MD 记录）。
- Step 3（诱骗界面与交互）：弹出仿系统密码框索取登录密码，用 dscl 本地验证密码正确性后再外传（[同族参考]，pt_dossier 检出 PWD_DIALOG 信号，detected_static_signals 含 PWD_DIALOG、TCC_PERM）
- Step 4（关键系统 API/命令调用）：导入 _ptrace（反调试/防跟踪）、_sysctl/_sysctlbyname（环境探测）、_execve（拉起子进程）；链接 CoreFoundation 与 Security 以访问钥匙串（均为静态实测）；dscl 验密流程 [同族参考]。
- Step 5（窃密/持久化/外传）：读取钥匙串与加密钱包数据并外传 [MD/同族参考]；pt_dossier 映射后续过权链路（行为2/行为4，ACCESS_USER_FULL_DISK）为复现扩展项 [同族参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- code_sig 实测：signed=true、adhoc=true、signing_id='com.system.client'、certs=[]（使用 ad-hoc 签名冒充系统标识）
- macho 实测 universal fat：archs=['x86_64','arm64']，size=29,108,560，sym_count=104（Go 编译特征）
- api_symbols 实测导入 _ptrace、_sysctl、_sysctlbyname、_execve（反调试/环境探测/进程控制）
- frameworks 实测：CoreFoundation、Security（钥匙串相关框架链接）

> **静态 vs 动态边界诚实声明**：com.system.client 签名标识、ad-hoc 状态、双架构与反调试/进程控制符号均来自静态直接读取；该 Go 二进制在本轮提取中 high_value_strings/urls 为空，假密码弹窗逐字文案与 dscl 验密流程无法静态直出，依据 pt_dossier（archive_name_match；PWD_DIALOG/TCC_PERM 信号）与家族已知行为标注为同族动态参考。
<!-- HARMONYOS_REPRO_END -->
