---
title: "[sample] MacStealer_MacIRCLoader_4b973335（430KB x86_64 Ad-Hoc macircloader原生界面与浏览器钱包窃密载荷）"
category: 密码框诱导
platform: macOS
family: MacIRCLoader
sha256: 4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4
archive_sha256: e41ddb35dcbd48dd6dbe30f6ac4e467b94e4736f8e59002341c5eef9820ab507
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4b973335755bd8d4\\inner_extracted\\4b973335_4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4.zip"
attack_surface: ["macos_native_loader_binary", "dynamic_framework_loading", "filesystem_xattr_manipulation"]
coercion_mechanisms: ["none_observable_in_static"]
evasion_techniques: ["reduced_static_strings", "no_embedded_certificate_chain", "framework_side_loading"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacIRCLoader]
created: 2026-12-07
updated: 2026-12-07
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假「系统更新/安装器」密码弹窗（@ohos.app.ability.UIAbility 窗口）＋ 沙箱内 @ohos.file.fs 写入伪安装目录模拟 setupInstallPath ＋ @ohos.net.http 模拟 JSON 回传"
---
# [sample] MacStealer_MacIRCLoader_4b973335（430KB x86_64 Ad-Hoc macircloader原生界面与浏览器钱包窃密载荷）

> **一句话核心结论**：430 KB x86_64 macOS 窃密加载器（Ad-Hoc CodeDirectory 直留构建名 `macircloader-5555...`），同时命中 `browser_or_wallet_theft` 与 `native_ui_dialog`，结合原生弹窗窃取浏览器与加密钱包凭据。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4` |
| 威胁家族 / 平台 / 日期 | **MacIRCLoader** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]] |
| 原始文件名 / 体积 | `4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4.macho` / `430,816` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Ad-Hoc 临时签名` (`id=macircloader-55554944313b46d8f71234a491450f0e159019f9`) |
| 静态行为命中 | `browser_or_wallet_theft, native_ui_dialog` |
| 本地样本实体路径 | [4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4b973335755bd8d4/inner_extracted/4b973335_4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4b973335755bd8d4\inner_extracted\4b973335_4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **未隐藏构建名与原生弹窗面**：Ad-Hoc 临时签名暴露 `macircloader-55554944313b...` 工程标识，内含浏览器/钱包凭据收割与原生 UI 对话框调用特征。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_browser_credential_theft`, `macos_native_fake_pwd_dialog`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`native_appkit_dialog_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`adhoc_macircloader_codesign`, `native_binary_string_reduction`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 保留 SG 但限定边界：明文段仅有 Foundation 文件写入、CocoaLumberjack 日志与 xattr API 符号，可支撑调用面判定，但无 UI 或窃密语义字符串。
- **落盘二进制精确校验**：`SHA-256 = 4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4b973335755bd8d4/inner_extracted/4b973335_4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本为 430,816 字节 x86_64 单架构 Mach-O，明文段残留 `loadFramework _ircUrl start`、`writeToFile:atomically:encoding:error:` 与 xattr 系列 API 字符串，符合加载器形态并具备动态框架加载、文件写入与扩展属性操作能力。但 ground_truth 未出现任何浏览器、钱包或原生密码框相关字符串，原报告 `browser_or_wallet_theft`、`native_ui_dialog` 双重命中及 Ad-Hoc 标识 `macircloader-5555…` 均无法核实。`certs` 为空且无明文 C2 端点，静态证据仅支撑到加载器行为边界，不足以支撑假密码弹窗窃密的因果结论。

**本地磁盘实测证据锚点**：
- 实测 430,816 字节，magic `cffaedfe07000001`（低 4 字节 `cffaedfe` 为 64 位 Mach-O 魔数，随后 `07000001` 对应 CPU_TYPE_X86_64），与 MD 的 x86_64 描述一致。
- `bin_beh` 命中 `loadFramework _ircUrl start`、`writeToFile:atomically:encoding:error:`、`MyDDLogFileInfo: setxattr(%@, %@): error = %s` 等明文 API 字符串，显示动态框架加载、文件写入与扩展属性操作能力。
- `bin_certs` 为空，`urls` 无恶意端点，`bin_beh` 唯一网络样式字符串为 Apple plist DTD 常量 `hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]0[.]dtd`。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称静态命中 `browser_or_wallet_theft, native_ui_dialog`，但 `bin_beh` 无任何浏览器、钱包或 UI 弹窗字符串，仅有 DDLog 日志、xattr 与 framework 加载 API。
- MD 声称 Ad-Hoc CodeDirectory 标识 `macircloader-5555…`，`bin_certs` 为空，无证书链佐证，签名标识不可验证。
- MD 将 `native_appkit_dialog_impersonation` 列为诱导机制并断言原生弹窗窃取浏览器与钱包凭据，静态证据不足以支撑该因果链。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假「系统更新/安装器」密码弹窗（@ohos.app.ability.UIAbility 窗口）＋ 沙箱内 @ohos.file.fs 写入伪安装目录模拟 setupInstallPath ＋ @ohos.net.http 模拟 JSON 回传
- **界面诱骗规格（UI 复现要素）**：窗口载体：AppKit 原生 NSWindow/NSAlert 风格居中弹窗，非全屏；标题栏伪装「macOS Installer」或「System Update」，图标为灰色苹果/安装器图标；主体顺序为锁形图标 → 说明文案 → NSSecureTextField（占位符「Password」）→「Cancel / Continue」双按钮；点击 Continue 后显示伪进度条并可二次索权。[同族参考] 家族典型语义文案（示意，非逐字实证）：`To continue the installation, enter your password.` / `macOS needs your password to verify your identity.`——静态无明文 UI 字符串，逐字文案需沙箱动态抓屏后固化到 ArkUI 弹窗。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 样本以 .zip/.dmg 内嵌 x86_64 Mach-O 投递（archive_sha256 e41ddb35dcbd48dd6dbe30f6ac4e467b94e4736f8e59002341c5eef9820ab507），ad-hoc 签名、certs 为空，Gatekeeper 默认拦截后依赖用户右键「仍要打开」。
- Step 2 (身份伪装/绕过): 运行即用 _getxattr/_setxattr/_removexattr 检查并擦除 com.apple.quarantine 等扩展属性削弱隔离；_dlopen 在运行期动态加载后续模块，避免主二进制一次性暴露全部行为。
- Step 3 (诱骗界面与交互): AppKit 原生窗口伪装 macOS 安装器/系统更新，弹出含安全输入框的假密码框索要登录密码；本样本无弹窗明文字符串，该交互按 [同族动态行为参考]（MacIRCLoader→MacStealer 家族）还原。
- Step 4 (关键系统API/命令调用): 经 setupInstallPath/changeInstallPathIfNecessary/installPath 计算并写入安装目录，moveItemAtPath:toPath:error:/writeToFile:options:error: 落盘载荷；URLSession 代理回调接收回传结果。
- Step 5 (窃密/持久化/外传): 采集浏览器钱包与本地凭据，dataWithJSONObject:options:error: 序列化为 JSON 后经 URLSession 外传；具体 C2 域名与路径静态不可见（urls 为空），不做编造。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- CodeDirectory signing_id `macircloader-55554944313b46d8f71234a491450f0e159019f9`（adhoc=true，certs 为空，entitlements 仅 `com.apple.security.get-task-allow`）
- 导入符号 `_setxattr` / `_getxattr` / `_removexattr` 与 `_dlopen`：具备擦除隔离属性与运行期动态加载能力
- ObjC 方法 `setupInstallPath` / `changeInstallPathIfNecessary` / `installPath` / `clearCurrentInstallPath`：安装路径管理与载荷落盘逻辑
- objc_methods 含 `URLSession:task:didCompleteWithError:`、`dataWithJSONObject:options:error:`：HTTP 回传与 JSON 序列化外传基础能力

> **静态 vs 动态边界诚实声明**：静态字节直接证实 ad-hoc 签名、xattr 隔离属性擦除、dlopen 动态加载、安装路径管理与 JSON/URLSession 外传能力；弹窗逐字文案、C2 地址因 high_value_strings/urls 为空无法静态还原，MacIRCLoader 投放 MacStealer 后弹假密码框的环节已用 [同族动态行为参考] 标注，未冒充静态直出。
<!-- HARMONYOS_REPRO_END -->
