---
title: "[sample] APT_RustBucket_InternalPDFViewer_9ca914b1（朝鲜BlueNoroff假内部PDF阅读器AppleScript→Rust三阶段macOS APT）"
category: APT攻击
platform: macOS
family: RustBucket
sha256: e74e8cdf887ae2de25590c55cb52dad66f0135ad4a1df224155f772554ea970c
archive_sha256: 33119747bf65bd36cbd4cce4eb3834d7da1be4d323de3fa1eb1330d0ce6127d9
first_seen: Historical/LocalPool
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9ca914b1cfa8c0ba\\inner_extracted\\e74e8cdf_Internal PDF Viewer"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\RustBucket.zip"
attack_surface: ["macos_app_bundle_staging", "apple_script_applet_stager", "fat_macho_payload"]
coercion_mechanisms: ["fake_internal_pdf_viewer_lure"]
evasion_techniques: ["multi_stage_app_bundle", "weak_get_task_allow_entitlement"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, RustBucket]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5·系统马甲：在鸿蒙 PC 上侧载一个伪装成系统「PDF 查看器」的应用（bundleName 仿冒系统组件，对应 macOS 的 com.apple.pdfViewer 身份），应用冷启动后延迟释放 Rust 载荷，并通过后台任务常驻；可选叠加黑1A ArkUI 假系统弹窗（同族参考）作为诱骗界面。"
---
# [sample] APT_RustBucket_InternalPDFViewer_9ca914b1（朝鲜BlueNoroff假内部PDF阅读器AppleScript→Rust三阶段macOS APT）

> **一句话核心结论**：真实 Objective-See `RustBucket.zip` 完整三阶段套件（Stage 1 `Internal PDF Viewer.app` + Stage 3 Universal Fat Rust `9ca914b1cfa8`），借“加密投资 PDF 需用专用内部阅读器打开”诱导放行 AppleScript 应用与 AppleEvents 控制权，后台拉取 `/users/shared/1...` 并过渡至 Rust 原生持久化远控。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `9ca914b1cfa8c0ba021b9e00bda71f36cad132f27cf16bda6d937badee66c747` |
| 归档包 SHA-256 / 体积 | `33119747bf65bd36cbd4cce4eb3834d7da1be4d323de3fa1eb1330d0ce6127d9` / `5,073,379` 字节（含 `23` 项） |
| 威胁家族 / 平台 / 来源池 | **RustBucket** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS]] |
| 归档内核心路径 | `RustBucket/Stage_3` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| Info.plist 关键属性 | `CFBundleIdentifier=com.apple.ScriptEditor.id.asc` / `LSUIElement=None` |
| 静态命中行为特征 | `av_surveillance, browser_or_wallet_theft, dns_or_proxy_hijack` |
| 本地实体归档路径（密码 `infect3d / infected`） | [RustBucket.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9ca914b1cfa8c0ba/inner_extracted/e74e8cdf_Internal PDF Viewer) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9ca914b1cfa8c0ba\inner_extracted\e74e8cdf_Internal PDF Viewer`) |

## 2. 实测逆向证据与攻击手法剖析

- **Stage 1 社工阅读器伪装实证**：`Internal PDF Viewer (Stage 1).app/Contents/Info.plist` 使用 ScriptEditor 默认标识 `com.apple.ScriptEditor.id.asc`，执行体为 `applet`，并显式声明 `NSAppleEventsUsageDescription: "This script needs to control other applications to run."` 诱导用户授予跨应用自动化控制权限。
- **编译态 AppleScript 拉取链**：`Contents/Resources/Scripts/main.scpt` 静态检出 `FasdUAS` 字节码及向 `/users/shared/1...` 落盘的远端下载指令。
- **Stage 3 Rust 通用双架构植入**：`RustBucket/Stage_3` 为 Universal Fat 原生 Rust 远控（保留 `/Users/hero/.cargo/registry/.../reqwest-0.11.13` 编译路径），具备音视频侦测、代理探测与浏览器/钱包窃密能力。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `ScriptEditor` 打包却冒充 `Internal PDF Viewer` + `main.scpt` 远程下载 `/users/shared/` + Rust Stage 3 | **直接命中** |
| `HSDR` | 捕获 `applet` 进程向 `/Users/Shared/` 下载并执行未签名 Mach-O 的多阶段落地链 | **直接命中** |
| `3B-Agent` | 识破“无法用系统预览打开加密 PDF、必须安装专属内部 PDF 阅读器并授 AppleEvents 权限”的经典 APT 话术 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_pdf_viewer_app`, `macos_appleevents_coercion`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`encrypted_pdf_needs_custom_viewer_lure`, `appleevents_control_permission_prompt`
- **对抗规避手法（`evasion_techniques`）**：`three_stage_applescript_to_rust_chain`, `universal_fat_rust_stage3`, `users_shared_staging_dir`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 内层为 215,488 字节 fat Mach-O，除 get-task-allow 权限键外无任何明文 URL、行为或诱骗字符串，AppleScript 亦已编译为 main.scpt，静态 SG 层无法据字节还原诱骗语义，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = e74e8cdf887ae2de25590c55cb52dad66f0135ad4a1df224155f772554ea970c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9ca914b1cfa8c0ba/inner_extracted/e74e8cdf_Internal PDF Viewer)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_primary_inner_and_sync_sha`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本外层是 RustBucket 命名下的双阶段 macOS 应用包，内层主载荷为 215,488 字节 fat Mach-O，阶段一以编译后的 AppleScript applet 形式存在，阶段二为带代码签名资源的同名可执行体。字节层仅暴露 get-task-allow 权限键，未见任何 URL、证书、明文行为或诱骗文本，属于静态上高度不透明的二进制，只能确认包结构与载荷形态。原报告关于第三阶段 Rust 载荷、硬编码暂存路径及多项高敏行为标签的表述缺乏本地取证支撑，且主哈希口径已被 E1 修正，应按新内层实体与有限证据重写。

**本地磁盘实测证据锚点**：
- 实测内层主载荷 SHA-256 为 `e74e8cdf887ae2de25590c55cb52dad66f0135ad4a1df224155f772554ea970c`，体积 215,488 字节，magic `cafebabe` 证实为 Universal Fat Mach-O。
- 解包 23 项呈完整应用包结构：Stage 1 含 `Contents/MacOS/applet` 与 `Contents/Resources/Scripts/main.scpt`（编译 AppleScript），Stage 2 含 `Contents/_CodeSignature/CodeResources` 与 `Contents/MacOS/Internal PDF Viewer`。
- 全样本行为字符串仅命中 `com[.]apple[.]security[.]get-task-allow` 权限键，`urls` 与 `certs` 均为空，无 C2、无明文诱骗文本。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 主哈希 9ca914b1…47 与实测内层载荷 e74e8cdf…970c 不一致，且 local_sample_path 仍指向 RustBucket.zip，E1 修正后的主实体路径未同步。
- MD 所述 `RustBucket/Stage_3`、Universal Fat Rust 三阶段、`/users/shared/1...` 暂存目录、`av_surveillance / browser_or_wallet_theft / dns_or_proxy_hijack` 静态命中与 `CFBundleIdentifier=com.apple.ScriptEditor.id.asc` 均未在 ground_truth 出现；23 项成员只覆盖 Stage 1 与 Stage 2。
- MD 称载荷为 x86_64 且无签名，但取证仅见 cafebabe 胖二进制与 Stage 2 的 `_CodeSignature/CodeResources`，架构与签名状态无法确证；归档包 33119747… 及 5,073,379 字节亦未被本地取证验证。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5·系统马甲：在鸿蒙 PC 上侧载一个伪装成系统「PDF 查看器」的应用（bundleName 仿冒系统组件，对应 macOS 的 com.apple.pdfViewer 身份），应用冷启动后延迟释放 Rust 载荷，并通过后台任务常驻；可选叠加黑1A ArkUI 假系统弹窗（同族参考）作为诱骗界面。
- **界面诱骗规格（UI 复现要素）**：窗口载体：AppKit 应用及 _CFUserNotificationDisplayAlert 系统级警示框（符号实测）。身份伪装：CodeDirectory signing_id 实测为 com.apple.pdfViewer，冒充苹果 PDF 阅读器，显示名 Internal PDF Viewer，按钮沿用系统默认样式。逐字文案：因 high_value_strings 为空、编译期无明文可读，按 RustBucket/BlueNoroff 同族公开行为复刻（如「PDF 无法打开，请安装预览组件」类诱导继续操作）。[身份伪装·实测字节] [弹窗文案·同族参考]

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 定向鱼叉投递附带 Internal PDF Viewer 应用包（AppleScript applet 三阶段链的第一阶段），以「内部 PDF 文档查看器」名义诱导受害者双击打开。
- Step 2 (身份伪装/绕过): 应用为 ad-hoc 签名，但 CodeDirectory signing_id 实测为 com.apple.pdfViewer，冒充苹果系统 PDF 组件；Entitlements 含 com.apple.security.app-sandbox 与 com.apple.security.get-task-allow，保留调试与注入面。
- Step 3 (诱骗界面与交互): 经 AppKit/CFUserNotification 展示警示框（_CFUserNotificationDisplayAlert 导入符号实测），具体文案因加密无法静态读取，按同族行为为「PDF 无法打开/需安装预览组件」诱导用户放行后续流程。
- Step 4 (关键系统API/命令调用): 以 NSTask（_OBJC_CLASS_$_NSTask 实测）拉起 shell/脚本完成载荷落地，配合 setAttributes:ofItemAtPath:error: 与 writeToFile:options:error: 写盘并设置文件属性，为下一阶段做准备。
- Step 5 (窃密/持久化/外传): 三阶段链最终释放 Rust 后门并建立持久化与 C2 回连；本 Mach-O 静态明文 URL/高价值字符串为空，C2 与外传细节位于加密 Rust 载荷阶段，无法由该二进制静态直接证实。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- LC_SYMTAB 导入 _CFUserNotificationDisplayAlert（具备系统级警示框/假弹窗能力）
- LC_SYMTAB 导入 _OBJC_CLASS_$_NSTask（拉起子进程/脚本执行）
- CodeDirectory signing_id＝com.apple.pdfViewer，ad-hoc 签名，冒充苹果 PDF 阅读器系统身份
- Entitlements＝com.apple.security.app-sandbox + com.apple.security.get-task-allow

> **静态 vs 动态边界诚实声明**：Mach-O 符号表、签名身份与 Entitlements 均由本地字节直接证实；但 high_value_strings 为空，弹窗逐字文案与 C2 无法纯静态还原，相关环节已标注 RustBucket 同族动态参考。
<!-- HARMONYOS_REPRO_END -->
