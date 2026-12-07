---
title: "LightSpy APT BrowserDelete.framework（Safari 历史/书签与通讯录反取证擦除插件实样）"
type: sample_analysis
track: APT攻击
platform: iOS
family: "LightSpy"
sha256: 1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7
archive_sha256: "f84b471f99811535cdee493edae261a7d440d4093783448c19eb81dcc926b788"
first_seen: "2025-02-18"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1e7a99e065735a7f\\BrowserDelete.framework.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7.zip"
attack_surface: ["ios_framework_plugin", "browser_data_deletion_surface", "cocoalumberjack_dependency"]
coercion_mechanisms: ["no_user_facing_coercion_verified", "post_compromise_anti_forensic_action"]
evasion_techniques: ["modular_framework_plugin_architecture", "third_party_logging_library_blending", "minimal_plaintext_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# LightSpy APT BrowserDelete.framework（Safari 历史/书签与通讯录反取证擦除插件实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7` |
| **原始交付文件名 / 归档** | `BrowserDelete.framework.zip` |
| **归属家族 / 赛道** | `LightSpy` / **APT攻击**（`iOS/macOS`） |
| **首次捕获 / 归档日期** | `2025-02-18`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `81,971` 字节 |
| **本地落盘路径（永久留存）** | [BrowserDelete.framework.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1e7a99e065735a7f/BrowserDelete.framework.zip) |
| **本地归档路径** | [1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7.zip) |
| **父级事件档案** | [[[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动]] |

## 2. 核心发现摘要

2025-02-18 与 `WifiList.framework` 同批捕获的 **`LightSpy` APT** 破坏与反取证擦除模块 `BrowserDelete.framework.zip`（80 KB，37 成员，`CFBundleIdentifier=com.example.BrowserDelete`，主 Mach-O 97,408 B）。该插件未经 `confuse.sh` 符号混淆，直接明文暴露 `deleteSafariHistory:`、`deleteSafariBookMark`、`deleteContacts`、`deleteApp:` 与 `deleteDir:` 等破坏性接口，证明 LightSpy 既用于清除水坑访问浏览痕迹，也具备远程定向破坏用户通信与浏览器数据的能力。

## 3. 逆向与静态结构实证

- 明文反取证与擦除接口：主 Mach-O 清晰导出 `-[BrowserDelete deleteSafariHistory:]`、`-[BrowserDelete deleteSafariBookMark]`、`-[BrowserDelete deleteContacts]`、`-[BrowserDelete deleteApp:]`、`-[BrowserDelete deleteDir:]`，配套日志串 `%@ History db open failed`、`%@ contacts before/after delete %d`、`%@ safari bookmarks before/after delete %d`。
- 统一插件骨架印证：与 `WifiList` 完全共享 LightSpy 插件框架契约 `execCmd:Argv:`、`getCmdTypeWithCmd:`、`getName`、`getPluginID`、`SendOverPackage:s:` 与 `+[Utils sendJsonMessage:withContent:]`。
- 开发模板残留：`Info.plist` 直接沿用 Xcode 默认示例包名 `com.example.BrowserDelete`（`iphoneos14.3` / `MinimumOSVersion 12.1`）。

## 4. 完整诱导与攻击链还原

LightSpy 核心完成目标监控或准备撤离阶段 -> 云端下发 `BrowserDelete.framework` -> 远程按指令精准擦除 Safari `History.db`（消除初始水坑 URL 溯源线索）、清空书签、通讯录乃至指定 App 与目录，并回传删前/删后数量校验。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`iOS-macOS-Modular-Spyware-Framework`, `Anti-Forensic-Destructive-Wiper`
- **诱导心理机制**：`watering-hole-trace-erasure`
- **对抗逃逸特征**：`selective-safari-history-wipe`, `contacts-bookmark-destruction`, `modular-plugin-loading`
- **分层落地判定**：`SG` 针对使用 `com.example.*` 占位包名却实现 `deleteSafariHistory:`/`deleteContacts`/`execCmd:Argv:` 插件契约的动态框架立即判为 APT 破坏模块；`HSDR` 阻断非浏览器/非系统进程直接写删 Safari `History.db` 或批量抹除通讯录；`3B-Agent` 识别 LightSpy 统一 JSON 回传与反取证模式。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 明文仅见 Info.plist 与第三方 CocoaLumberjack 头文件，BrowserDelete 主二进制未产出行为字符串，静态层无可提取恶意语料，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1e7a99e065735a7f/BrowserDelete.framework.zip)

**实证复核摘要**：本地字节核验为 81,971 字节、30 成员的 iOS Framework 归档，明文仅见 Info.plist（CFBundleIdentifier=com[.]example[.]BrowserDelete）与 CocoaLumberjack 头文件，BrowserDelete 主二进制未产出任何可核验行为字符串。因此原报告所述 Safari 历史/书签、通讯录擦除能力在静态层不可证实，成员数（37 对 30）与归档哈希亦与实测不符。该样本只能界定为不透明二进制，仅保留 HSDR 与 3B-Agent 行为层。

**本地磁盘实测证据锚点**：
- 归档实测 81,971 字节、SHA-256 1e7a99e0…，解包 30 个成员，含 BrowserDelete 主二进制、Headers/BrowserDelete.h 与 CocoaLumberjack 头文件。
- Info.plist 为 bplist00（759 字节），含 CFBundleIdentifier=com[.]example[.]BrowserDelete、MinimumOSVersion 12.1、DTXcode 1230、arm64 平台字段。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称 37 个成员，实测 total_members=30。
- 原 MD 的 archive_sha256 f84b… 与磁盘实测 1e7a… 不一致，且将 zip 归档哈希当作样本二进制 SHA-256。
- Safari 历史/书签与通讯录擦除行为在 ground_truth 中无二进制字符串支撑，明文仅见 Info.plist 与头文件。
<!-- CLAUDE_AUDIT_END -->
