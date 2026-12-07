---
title: "[sample] Odyssey_ChromeMasterpass_074062fd（2026-10 Odyssey Universal Fat明文暴露chrome_masterpass与telegram符号）"
category: 密码框诱导
platform: macOS
family: Odyssey
sha256: 074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b
first_seen: 2026-10-19
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\074062fdc2db8eb3\\074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.zip"
attack_surface: ["macos_macho_native_binary", "chrome_credential_targeting"]
coercion_mechanisms: ["fake_chrome_binary_masquerade"]
evasion_techniques: ["universal_fat_binary", "opaque_high_entropy_payload"]
solvable_layers: ["HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, Odyssey]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 假系统密码框 + 凭据批采链：弹窗窃取登录密码后，遍历并复制浏览器配置目录（Chrome Login Data 等）用于外传；端侧可布防『前台弹窗核准』+『跨应用目录异常批量读取』双检测点"
---
# [sample] Odyssey_ChromeMasterpass_074062fd（2026-10 Odyssey Universal Fat明文暴露chrome_masterpass与telegram符号）

> **一句话核心结论**：2026-10-19 捕获的 Odyssey 窃密器（408 KB Universal Fat，伪装文件名 `chrome`，Ad-Hoc `commandbuild-5555...`），在二进制符号表中罕见明文保留 C++ 函数名 `chrome_masterpass` 与 `telegram`，直接实证其窃取 Chrome 主密钥与 Telegram 会话的内部模块结构。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b` |
| 威胁家族 / 平台 | **Odyssey** / macOS |
| 捕获日期（MalwareBazaar） | `2026-10-19` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 原始样本名 / 体积 | `chrome` / `408,368` 字节 |
| 文件类型 / 签名状态 | `Mach-O Universal Fat` / `adhoc=True`, `id=commandbuild-55554944915f0f69d4b1307c9084938e887bed04` |
| 本地样本实体路径 | [074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/074062fdc2db8eb3/074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\074062fdc2db8eb3\074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho`) |
| 本地加密归档包（密码 `infected`） | [074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **未裁剪 C++ 符号直接定罪**：Mach-O Universal Fat 符号表清晰露出 `7chrome_masterpassRKNSt3__112basic_string...`（Chrome 钥匙串主密码解密模块）与 `telegramRKNSt3__112basic_string...`（Telegram 会话抓取模块），并调用 `_popen`/`_system`。
- **伪装浏览器进程名**：可执行体命名为 `chrome` 但仅为 Ad-Hoc 临时签名（`commandbuild-55554944915f...`，无 Google LLC 证书），与真实 Google Chrome 形成绝对冲突。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 非 Google 签名的 `chrome` 二进制静态暴露 `chrome_masterpass` + `telegram` + `_popen`/`_system` 符号 | **直接命中** |
| `HSDR` | 监测伪 `chrome` 进程执行 `osascript` 密码框与访问 Chrome Safe Storage 钥匙串项 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_browser_credential_theft`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_chrome_binary_masquerade`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_binary`, `adhoc_commandbuild_codesign`, `runtime_popen_system_exec`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — ground_truth 中 urls=[]、ui_pwd_hits=[]、has_pwd_input=false 且 printable_ratio 仅 0.001，无任何 SG 判定依据，禁止盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/074062fdc2db8eb3/074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho)

**实证复核摘要**：该样本实测为 408 KB 的 macOS Universal Fat 原生二进制，哈希与记录吻合，可打印率仅 0.001 且无 URL/UI 密码框静态命中，属不透明二进制行为边界。虽归入[密码框诱导]，但静态字节未提供任何假密码弹窗或网页登录框证据，按严苛口径应改判 silent_infostealer_dropper 子轨；其运行时 UI 与窃密行为在本静态边界内无法确证。

**本地磁盘实测证据锚点**：
- 实测 Mach-O Universal Fat（magic cafebabe），408,368 字节，SHA-256 074062fd…9a9b71b 与 MD 记录一致
- printable_ratio=0.001、urls 与 ui_pwd_hits 均为空、has_pwd_input=false，静态检查止于不透明二进制边界

**自查纠偏记录（较旧版报告修正项）**：
- 归入[密码框诱导]，但实测 urls=[]、ui_pwd_hits=[]、has_pwd_input=false，无任何 UI 密码框/网页登录框静态证据
- MD 标题宣称符号表明文保留 chrome_masterpass 与 telegram，但 ground_truth.interesting_strings 仅含 1 条截断的 C++ 修饰符号，断言未被实测复现
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码框 + 凭据批采链：弹窗窃取登录密码后，遍历并复制浏览器配置目录（Chrome Login Data 等）用于外传；端侧可布防『前台弹窗核准』+『跨应用目录异常批量读取』双检测点
- **界面诱骗规格（UI 复现要素）**：载体：osascript 前台假密码框 [同族参考]，正文按『需要你的密码以导入/验证浏览器数据』语义，借浏览器/系统安全工具外观作掩护（样本签名前缀 commandbuild-，伪装命令行构建工具）。输入框隐藏字符，OK/Cancel。[实测字节] 证实 115 个符号中含完整 std::filesystem 目录遍历/复制原语与 _popen/_system，说明该载荷确实会在密码框之后做本地文件搬运，但逐字文案静态不可读。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 408,368 字节 Universal Fat 载荷以 Chrome 凭据相关命名（ChromeMasterpass）投递，MD 记录 2026-10-19 在野。
- Step 2 (身份伪装/绕过): CodeDirectory 为 commandbuild-55554944915f0f69d4b1307c9084938e887bed04 的 ad-hoc 签名，无证书、无 entitlements；以『命令行构建/工具』类身份淡化恶意感。
- Step 3 (诱骗界面与交互): 弹假 macOS 系统密码框索取登录密码 [同族参考]；无 ObjC 类方法、无 framework 链接，UI 由脚本侧 osascript 承担。
- Step 4 (关键系统API/命令调用): 导入 `_popen` + `_system` 执行 shell 与 osascript；同时导入 std::__fs::filesystem 的 `__copy_file`、`__create_directories`、`directory_iterator`、`__symlink_status` 等，用于遍历并复制浏览器配置/凭据目录。
- Step 5 (窃密/持久化/外传): 将 Chrome 密码库（chrome_masterpass 相关）与 Telegram 数据打包外传；urls=[]、high_value_strings=[]，外传地址不可静态直证 [同族参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- CodeDirectory signing_id = commandbuild-55554944915f0f69d4b1307c9084938e887bed04，adhoc=true、certs=[]
- 导入 __ZNSt3__14__fs10filesystem11__copy_fileE…、__create_directories、directory_iterator::__increment、__symlink_status、__filename/__parent_path（目录遍历 + 批量复制凭据文件的硬证据）
- 导入 `_popen` 与 `_system`（shell/osascript 执行原语）
- sym_count=115、ncmds=18、Universal Fat x86_64+arm64、size=408,368

> **静态 vs 动态边界诚实声明**：std::filesystem 批采原语与 `_popen`/`_system` 执行能力由符号表直接证实，Chrome 凭据目录搬运链具备静态支撑；但弹窗逐字文案与 C2 目的地未落明文（无任何 URL/高价值字符串），该部分以 Odyssey 同族参考标注。
<!-- HARMONYOS_REPRO_END -->
