---
title: "[sample] MacSync_AppKitAppleScriptObjC_d8ecaaa0（87.5KB AppleScriptObjC直调AppKit框架原生绘图密码框+seohumanoid.com外传）"
category: 密码框诱导
platform: macOS
family: MacSync
sha256: d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216
archive_sha256: 0550fdb9e6ba8f670a30306494dd347faf38d9790c911c55b7ce0919921b542d
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d8ecaaa0459d85b8\\inner_extracted\\d8ecaaa0_d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216.applescript"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216.zip"
attack_surface: ["macos_appkit_native_dialog", "browser_credential_theft", "crypto_wallet_path_recon"]
coercion_mechanisms: ["appkit_native_password_prompt_mimicry"]
evasion_techniques: ["applescript_objc_appkit_bridge", "native_widget_drawing_evades_keyword_monitoring"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacSync]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] MacSync_AppKitAppleScriptObjC_d8ecaaa0（87.5KB AppleScriptObjC直调AppKit框架原生绘图密码框+seohumanoid.com外传）

> **一句话核心结论**：87.5 KB 深度演进的 MacSync 载荷，通过 `use framework "Foundation"` 与 `use framework "AppKit"` 从 AppleScript 直接桥接原生 Cocoa/AppKit 控件绘制高仿系统密码弹窗（绕过传统 `display dialog` 关键字监测），并将 `/tmp/osalogging.zip` 回传至 `seohumanoid[.]com/gate`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216` |
| 威胁家族 / 平台 | **MacSync** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 归档内文件名 / 体积 | `d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216.applescript` / `87,485` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `无签名/脚本` (`id=N/A`) |
| 静态行为特征命中 | `app_data_harvest, b64_gzip_loader, browser_or_wallet_theft, keychain_theft, macsync_osalogging_template, osascript, remote_stage_fetch` |
| 本地样本实体路径 | [d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d8ecaaa0459d85b8/inner_extracted/d8ecaaa0_d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216.applescript) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d8ecaaa0459d85b8\inner_extracted\d8ecaaa0_d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216.applescript`) |

## 2. 实测逆向证据与攻击手法剖析

- **AppleScriptObjC 直调原生 AppKit**：头部显式引入 `use AppleScript version "2.4"`、`use framework "Foundation"` 与 `use framework "AppKit"`，相比传统 `display dialog` 具有更高视觉拟真度并规避纯 `display dialog` 文本规则。
- **完整管道回传与事件埋点**：同时命中 `macsync_osalogging_template`、`keychain_theft`、`browser_or_wallet_theft`、`app_data_harvest` 与 `b64_gzip_loader`，硬编码上报端点 `hxxp://seohumanoid[.]com/gate` 与遥测接口 `/pipeline/event`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | AppleScriptObjC 脚本桥接 `AppKit` + `osalogging.zip` + 钥匙串/浏览器收割特征 | **直接命中** |
| `HSDR` | 监测 `osascript` 加载 `AppKit` 窗口收集密码并打包 `/tmp/osalogging.zip` 外传 | **直接命中** |
| `page-tagger` / `3B-Agent` | 弹窗属主为 `osascript` 且自称系统认证，结合视觉与进程归属秒级拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_appkit_native_fake_pwd_dialog`, `macos_keychain_theft`, `macos_browser_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`appkit_native_password_window_mimicry`
- **对抗规避手法（`evasion_techniques`）**：`applescript_objc_appkit_bridge`, `b64_gzip_subpayload`, `osalogging_zip_staging`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该样本为纯文本 AppleScript（magic 可读为“use Appl”，实算 SHA-256 与解包内层文件一致），既没加密也没加壳，因此字符串级静态取证完全可行，SG 静态层成立。
- **落盘二进制精确校验**：`SHA-256 = d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d8ecaaa0459d85b8/inner_extracted/d8ecaaa0_d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216.applescript)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本是纯文本 AppleScript 载荷（87,485 字节，SHA-256 与解包内层文件一致），实测首部即通过 AppleScriptObjC 桥接 Foundation 与 AppKit，具备原生 Cocoa 控件绘制能力，可绕过对 display dialog 等传统关键字的监测，符合 MacSync 系原生假弹窗的构造手法。脚本可见地针对 Chrome、Brave、Firefox 及 NativeMessagingHosts 与 Exodus、Ledger 钱包路径做侦察，并向 seohumanoid[.]com 的 /gate 与 /pipeline/event 外传，窃密外联链明确。但需诚实说明：当前 ground_truth 切片未直接出现 Keychain、base64/gzip、osalogging.zip 以及 NSAlert、NSSecureTextField 等具体字符串，原 MD 中这些细节超出可见证据范围，应降级为待补验证项。鉴于其为明文脚本，字节级深挖可行，SG 静态层成立。

**本地磁盘实测证据锚点**：
- 解包后 ZIP 内只有 1 个成员，即 87,485 字节的 AppleScript，实算 SHA-256 为 d8ecaaa0459d85b89ae894bce6079eb49ba3baf235c72634b8a54bc80919d216；magic 为“use Appl”纯文本，既非 Mach-O 也非 PE。
- 实测脚本头部为 use AppleScript 2.4、use framework "Foundation"、use framework "AppKit" 与 use scripting additions，证实其具备 AppleScriptObjC 直接桥接原生 Cocoa/AppKit 的能力。
- 行为串命中 Chrome、Brave、Firefox 的应用判定，NativeMessagingHosts 目录探测，以及 Exodus、Ledger Live、Ledger Wallet 钱包路径检测；外联地址为 hxxp://seohumanoid[.]com/gate 与 hxxp://seohumanoid[.]com/pipeline/event。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的 local_sample_path、sample_on_disk 仍指向 ZIP 归档，而 E1 落盘修正与 ground_truth 指向解包后的内层 .applescript，这两个路径字段还没同步。
- 原 MD 宣称存在 keychain_theft、b64_gzip_loader 以及 /tmp/osalogging.zip 回传，但 ground_truth 的 beh_hits 与 script_head 切片中没有出现 Keychain、base64/gzip 或 osalogging.zip 字样，这些在当前证据下无法验证。
- 原 MD 称“原生绘图密码框”，但切片只能证明存在 use framework "AppKit" 桥接以及钱包/浏览器路径检测，并未出现 NSAlert、NSSecureTextField 等具体的密码框控件字符串。
<!-- CLAUDE_AUDIT_END -->
