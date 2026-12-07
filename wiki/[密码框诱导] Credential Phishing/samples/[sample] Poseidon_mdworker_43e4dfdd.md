---
title: "[sample] Poseidon_mdworker_43e4dfdd（冒充Spotlight进程mdworker_shared的Universal Fat窃密载荷）"
category: 密码框诱导
platform: macOS
family: Poseidon
sha256: 43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b
first_seen: 2026-07-14
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\43e4dfdd3c1295e5\\43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.zip"
attack_surface: ["fat_macho_universal_binary", "opaque_macos_payload"]
coercion_mechanisms: ["none_statically_verified"]
evasion_techniques: ["universal_fat_binary", "no_cleartext_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent", "Out-of-Scope-UI-Boundary"]
tags: [实测在野样本, 个案逆向剖析, 密码框诱导, Poseidon]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框：以「系统 Spotlight 索引服务需要授权」为由头弹出自定义凭据输入窗（模拟 macOS 认证对话框样式），并结合黑5 侧载包名冒充系统组件（包名/进程名伪装为 mdworker_shared 类系统守护进程，LSUIElement 式无 Dock 图标后台驻留）"
---
# [sample] Poseidon_mdworker_43e4dfdd（冒充Spotlight进程mdworker_shared的Universal Fat窃密载荷）

> **一句话核心结论**：2026-07-14 捕获的 Poseidon 通用双架构（Universal Fat，431 KB）Mach-O 窃密载荷，文件名伪装成 Apple Spotlight 系统索引进程 `mdworker_shared`，Ad-Hoc 临时签名并高度加密字符串，仅暴露 `_popen`/`_system` 符号用于运行期唤起假密码弹窗与外传。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b` |
| 威胁家族 / 平台 | **Poseidon** / macOS |
| 捕获日期（MalwareBazaar） | `2026-07-14` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案]] |
| 原始样本名 / 体积 | `mdworker_shared` / `431,696` 字节 |
| 本地样本实体路径 | [43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/43e4dfdd3c1295e5/43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\43e4dfdd3c1295e5\43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.macho`) |
| 本地加密归档包（密码 `infected`） | [43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **系统守护进程名伪装**：样本原始落盘名为 `mdworker_shared`（与 macOS 官方 CoreServices Spotlight 工作进程同名），借此混淆活动监视器与轻量日志审计。
- **签名与双架构特征**：Mach-O Universal Fat 涵盖 x86_64 与 arm64 双架构，仅具备 Ad-Hoc 临时签名（`flags=0x2`，identifier `payload-55554944f302d4343fb43b1ea8707724b594bb3f`，非官方 Apple 签名）。
- **静态字符串加密与动态执行面**：二进制仅动态链接 `libSystem.B.dylib` 与 `libc++.1.dylib`，静态可见敏感明文几乎为零，仅残留 `_popen` 与 `_system` 外部符号，表明其将 AppleScript 密码弹窗文案、目标路径与 C2 URL 全部加密编译，运行期解密后经 Shell/管道触发。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 进程名冒充 `/System/Library/Frameworks/.../mdworker_shared` 却位于非系统路径且仅为 Ad-Hoc `payload-5555...` 签名 | **直接命中** |
| `HSDR` | 捕获非系统签名二进制经 `_popen`/`_system` 拉起 `osascript` 假密码框及读取钥匙串/浏览器库 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`apple_system_daemon_name_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_binary`, `adhoc_uuid_codesign`, `string_encryption_minimal_cleartext`, `runtime_popen_system_applescript`
- **可解决分层（`solvable_layers`）**：`HSDR`, `SG`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent, Out-of-Scope-UI-Boundary` — 实测 bin_certs 与 bin_beh 均为空，431KB Fat Mach-O 无任何明文行为字符串，SG 静态层无内容可解，原报告标注 SG 属对不透明二进制的过度声称，应剔除。
- **落盘二进制精确校验**：`SHA-256 = 43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/43e4dfdd3c1295e5/43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.macho)

**实证复核摘要**：本地实测仅能确认该样本为 431,696 字节的双架构 Universal Fat Mach-O（magic cafebabe00000002），SHA-256 与文件名一致，且 bin_certs 与 bin_beh 均为空，未取得任何证书或可读行为字符串。原报告关于 _popen/_system 符号暴露、高度加密字符串、Ad-Hoc 签名及假密码弹窗链的描述均无法在本地字节中验证。按零信任口径，该二进制处于不透明行为层，静态可解性仅剩哈希与文件格式，SG 静态层应剔除，诱骗 UI 层标记为越界不可解。

**本地磁盘实测证据锚点**：
- 本地实体存在，大小 431,696 字节，magic 为 cafebabe00000002，属双架构 Universal Fat Mach-O 容器。
- 实测 SHA-256 为 43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b，与文件名一致。
- 字节级提取结果 bin_certs=[]、bin_beh=[]，未获得任何证书信息或可读行为字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称『高度加密字符串，仅暴露 _popen/_system 符号』，但 ground_truth 的 bin_beh 为空，未提取到任何符号或字符串证据，该细节不可验证。
- 原 MD 声称 Ad-Hoc 临时签名，但实测 bin_certs 为空数组，签名与证书信息均未取得。
- 原 MD 将 SG 列为可解层，与 Mach-O 无明文行为字符串的实测事实冲突，属静态能力过度声称（对应 E7-SG-OVERCLAIM-OPAQUE-MACHO）。
- 原 MD 的『假密码弹窗链』攻击面标签源自事件层推断，样本字节中无对应明文 UI 证据；frontmatter 亦缺 source_pool 字段（E8-MISSING-SOURCE-POOL）。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框：以「系统 Spotlight 索引服务需要授权」为由头弹出自定义凭据输入窗（模拟 macOS 认证对话框样式），并结合黑5 侧载包名冒充系统组件（包名/进程名伪装为 mdworker_shared 类系统守护进程，LSUIElement 式无 Dock 图标后台驻留）
- **界面诱骗规格（UI 复现要素）**：窗口载体：无 Dock 图标的后台进程唤起原生模态窗口（macOS 侧对应 NSAlert / osascript display dialog 的 hidden answer 密码框）；标题图标伪装：以 Spotlight / mdworker_shared 系统索引进程名义发起（文件名与进程名均已静态证实为 mdworker 伪装[实测字节]）；诱骗文案：静态字节中无任何明文弹窗文本（high_value_strings 为空），故文案为[同族参考]——Poseidon 家族典型话术为「系统需要验证您的密码以完成 Spotlight 索引/系统更新」，即要求用户输入登录密码以“继续索引”或“安装必要组件”；按钮设计：单个「好 / Continue」确认键 + 密码输入框（字符掩码显示），不提供取消以外的替代路径；输入内容经 _popen/_system 管道回传

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以 Universal Fat Mach-O（x86_64 + arm64）形式分发，文件名伪装为系统 Spotlight 索引进程 mdworker_shared，诱导用户或第三方 loader 直接执行[实测字节：archs=['x86_64','arm64']，fileName 含 mdworker]
- Step 2 (身份伪装/绕过): 采用 ad-hoc 签名（signing_id=payload-55554944f302d4343fb43b1ea8707724b594bb3f，adhoc=true，entitlements 为空、无证书链），规避正常开发者身份校验；进程名冒充系统组件以降低用户与 EDR 警觉[实测字节]
- Step 3 (诱骗界面与交互): 弹出伪装成系统认证的密码输入模态框，以「Spotlight 索引服务需要授权」为由索要登录密码[同族动态行为参考，静态明文为空]
- Step 4 (关键系统API/命令调用): 导入 _system / _popen 用于执行 shell 命令并回收输出（典型用于 osascript 弹窗与 security 钥匙串读取、dscl 校验），_dlopen 用于运行时加载隐藏模块以规避静态导入表检测[实测字节：api_symbols]
- Step 5 (窃密/持久化/外传): 取得用户口令后读取钥匙串/浏览器凭据并外传，同时可维持后台驻留；具体外传端点因编译期字符串加密不可静态读出[同族动态行为参考]

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 导入符号表实测：api_symbols = ['_dlopen', '_popen', '_system']（弹窗脚本执行与命令回传的管道能力）
- 代码签名实测：signed=true、adhoc=true、signing_id=payload-55554944f302d4343fb43b1ea8707724b594bb3f、entitlements=[]、certs=[]（无有效开发者身份，符合恶意 payload 特征）
- Mach-O 头实测：Universal Fat，archs=['x86_64','arm64']，ncmds=17，sym_count=50，runtimes=[]、frameworks=[]（未链接 AppKit 等 UI 框架，弹窗必走 osascript/外部脚本路径）
- 字符串实测边界：high_value_strings=[]、urls=[]、objc_classes=[]、objc_methods=[]，size=431696 字节（说明行为文案在编译期被加密/剥离，静态无法直出）

> **静态 vs 动态边界诚实声明**：文件名/进程名伪装 mdworker_shared、ad-hoc Universal Fat 结构、_system/_popen/_dlopen 导入以及“未链接任何 UI 框架”这四点由本地字节与符号表直接证实；弹窗逐字文案、钥匙串读取细节与外传域名因编译期字符串加密（high_value_strings 与 urls 均为空）无法纯静态还原，已按 Poseidon 家族已知动态行为以[同族动态行为参考]标注，未冒充静态直出。
<!-- HARMONYOS_REPRO_END -->
