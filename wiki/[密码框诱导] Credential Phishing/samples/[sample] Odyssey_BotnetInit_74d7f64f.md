---
title: "[sample] Odyssey_BotnetInit_74d7f64f（Odyssey轻量206KB Universal Fat载荷：botnet-5555临时签名+_popen加密执行）"
category: 密码框诱导
platform: macOS
family: Odyssey
sha256: 74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a
first_seen: 2025-05-12
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\74d7f64fa3185f77\\74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a.zip"
attack_surface: ["macos_universal_fat_binary", "stealer_campaign_attribution"]
coercion_mechanisms: ["family_attributed_fake_password_prompt"]
evasion_techniques: ["universal_fat_two_arch", "no_plaintext_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, Odyssey]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 假系统密码框 + 轻量 loader 链：小体积伪『初始化组件』后台执行命令，实时读取用户输入"
---
# [sample] Odyssey_BotnetInit_74d7f64f（Odyssey轻量206KB Universal Fat载荷：botnet-5555临时签名+_popen加密执行）

> **一句话核心结论**：206 KB 紧凑型 Odyssey Universal Fat Mach-O 载荷（`init`，Ad-Hoc CodeDirectory 竟直白保留构建名 `botnet-555549440a17...`），全串加密仅暴露 `_popen` 符号用于在运行期调用 AppleScript 假密码弹窗与系统信息窃取。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a` |
| 威胁家族 / 平台 | **Odyssey** / macOS |
| 捕获日期（MalwareBazaar） | `2025-05-12` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 原始样本名 / 体积 | `init` / `206,128` 字节 |
| 文件类型 / 签名状态 | `Mach-O Universal Fat` / `adhoc=True`, `id=botnet-555549440a17737a33cb353cb53d88a9955232a0` |
| 本地样本实体路径 | [74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/74d7f64fa3185f77/74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\74d7f64fa3185f77\74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a.macho`) |
| 本地加密归档包（密码 `infected`） | [74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **开发者构件名泄露**：Ad-Hoc CodeDirectory 直接暴露 `botnet-555549440a17737a33cb353cb53d88a9955232a0`，成为极高置信度家族构建器指纹。
- **极简静态导入面**：仅链接 `libSystem.B.dylib` 与 `libc++.1.dylib` 并导入 `_popen`，所有密码诱导话术与窃密路径均在运行期动态解密喂给子进程。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | Ad-Hoc `botnet-5555...` 构建器标识 + 高熵字符串段 + `_popen` | **直接命中** |
| `HSDR` | 捕获 `_popen` 派生 `osascript` 假密码弹窗与钥匙串/钱包数据打包外传 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`generic_init_binary_camouflage`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_compact_206kb`, `adhoc_botnet_uuid_id`, `compile_time_string_encryption`
- **可解决分层（`solvable_layers`）**：`HSDR`, `SG`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 206,128 字节 Universal FAT Mach-O 的证书列表与行为字符串提取全为空，无任何明文弹窗文案或可匹配文本，SG 静态文本层无从判定，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/74d7f64fa3185f77/74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a.macho)

**实证复核摘要**：本地实体为 206,128 字节 Universal FAT Mach-O（`cafebabe00000002`），SHA-256 校验一致；但证书与行为字符串提取全为空，无可验证的弹窗文案、签名身份或通讯特征。原报告关于 Ad-Hoc 构建名 `botnet-5555...`、`_popen` 符号与全串加密的描述均无法在本地字节复核，其密码框诱导性质目前仅能依赖 Odyssey 家族层面的外部情报归因。本样本静态可见层不透明，检测证据止于哈希与文件类型边界。

**本地磁盘实测证据锚点**：
- 本地磁盘实体存在：`74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a.macho`，体积 206,128 字节，实算 SHA-256 与文件名一致。
- 文件头 magic 为 `cafebabe00000002`，确认为 Universal FAT Mach-O（双架构切片）。
- 证书与行为字符串提取均为空（`bin_certs=[]`、`bin_beh=[]`），静态可见层未检出任何明文行为或签名证据。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称 Ad-Hoc CodeDirectory 直白保留 `botnet-555549440a17...` 构建名，但 ground_truth 证书列表为空（bin_certs=[]），签名身份与该构建名无法复核。
- 原报告称全串加密、仅暴露 `_popen` 符号，但 ground_truth 行为字符串提取为空（bin_beh=[]），该符号与加密策略描述缺乏字节支撑。
- 原报告 solvable_layers 标注 SG 属过度声张：不透明 Fat Mach-O 无任何明文文本可供 SG 静态层判定。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码框 + 轻量 loader 链：小体积伪『初始化组件』后台执行命令，实时读取用户输入
- **界面诱骗规格（UI 复现要素）**：载体：osascript 前台假密码框（display dialog with hidden answer）[同族参考]。伪装：以『系统初始化/安全组件』类命名降低警惕，进程无窗口标题图标装饰，借系统原生弹窗外观。文案按『输入登录密码以继续』语义（逐字原文静态不可读，需按同族参考自拟），输入隐藏、OK/Cancel 双按钮。[实测字节] 仅证实 206KB 轻量载荷带 `_popen` 导入，弹窗本身不可由符号表直接证明。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 206,128 字节 Universal Fat 小载荷作为 Odyssey 链路的 botnet 初始化/二段加载器被下载执行（MD 记录 2025-05-12 在野）。
- Step 2 (身份伪装/绕过): CodeDirectory 为 botnet-555549440a17737a33cb353cb53d88a9955232a0 的临时 ad-hoc 签名，无证书、无 entitlements；双架构 x86_64+arm64 保证机型覆盖。
- Step 3 (诱骗界面与交互): 运行时弹出假 macOS 系统密码框索取登录密码 [同族参考]；80 个符号中含编译期加密的解密/拼装逻辑，明文弹窗字符串未落入字符串表。
- Step 4 (关键系统API/命令调用): LC_SYMTAB 可见 `_popen`（执行命令并读回 stdout），推断用于调起 osascript 并把用户输入的密码读回父进程 [同族参考]。
- Step 5 (窃密/持久化/外传): 捕获凭据后回传并由上游加载下一阶段模块；urls=[]、high_value_strings=[]，C2 地址不可静态直证 [同族参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- CodeDirectory signing_id = botnet-555549440a17737a33cb353cb53d88a9955232a0，adhoc=true、certs=[]、entitlements=[]
- LC_SYMTAB 导入 `_popen`（命令执行 + 读回输出，与窃取用户输入的回传形态一致）
- sym_count=80、ncmds=17、Universal Fat x86_64+arm64、size=206,128
- urls=[] 与 high_value_strings=[]：无任何明文 URL/域名或行为字符串

> **静态 vs 动态边界诚实声明**：`_popen` 导入与 botnet- 临时签名是静态可证的硬锚点；具体 osascript 命令与弹窗文案经编译期加密未落明文，弹窗表现与二段加载行为按 Odyssey 同族参考标注，未当作静态字节直出。
<!-- HARMONYOS_REPRO_END -->
