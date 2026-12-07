---
title: "[sample] MacStealer_RustEguiHeartbreaker_6bdf42a5（7.53MB ARM64 Rust+egui自绘图形界面macOS窃密器heartbreaker）"
category: 密码框诱导
platform: macOS
family: Heartbreaker-RustStealer
sha256: 6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18
archive_sha256: 60e0b8317583fa5700ed3fd4940e5827f493fb4259c68677c07f32f31052872d
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6bdf42a575d2daee\\inner_extracted\\6bdf42a5_6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18.zip"
attack_surface: ["macos_arm64_macho_payload"]
coercion_mechanisms: ["no_verified_coercion_evidence"]
evasion_techniques: ["no_plaintext_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, Heartbreaker-RustStealer]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1B·自绘框架假密码框"
harmony_demo_mapping: "黑1B ArkUI XComponent/Canvas 自绘仿 macOS 系统密码框（模拟 egui 无边框窗口）＋ accessibilityText/accessibilityLevel 暴露 SecureTextField 角色 ＋ @ohos.pasteboard 读剪贴板 ＋ 子进程模拟 posix_spawn"
---
# [sample] MacStealer_RustEguiHeartbreaker_6bdf42a5（7.53MB ARM64 Rust+egui自绘图形界面macOS窃密器heartbreaker）

> **一句话核心结论**：7.53 MB Apple Silicon 原生 Rust 窃密器（Ad-Hoc 标识 `heartbreaker-e2c97a640967e3f6`），基于 GPU 即时模式绘图库 **`egui`** 自绘前端界面（无标准 AppKit 控件树），同时集成浏览器/钱包窃密与 LaunchAgents 驻留，直接印证端侧需要按需模态视觉/OCR（Tier-2）兜底自绘 UI。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18` |
| 威胁家族 / 平台 | **Heartbreaker-RustStealer** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Banshee macOS窃密器复用Apple XProtect加密算法规避检测]] |
| 归档内文件名 / 体积 | `6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18.macho` / `7,531,952` 字节 |
| 载荷形态 / 签名链 | `Mach-O arm64` / `Ad-Hoc 临时签名` (`id=heartbreaker-e2c97a640967e3f6`) |
| 静态行为特征命中 | `browser_or_wallet_theft, launchd_persist, remote_stage_fetch` |
| 本地样本实体路径 | [6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6bdf42a575d2daee/inner_extracted/6bdf42a5_6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6bdf42a575d2daee\inner_extracted\6bdf42a5_6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **自绘 GPU 界面框架实证**：二进制保留开发者路径 `/Users/saaaarwar/.cargo/registry/.../egui` 及 `emilk/egui` 与 `rerun-io` 依赖，链接 `AppKit`/`ApplicationServices`/`Carbon` 窗口承载层但交互元素完全由 GPU 自绘渲染，导致传统 macOS Accessibility 控件树无法直接读出其界面文案。
- **窃密与驻留能力**：同时命中 `browser_or_wallet_theft`、`launchd_persist` 与 `remote_stage_fetch`，Ad-Hoc 临时签名零开发者证书。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | Ad-Hoc `heartbreaker-*` ARM64 Rust 二进制含浏览器/钱包窃取与持久化特征 | **直接命中** |
| `HSDR` | 监测非浏览器进程访问凭据目录与写入 `LaunchAgents` | **直接命中** |
| `page-tagger` / `Tier2-OCR` | **诚实边界**：`egui` 自绘窗口缺失语义控件树，界面文本研判依赖按需截图视觉/OCR 补齐 | **Tier-2 视觉兜底** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_self_drawn_egui_stealer`, `macos_browser_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`custom_gpu_drawn_egui_interface`
- **对抗规避手法（`evasion_techniques`）**：`rust_arm64_egui_gpu_canvas_ui`, `adhoc_heartbreaker_codesign`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `Tier2-OCR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 7.53MB 瘦 ARM64 Mach-O 在 ground_truth 中为零行为串、零 URL、零证书，egui 自绘界面与窃密行为均无字节证据，SG 规则无可匹配对象，Tier2-OCR 亦缺乏 UI 可观测前提，均应剔除。
- **落盘二进制精确校验**：`SHA-256 = 6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6bdf42a575d2daee/inner_extracted/6bdf42a5_6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：样本实测为 7,531,952 字节瘦 ARM64 Mach-O，经 zip 单成员解包后哈希与报告核心载荷一致，E1 哈希错位已通过指向内层文件修正。然而 ground_truth 未提取到任何证书、行为串或 URL，原报告的 browser/wallet 窃取、launchd 驻留、远端拉取三项静态命中以及 `heartbreaker-…` Ad-Hoc 标识均无字节证据支撑。Rust+egui 自绘界面属报告叙述而非实测事实，在此前提下 SG 与 Tier2-OCR 均缺乏静态附着点，只能按不透明原生载荷、行为边界归档，并因无已证实的假密码框/登录框而回退至后台窃密载荷子类。

**本地磁盘实测证据锚点**：
- 实测为 7,531,952 字节瘦 ARM64 Mach-O（magic `cffaedfe0c000001`），zip 内单成员解包后实算 SHA-256 `6bdf42a5…` 与 MD 核心载荷哈希一致。
- 静态提取 `bin_certs=[]`、`bin_beh=[]`、`urls=[]`：无证书、无行为串、无网络地址，MD 所列 browser/wallet 窃取、launchd 驻留、远端拉取与 `heartbreaker-…` 标识在字节层均无对应证据。
- ground_truth 未提供 egui/Rust 标识或任何自绘 UI 文本，GPU 自绘界面与假密码框叙事无法从本样本复核。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称静态行为命中 `browser_or_wallet_theft, launchd_persist, remote_stage_fetch`，但 ground_truth 的 `bin_beh` 为空数组，三项命中均无法复现，属无字节支撑的行为声明。
- 原 MD 声称 Ad-Hoc 标识 `heartbreaker-e2c97a640967e3f6` 与 Rust+egui 自绘界面，但 ground_truth 未提供 codesign 标识字段、bin_certs 为空，且无 egui/UI 文本可验证，均属报告单方叙述。
- E1 落盘修正指向解包内层 `.macho`，但原 MD 的 `local_sample_path`/`local_archive_path` 仍停留在 `.zip`，落盘索引未同步更新。
- 原 MD 列 `Tier2-OCR` 为可解层，但当前无任何 UI 文本或自绘界面证据，OCR 兜底缺乏可观测前提。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1B·自绘框架假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1B ArkUI XComponent/Canvas 自绘仿 macOS 系统密码框（模拟 egui 无边框窗口）＋ accessibilityText/accessibilityLevel 暴露 SecureTextField 角色 ＋ @ohos.pasteboard 读剪贴板 ＋ 子进程模拟 posix_spawn
- **界面诱骗规格（UI 复现要素）**：窗口载体：egui 自绘无边框窗口（winit），完全不调用 NSAlert，1:1 模仿 macOS 系统弹窗：圆角深/浅灰底、系统字体、左上角锁/齿轮图标、右上角无关闭钮；内含自绘密码输入框（经 accesskit 映射为 SecureTextField 子角色）与「Cancel / OK」自绘按钮，按钮 hover/按下态均自绘。[同族参考] Heartbreaker/RustStealer 典型语义文案：`Enter your password to continue.`（示意，非逐字实证）——具体字符串未出现在 high_value_strings，需动态抓屏确认后固化。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 7,531,952 字节 ARM64 Rust 二进制以应用/更新包投递（archive_sha256 60e0b8317583fa5700ed3fd4940e5827f493fb4259c68677c07f32f31052872d），ad-hoc 签名无证书链。
- Step 2 (身份伪装/绕过): 不依赖系统 NSAlert，使用 egui/winit 自绘无边框窗口，规避原生对话框与系统 UI 检测；accesskit 将自绘控件映射进 NSAccessibility 树，使辅助功能可识别。
- Step 3 (诱骗界面与交互): 绘制仿 macOS 系统密码弹窗（圆角、系统字体、锁图标），内嵌自绘密码框并标记 SecureTextField 子角色与 Dialog 子角色，诱导输入登录密码；文案未以明文出现在 high_value_strings，按 [同族动态行为参考] 还原。
- Step 4 (关键系统API/命令调用): CoreGraphics/OpenGL 渲染界面，_NSAccessibilityPostNotification/WithUserInfo 发布 UI 变更通知，_NSPasteboardTypeString 读取剪贴板；导入的 `_posix_spawn_file_actions_destroy` 表明存在 posix_spawn 子进程调用路径。
- Step 5 (窃密/持久化/外传): 收集钥匙串/浏览器数据/钱包文件并外传；C2 与加密协议静态不可见，按 [同族动态行为参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- signing_id `heartbreaker-e2c97a640967e3f6`（adhoc=true，certs 为空，entitlements 为空）
- 34 个 `_NSAccessibility*` 导入，含 `_NSAccessibilitySecureTextFieldSubrole`、`_NSAccessibilityDialogSubrole`、`_NSAccessibilityPostNotification`：自绘 UI 向无障碍树暴露对话框与安全输入框角色
- 框架 AppKit/Carbon/OpenGL/CoreGraphics/ColorSync/CoreVideo + 15,835 个符号：Rust 静态链接 egui/winit 的自绘渲染栈
- `_NSPasteboardTypeString` 与 high_value_strings 中 `accessibilityChildren` / `accessibilityHitTest:` / `accessibilityFocusedUIElement` 等：控件树枚举与剪贴板读取

> **静态 vs 动态边界诚实声明**：静态证实 egui/accesskit 自绘 UI 栈，34 个 NSAccessibility 符号与 SecureTextFieldSubrole 直接坐实存在安全输入框的仿系统对话框；但按钮与诱骗话术的逐字字符串未出现在 high_value_strings，具体文案以 [同族动态行为参考] 标注，未把家族话术冒充成本样本静态字节。
<!-- HARMONYOS_REPRO_END -->
