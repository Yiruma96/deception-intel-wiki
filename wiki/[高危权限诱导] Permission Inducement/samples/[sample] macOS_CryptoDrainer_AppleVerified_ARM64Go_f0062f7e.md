---
title: "[sample] macOS_CryptoDrainer_AppleVerified_ARM64Go_f0062f7e（CryptoDrainer仿苹果系统名com.apple.verified 36.4MB ARM64 Go实样：硬编码C2 138.124.118.69:8133+DrainEnabled与Keychain全量收割结构体）"
category: 密码框诱导
platform: macOS
family: CryptoDrainer-macOS
sha256: f0062f7e70e61493684a2f60748a475168e155bc2502163c844c42e87692abd0
archive_sha256: be20f00420e81143ea78d1726b1c437f00cc46a84eb5af11979b57835f7e2bec
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f0062f7e70e61493\\com.apple.verified"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\CryptoDrainer.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["apple_system_name_impersonation", "unsigned_arm64_go_binary", "security_framework_reference"]
coercion_mechanisms: ["none_observed_in_bytes"]
evasion_techniques: ["com_apple_verified_identity_camouflage", "unsigned_binary"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5·侧载裸二进制冒充系统组件、后台静默收割（鸿蒙 PC）：构建无窗口后台 HAP（或侧载 ELF），包名/进程名冒充系统组件（com.huawei.* 或“系统更新”），由 backgroundTaskManager 或 taskpool 常驻并延迟触发；①用 ohos.pasteboard 读取并替换剪贴板中的钱包地址（复刻 generalPasteboard 劫持）；②用 ohos.security.asset 读取凭据库，模拟 Keychain 全量收割；③用 relationalStore/sqlite 收割本地数据；④外传至 hxxp://138[.]124[.]118[.]69:8133；安装环节复刻 macOS 未签名二进制需用户手动放行、绕过 Gatekeeper 的侧载路径。"
---
# [sample] macOS_CryptoDrainer_AppleVerified_ARM64Go_f0062f7e（CryptoDrainer仿苹果系统名com.apple.verified 36.4MB ARM64 Go实样：硬编码C2 138.124.118.69:8133+DrainEnabled与Keychain全量收割结构体）

> **一句话画像**：面向 Apple Silicon 的 **36.4 MB Go 加密钱包清空与钥匙串窃密实样 `CryptoDrainer`**（文件名公然冒充苹果系统组件 **`com.apple.verified`**，`arm64` Ad-Hoc `id=a.out`）：静态完整还原其硬编码 C2 端点 **`hxxp://138[.]124[.]118[.]69:8133`** 及核心业务结构体字段 **`KeychainFile`、`DrainEnabled`、`KeychainRecordBrowserPayload`、`LocalState`、`HistoryEntry`**，集“系统钥匙串提取 + 浏览器密码解密 + 链上钱包自动化清扫”于一体。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `f0062f7e70e61493684a2f60748a475168e155bc2502163c844c42e87692abd0` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `CryptoDrainer-macOS` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `CryptoDrainer/com.apple.verified` / `arm64` / `36,364,178` 字节 |
| 代码签名链 / CodeSign ID | `Ad-Hoc 临时签名` / `a.out` |
| 编译器与运行时 / 静态行为命中 | `golang, objc` / `keychain, wallet` |
| 本地解包实体路径 | [com.apple.verified](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f0062f7e70e61493/com.apple.verified) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f0062f7e70e61493\com.apple.verified`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [CryptoDrainer.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/CryptoDrainer.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CryptoDrainer.zip`) |
| 挂载主事件档案 | [[[事件] ShadowVault弹出高仿macOS系统密码框窃取钥匙串与加密钱包]] |

## 2. 实际攻击手法与静态逆向实证

- **伪 `com.apple.verified` 却带 `a.out` 临时签名铁证**：文件命名刻意模仿苹果受信任系统服务，但代码签名槽直接暴露 `a.out` Ad-Hoc 临时签名，静态一秒穿帮。
- **完整资产清扫符号实证**：二进制明文保留 `DrainEnabled` 与 `KeychainRecordBrowserPayload` 等符号，直接证实桌面窃密器已与 Web3 资产 Drainer 深度合流。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_keychain_and_wallet_drainer, macos_apple_system_name_impersonation`
  - 诱导/胁迫机制：`com_apple_verified_system_identity_camouflage`
  - 规避与对抗特征：`36_4mb_arm64_golang_adhoc_a_out, hardcoded_ip_port_c2_8133, browser_localstate_keychain_drain_engine`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接阻断文件名带 `com.apple.*` 前缀却为 Ad-Hoc `a.out` 签名的伪造系统二进制，叠加 Go 符号 `DrainEnabled`/`KeychainRecordBrowserPayload` 与硬编码非标准端口 IP。
  - **HSDR（高敏行为识别）**：实时阻断非系统签名进程同时读取 `Local State`/Keychain/钱包目录并向 `138[.]124[.]118[.]69:8133` 外传。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`browser_exploit_or_drainer`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 该文件为 Go 编译的 arm64 Mach-O，含可扫描的明文字符串与符号表，非全加密体，SG 具备基础可解性；但 ground_truth 行为面仅一条系统框架路径，SG 可验证的恶意面十分有限。
- **落盘二进制精确校验**：`SHA-256 = f0062f7e70e61493684a2f60748a475168e155bc2502163c844c42e87692abd0` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f0062f7e70e61493/com.apple.verified)

**实证复核摘要**：该实样为 36,364,178 字节的 arm64 Mach-O Go 二进制，文件名 com.apple.verified 公然冒充苹果系统组件且 bin_certs 为空（无签名），冒充身份本身构成高可疑信号。但 ground_truth 的行为面仅呈现一条 Security[.]framework 路径引用，原 MD 声称的硬编码 C2 hxxp://138[.]124[.]118[.]69:8133 及 KeychainFile、DrainEnabled 等清空器结构体字段均无法在本地字节层复核。应保留 SG/HSDR 对 Go 明文字符串与 Mach-O 元数据的静态检测能力，但将结论降级至静态元数据加行为边界层，C2 与窃密引擎相关断言待补证。

**本地磁盘实测证据锚点**：
- 本地落盘文件 com.apple.verified 体积 36,364,178 字节，实际 SHA-256 为 f0062f7e70e61493684a2f60748a475168e155bc2502163c844c42e87692abd0，与 MD 声明一致
- magic cffaedfe0c000001 确证为 arm64 架构 Mach-O 64 位可执行体，bin_certs 为空，即无任何签名证书
- bin_beh 仅检出 /System/Library/Frameworks/Security[.]framework/Versions/A/Security 一条系统框架路径，未见 MD 所述硬编码 IP/端口或钱包清空相关字符串

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称的硬编码 C2 hxxp://138[.]124[.]118[.]69:8133 及 KeychainFile、DrainEnabled、KeychainRecordBrowserPayload、LocalState、HistoryEntry 等 Go 结构体字段，在 ground_truth 的 bin_beh 中完全缺失，无法复核
- MD 称其为 Ad-Hoc 临时签名（CodeSign ID a.out），但 ground_truth 的 bin_certs 为空，连 ad-hoc 签名记录也未检出
- MD 的静态行为命中 keychain、wallet 未在 ground_truth 呈现，bin_beh 唯一条目仅为 Security[.]framework 路径引用，不足以区分恶意与正常组件
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5·侧载裸二进制冒充系统组件、后台静默收割（鸿蒙 PC）：构建无窗口后台 HAP（或侧载 ELF），包名/进程名冒充系统组件（com.huawei.* 或“系统更新”），由 backgroundTaskManager 或 taskpool 常驻并延迟触发；①用 ohos.pasteboard 读取并替换剪贴板中的钱包地址（复刻 generalPasteboard 劫持）；②用 ohos.security.asset 读取凭据库，模拟 Keychain 全量收割；③用 relationalStore/sqlite 收割本地数据；④外传至 hxxp://138[.]124[.]118[.]69:8133；安装环节复刻 macOS 未签名二进制需用户手动放行、绕过 Gatekeeper 的侧载路径。
- **界面诱骗规格（UI 复现要素）**：[实测字节/元数据] 无诱骗界面可还原：coercion_mechanisms=none_observed_in_bytes，符号表中 objc_classes 为空，无 NSAlert/NSWindow 等 ObjC UI 类，也没有 osascript/display dialog 的字符串证据；唯一的伪装载体是裸 Mach-O 的文件名 com.apple.verified（仿 Apple 系统身份），以及它未签名的状态。[同族参考] CryptoDrainer 类窃密器在运行期不显示窗口、不提示，全部动作在后台完成，因此不提供任何文案或按钮。[演示设计建议·非样本实测] 若评测需要可视化“系统马甲”，仅需在访达/进程/安装器层面显示伪造名称与通用系统图标，不要伪造任何弹窗。本样本的欺骗方式是“不出现”，而非“弹出”。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 36.4MB ARM64 Go 裸 Mach-O 二进制，固定命名 com.apple.verified 分发，无代码签名（unsigned_binary）；投递渠道静态不可见（Go 静态链接无安装器字符串），按同族 CryptoDrainer 常见恶意广告/假钱包站点方式复现（[同族参考]）。
- Step 2 (身份伪装/绕过): 以“Apple 系统组件”文件/进程名冒充系统身份（apple_system_name_impersonation），降低用户怀疑；无签名，首次运行需用户右键“仍要打开”或终端 chmod+x 强开以绕过 Gatekeeper；无 Info.plist/LSUIElement 实证（裸二进制无 App Bundle），天然无 Dock 图标、无窗口，等效后台隐身。
- Step 3 (诱骗界面与交互): 无诱骗交互。静态未见假密码框、系统弹窗或权限索取文案（coercion_mechanisms=none_observed_in_bytes），用户感知层面只有一个“苹果系统名进程静默运行”；方案 A 据此不归入密码框诱导，而按冒充系统身份归入行为5。
- Step 4 (关键系统API/命令调用): 链接 Security.framework 指向 Keychain 凭据访问；ObjC 侧唯一桥接 generalPasteboard（读写 NSPasteboard，用于劫持钱包地址）；cgo 内嵌 sqlite3 全家族（open_v2/step_internal/backup_step/create_function），用于本地数据收割与索引；Foundation/CoreFoundation 支撑常驻逻辑。
- Step 5 (窃密/持久化/外传): 按 MD 节选，样本内置 DrainEnabled 开关与 Keychain 全量收割结构体，硬编码 C2 hxxp://138[.]124[.]118[.]69:8133，窃得凭据/钱包数据后外传；持久化机制未见静态明文证据（Go 裸二进制、符号表精简），不排除内存加载或外部安装逻辑。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O arm64，ncmds=23，sym_count=724，frameworks=[AppKit, CoreFoundation, Foundation, Security, libobjc.A]，runtimes=[]
- objc_classes=[] 且 objc_methods 仅 ["generalPasteboard"]（系统剪贴板桥接，无任何 ObjC UI/弹窗类）
- api_symbols 导入 __cgo_39a0643e1213_Cfunc__sqlite3_open_v2 / sqlite3_step_internal / sqlite3_backup_step / sqlite3_create_function 等 sqlite3 cgo 全家族符号

> **静态 vs 动态边界诚实声明**：本次 deep_gt 被截断（api_symbols 止于 sqlite3_commit_hook，signing_id/Info.plist/high_value_strings/decrypted/dmg 不可见），直接字节实证仅限架构、符号表、框架链接与空 ObjC UI 类；Keychain 收割结构体、DrainEnabled 与 C2 引用自随附 MD 节选。Go 静态链接使投递渠道/持久化/外传协议无法纯静态还原，已标注边界；“无诱骗 UI”系基于 coercion_mechanisms=none_observed_in_bytes 与零 ObjC UI 类的高置信行为边界而非绝对证明。
<!-- HARMONYOS_REPRO_END -->
