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
deception_subtype: apt_spearphish_chain
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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
