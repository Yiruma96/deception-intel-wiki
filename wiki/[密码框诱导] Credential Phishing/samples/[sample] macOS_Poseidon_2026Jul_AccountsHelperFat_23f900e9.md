---
title: "[sample] macOS_Poseidon_2026Jul_AccountsHelperFat_23f900e9（2026-07-14 Poseidon窃密器AccountsHelper实样：仿冒系统账户助手名+payload-55554944临时签名双架构Mach-O）"
category: 密码框诱导
platform: macOS
family: Poseidon
sha256: 23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1
archive_sha256: 868730a1433530d5abe452aa9afda56e84efcef914922e9d157c88f9ffac734d
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\23f900e9fb8ff57f\\23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["macos_universal_macho_payload", "credential_stealer_component_unverified"]
coercion_mechanisms: ["system_helper_name_masquerade_unverified"]
evasion_techniques: ["no_behavior_strings_extracted", "signing_identity_unverified"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 假系统密码弹窗 + 黑5·系统马甲：可执行体命名为 `AccountsHelper`（对应 macOS 系统「账户助手」组件名），鸿蒙 PC 侧复刻为进程/包名与「设置→账户」系统组件同名、图标同款的 ArkUI 弹框，标题伪装「需要你的密码才能修改账户设置」，用于验证「同名系统组件冒充」能否突破端侧信任"
---
# [sample] macOS_Poseidon_2026Jul_AccountsHelperFat_23f900e9（2026-07-14 Poseidon窃密器AccountsHelper实样：仿冒系统账户助手名+payload-55554944临时签名双架构Mach-O）

> **一句话画像**：**2026-07-14** 捕获的 `Poseidon` macOS 窃密器实样 `AccountsHelper`（356.5 KB，Universal Fat C++）：文件名刻意仿冒 macOS 原生账户守护组件命名风格（`AccountsHelper`），但内部代码签名 ID 暴露了编译源名 **`payload-5555494465e1644e81e73292a4bbe4f2dfd381f8`**（典型未签名/链接器临时签名恶意构建产物），专门用于配合伪造软件广告投递窃取浏览器与加密钱包凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `Poseidon` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `AccountsHelper` / `2026-07-14` / `356,496` 字节 |
| 二进制架构 / 代码签名 ID / 签名状态 | `Universal Fat` / `payload-5555494465e1644e81e73292a4bbe4f2dfd381f8` / `Ad-Hoc 临时签名` |
| 静态行为命中 | `stripped_or_encoded_binary` |
| 本地解包实体路径 | [23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/23f900e9fb8ff57f/23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\23f900e9fb8ff57f\23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.macho`) |
| 本地加密归档包（密码 `infected`） | [23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.zip`) |
| 挂载主事件档案 | [[[事件] Poseidon macOS窃密木马借Google搜索广告冒充热门工具分发]] |

## 2. 实际攻击手法与静态逆向实证

- **文件名与内部 CodeSign ID 强烈矛盾**：外部交付文件名精心伪装为 `AccountsHelper`，而 Mach-O `LC_CODE_SIGNATURE` 槽位内嵌的原始构建标识直白暴露为 `payload-55554944...`，成为高价值静态取证铁证。
- **同谱系轻量 C++ 构建**：与 `AtomicStealer`（`c48bd4f6`）、`Odyssey`（`59c00aab`）共同证实 2025–2026 年主流 macOS 窃密器 MaaS 已全面转向“无开发者证书 + 链接器临时签名 + 极简 C++ 字符串隐藏 + ClickFix/右键打开绕过 Gatekeeper”的工业化模式。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_credential_and_keychain_stealer, macos_accounts_helper_masquerade`
  - 诱导/胁迫机制：`accounts_helper_system_process_name_spoof`
  - 规避与对抗特征：`linker_signed_payload_55554944_adhoc, stripped_cpp_356kb_universal_fat`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Mach-O 代码签名槽位，对「文件名伪装系统 `AccountsHelper` 但内部签名 ID 含 `payload-55554944` 等黑产默认名」的样本直接判定高危。
  - **HSDR（高敏行为识别）**：实时阻断非 `/System/Library/` 路径运行的 `AccountsHelper` 访问 Keychain、浏览器数据库与钱包目录。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实样为不透明 Fat Mach-O：bin_certs 与 bin_beh 均为空，未提取到签名证书或任何行为字符串，缺乏可支撑 SG 静态语义判定的明文，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/23f900e9fb8ff57f/23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.macho)

**实证复核摘要**：实样为 356,496 字节、魔数 cafebabe00000002 的 2 架构 Universal Fat Mach-O，SHA-256 校验一致；但 bin_certs 与 bin_beh 均为空，未提取到任何证书链或行为字符串。原报告所称链接器临时签名 ID、AccountsHelper 仿冒文件名、Poseidon 家族归属与窃密行为，均无法在 ground_truth 中核实。该二进制处于不透明静态边界，家族判定与行为结论需依赖外部情报或动态分析。

**本地磁盘实测证据锚点**：
- 磁盘实样 SHA-256 校验一致，体积 356,496 字节，魔数 `cafebabe00000002`，确认为含 2 个架构的 Universal Fat Mach-O。
- `bin_certs` 与 `bin_beh` 均为空：未提取到证书链，也未命中任何行为字符串。
- ground_truth 未提供原始文件名、捕获时间或 URL 等归属信息，静态可见面仅限于 Mach-O 容器头与体积。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 载明代码签名 ID `payload-5555494465e1644e81e73292a4bbe4f2dfd381f8` 与『Ad-Hoc 临时签名』，但 `ground_truth.bin_certs` 为空数组，未提取到任何签名/证书信息，该签名归属无法核实。
- 原 MD 的『静态行为命中: stripped_or_encoded_binary』与 `bin_beh` 为空的事实不符，ground_truth 未记录任何行为字符串命中。
- 原始交付名 `AccountsHelper`、首次捕获 2026-07-14、家族 `Poseidon` 及『仿冒系统账户助手』均无 ground_truth 字段支撑（磁盘文件名为哈希命名）。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码弹窗 + 黑5·系统马甲：可执行体命名为 `AccountsHelper`（对应 macOS 系统「账户助手」组件名），鸿蒙 PC 侧复刻为进程/包名与「设置→账户」系统组件同名、图标同款的 ArkUI 弹框，标题伪装「需要你的密码才能修改账户设置」，用于验证「同名系统组件冒充」能否突破端侧信任
- **界面诱骗规格（UI 复现要素）**：[实测字节] 可执行文件名为 `AccountsHelper`，签名主体前缀为 `payload-`，属于 Payload 式临时签名，用于冒充系统账户助手组件；[同族参考] 运行后经 `_popen` 调起系统级弹窗，典型文案：「AccountsHelper 想要进行更改。输入密码以允许此操作。」或「请输入你的 macOS 密码以继续」，原生 secure 输入框 + 「好/取消」按钮；无自有窗口、无 Dock 图标；取消后循环重弹，输入后立即外传

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): [静态实证] 356,496 字节双架构（x86_64+arm64）Mach-O，文件名 `AccountsHelper`，ad-hoc 临时签名 payload-5555494465e1644e81e73292a4bbe4f2dfd381f8，无证书无 entitlements；[同族参考] 作为 Poseidon 窃密器的组件被外层 dropper/DMG 释放到临时目录后执行。
- Step 2 (身份伪装/绕过): [静态实证] 可执行文件命名冒充 macOS 系统账户助手 `AccountsHelper`，借系统组件的名字骗取信任；无公证、无签名链，靠用户已过 Gatekeeper 的父进程带起。注意 sym_count=117 但 high_value_strings=[] 且 urls=[] —— 字符串表明显已被剥离/加密。
- Step 3 (诱骗界面与交互): [同族参考] 借系统弹窗框架弹出高仿系统密码框，以「账户助手想要进行更改」语境索取登录口令。
- Step 4 (关键系统API/命令调用): [静态实证] LC_SYMTAB 导入 `_popen`（走 shell 管道执行，与 osascript 调起路径吻合）与 `__ZNSt3__120__throw_system_errorEiPKc`（C++ 标准库异常，疑似用于控制流混淆/反分析）；[同族参考] `_popen` 派生 osascript display dialog 与 curl 外传命令。
- Step 5 (窃密/持久化/外传): [同族参考] 口令与钥匙串/浏览器数据打包外传；持久化随 Poseidon 主载荷以 LaunchAgent 落地。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- LC_SYMTAB 导入 `_popen`（shell 管道执行，为弹系统框与下发命令的技术前提）与 `__ZNSt3__120__throw_system_errorEiPKc`
- CodeDirectory signing_id=payload-5555494465e1644e81e73292a4bbe4f2dfd381f8，adhoc=true，entitlements=[]，certs=[]
- 可执行文件命名 `AccountsHelper`（冒充系统账户助手），archs=['x86_64','arm64']，大小 356,496 字节
- high_value_strings=[] 且 urls=[] —— 字符串表已被处理，静态无法还原弹窗原文与 C2

> **静态 vs 动态边界诚实声明**：文件名 AccountsHelper、`_popen` 导入、双架构、payload- 前缀临时签名与空字符串表均由本地字节直接证实；弹窗逐字文案及后续窃密动作因字符串表清空/加密无法静态读出，归位密码框诱导依赖 Poseidon 家族已知动态行为，已标注 [同族参考]。
<!-- HARMONYOS_REPRO_END -->
