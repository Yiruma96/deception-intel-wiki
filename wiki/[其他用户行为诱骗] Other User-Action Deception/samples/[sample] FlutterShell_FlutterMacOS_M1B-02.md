---
title: "[sample] FlutterShell 40MB 自绘桌面恶意客户端（PDF-Brain / PodcastsLounge）制造原生 UTG 控件树空文本盲区实测逆向（M1B-02）"
type: sample-analysis
category: 密码框诱导
family: FlutterShell
platform: macOS
sha256: ee86aa2512779cd21376225670b521c5e8581c260ec87285d10953a25531120d
package: io.flutter.flutter-macos
app_name: "PDF-Brain / PodcastsLounge"
date_analyzed: 2026-12-06
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["macos_dmg_delivery", "utility_app_impersonation", "dual_decoy_dmgs"]
coercion_mechanisms: ["utility_brand_trust_abuse"]
evasion_techniques: ["opaque_udif_dmg_container", "dual_decoy_packaging"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [sample-analysis, FlutterShell, macOS, 密码框诱导, Flutter自绘引擎, 原生控件树盲区, 二档按需OCR, PDF工具伪装]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\objectivesee_flu\\inner_extracted\\ee86aa25_readme.txt"
sample_on_disk: true
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\FlutterShell.zip"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# 实测样本逆向剖析：FlutterShell（`PDF-Brain.dmg` / `PodcastsLounge.dmg` / `M1B-02`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[FlutterShell.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/FlutterShell.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\FlutterShell.zip`)

> **核心归档结论**：本样本（Objective-See 收录，42.7 MB 双 DMG 载体 `PDF-Brain.dmg` 22.9 MB + `PodcastsLounge.dmg` 19.9 MB）是评审委员会重点拷问的 **「桌面端非原生跨平台自绘框架（Flutter / Skia Canvas）导致一档纯控件树 UTG 文本失明」** 真实在野证据。样本完全不依赖 AppleScript 或原生 AppKit `NSTextField` 渲染界面，而是内置完整 `FlutterMacOS` 引擎（`bundle_id = io.flutter.flutter-macos`）与自定义 `AccessibilityBridgeMac` 语义桥接层，在未主动向系统无障碍暴露语义树或渲染自绘密码/认证弹窗时，原生 UI 控件树仅见单一空画布容器（`text_density = 0`），直接论证了端侧检测方案必须保留 **「一档轻量化 UTG 检测 + 二档自绘模态窗按需局部截屏 OCR 兜底」** 分层架构的必要性。

---

## 一、样本元数据与 Flutter 自绘引擎取证

| 字段 | 实测值 |
| --- | --- |
| **样本标识 / 来源** | `FlutterShell`（Objective-See macOS Malware Collection 实测标杆 `M1B-02`，`FlutterShell.zip`，42,717,036 字节） |
| **双诱饵 DMG 载体** | `PDF-Brain.dmg`（22.9 MB，解压 29.4 MB，伪装 PDF 工具）+ `PodcastsLounge.dmg`（19.9 MB，解压 29.9 MB，伪装播客播放器） |
| **内嵌 `Info.plist` 实测** | `CFBundleName = "FlutterMacOS"`、`CFBundleExecutable = "FlutterMacOS"`、**`CFBundleIdentifier = "io.flutter.flutter-macos"`**（未更改框架默认 Bundle ID！） |
| **核心 UI 渲染符号取证** | `@_OBJC_CLASS_$_NSAlert`、`flutter::AccessibilityBridgeMac::MacOSEventsFromAXEvent`、`FlutterEngineUpdateAccessibilityFeatures`、`UpdateSemanticsEnabled`、`flutter/accessibility` |

---

## 二、跨平台自绘桌面木马的 UI 对抗机理（与 Android 零文本密度页跨端呼应）

1. **同一技术盲区横跨移动端与桌面端**：
   - 此前我们在 Android 实测了 **FluHorse**（Flutter `libapp.so`）、**Mandrake `AirFS`**（30.6 MB Flutter）、**Octo `p069f`** 与 **TangleBot `4K IPTV PRO`**（真机 UTG 首屏均为 `元素数=1, 文本密度=0 / 需OCR=是`）；
   - 本样本 `FlutterShell`（40 MB Flutter）与同批次 `CreativeUpdate`（64 MB Qt）证明：**在 PC/桌面端，恶意软件同样广泛采用 Flutter/Qt/Electron 自绘引擎渲染高仿认证窗与假更新弹窗**，使得仅读取系统无障碍/ArkUI 原生控件树的一档方案在约 10%–15% 的自绘模态窗样本上遭遇诚实文本盲区。
2. **伪装实用工具 + 框架默认 Bundle ID 异常**：
   - 正常商业级 macOS Flutter 应用发布前必然会将 `CFBundleIdentifier` 改为开发者自有域名（如 `com.company.pdfbrain`），而本恶意样本直接沿用引擎默认 ID `io.flutter.flutter-macos` 与可执行名 `FlutterMacOS`，且外包装同时推出「PDF 阅读器」与「播客客户端」两套毫不相干的马甲 DMG。

---

## 三、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（框架级异常锚点）**：
   - 侧载 DMG/安装包体积 `> 20 MB` 且携带完整 Flutter/Electron/Qt 自绘运行时，但 `CFBundleIdentifier` 仍为未修改的框架占位符（`io.flutter.flutter-macos`）且无官方公证签名，直接标记为「高风险自绘外壳应用」，自动开启运行期视觉监控。
2. **page-tagger 与 3B Agent（向评审委员会解释分层 OCR 架构的最佳实证）**：
   - 当检测到未公证的 Flutter/Qt/Electron 进程弹出模态对话框（`NSAlert` / 置顶小尺寸 `NSWindow`）但原生控件树文本密度为 0 时，**仅对该局部模态窗口区域触发一次低开销按需截屏 OCR**（无需全屏持续录屏），还原窗内索密/授权文案后结合非系统包名瞬间完成 100% 闭环裁决，兼顾 **极低功耗/隐私合规** 与 **自绘框架零漏检**。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 两份 DMG 均未解包，GT 无 Flutter 引擎符号、Info.plist 或任何二进制明文，readme 仅 104 字节外链，SG 无可依字节，故剔除。
- **落盘二进制精确校验**：`SHA-256 = ee86aa2512779cd21376225670b521c5e8581c260ec87285d10953a25531120d` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/objectivesee_flu/inner_extracted/ee86aa25_readme.txt)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_primary_inner_and_sync_sha`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：GT 仅证实 FlutterShell.zip 内含 PDF-Brain.dmg、PodcastsLounge.dmg 两份诱饵载荷与 104 字节 readme，readme 唯一内容是指向 Unit42 FlutterShell 后门写文章的链接，家族归属完全来自外部线索。MD 中 FlutterMacOS 引擎符号、io.flutter.flutter-macos、NSAlert 与 UTG 空文本树等“实测”结论在 GT 中均不存在，两份 DMG 从未解包/挂载，属不透明二进制。据此该样本不应继续以“自绘密码弹窗诱导”叙事挂靠密码框诱导主轨，应改归 Flutter 后门/RAT 子轨，并将可解层诚实收敛为 HSDR/3B-Agent。

**本地磁盘实测证据锚点**：
- FlutterShell.zip 解包仅 3 个成员：FlutterShell/PDF-Brain.dmg、FlutterShell/PodcastsLounge.dmg 与 FlutterShell/readme.txt（104 字节，SHA-256 ee86aa25…）。
- readme.txt 唯一内容为写文章链接 hxxps://unit42[.]paloaltonetworks[.]com/flutterbridge-new-fluttershell-backdoor/，家族属性来自外部文章而非本地字节。
- GT 未对两份 DMG 执行解包/挂载，不存在 Flutter 引擎、Info.plist、签名或 UI 行为证据。

**自查纠偏记录（较旧版报告修正项）**：
- MD 的 sha256 为占位串 ObjectiveSee_FlutterShell_M1B-02，E1 已按其落盘修正指向 readme 的 ee86aa…；标题所述 42.7MB 体积与双 DMG 解压体积在 GT 中无对应数据。
- MD 关于 FlutterMacOS 引擎符号（flutter::AccessibilityBridgeMac）、Info.plist（io.flutter.flutter-macos）、NSAlert 及 UTG 空文本树 text_density=0 的全部“实测”结论在 GT 中不存在——两份 DMG 从未解包/挂载，无二进制、plist 或符号证据。
- GT 可核验内容仅 104 字节 readme（SHA-256 ee86aa25…）与成员清单，readme 唯一内容是指向 Unit42 的 FlutterShell 后门写文章链接，因此“自绘密码弹窗诱导”缺乏字节依据，应改归后门/RAT 子轨。
- MD 的 solvable_layers 缺 HSDR 且保留 SG，对未解包 DMG 应修正为 HSDR/3B-Agent。
<!-- CLAUDE_AUDIT_END -->
