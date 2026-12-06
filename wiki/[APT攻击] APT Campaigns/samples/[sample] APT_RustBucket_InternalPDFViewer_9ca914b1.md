---
title: "[sample] APT_RustBucket_InternalPDFViewer_9ca914b1（朝鲜BlueNoroff假内部PDF阅读器AppleScript→Rust三阶段macOS APT）"
category: APT攻击
platform: macOS
family: RustBucket
sha256: 9ca914b1cfa8c0ba021b9e00bda71f36cad132f27cf16bda6d937badee66c747
archive_sha256: 33119747bf65bd36cbd4cce4eb3834d7da1be4d323de3fa1eb1330d0ce6127d9
first_seen: Historical/LocalPool
parent_event: "[[[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\RustBucket.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\RustBucket.zip"
attack_surface: ["macos_trojanized_pdf_viewer_app", "macos_appleevents_coercion", "macos_apt_implant"]
coercion_mechanisms: ["encrypted_pdf_needs_custom_viewer_lure", "appleevents_control_permission_prompt"]
evasion_techniques: ["three_stage_applescript_to_rust_chain", "universal_fat_rust_stage3", "users_shared_staging_dir"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, RustBucket]
created: 2026-12-06
updated: 2026-12-06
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
| 本地实体归档路径（密码 `infect3d / infected`） | [RustBucket.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/RustBucket.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\RustBucket.zip`) |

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
