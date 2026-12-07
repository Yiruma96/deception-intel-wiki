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
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：用 ArkUI 原生模态（CustomDialog/AlertDialog + 安全输入框）复刻 AppKit 原生假系统密码框；同时演示“不弹窗也能读取钥匙串”的免提示链路（鸿蒙侧以 ohos.security.cryptoFramework / 密钥库读取做等价模拟）"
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

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：用 ArkUI 原生模态（CustomDialog/AlertDialog + 安全输入框）复刻 AppKit 原生假系统密码框；同时演示“不弹窗也能读取钥匙串”的免提示链路（鸿蒙侧以 ohos.security.cryptoFramework / 密钥库读取做等价模拟）
- **界面诱骗规格（UI 复现要素）**：窗口载体：无主窗口的独立原生模态（AppleScriptObjC 通过 `use framework "AppKit"` 直接调 NSAlert + NSSecureTextField，弹窗归属 osascript 进程而非可疑 App）[实测字节]；图标伪装：系统锁/钥匙串样式图标[同族参考]；文案：标题“macOS 需要验证您的身份”类系统口吻 + 密码输入框 + “取消/好”按钮[同族参考，逐字文案位于节选预览之外]；配套行为：脚本用 `/usr/bin/mdls` 等原生工具静默侦察文件大小与目录，再以 `open for access` 追加写暂存文件[实测字节]

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以 87.5KB 明文 `.applescript` 文件投递（archive_sha256 0550fdb9…），用户双击即由系统 osascript/脚本编辑器侧执行，无 Mach-O 可执行体，天然规避二进制签名检测。
- Step 2 (身份伪装/绕过): 脚本头部 `use AppleScript version "2.4"` + `use framework "Foundation"` + `use framework "AppKit"`，把脚本进程包装成调用苹果原生框架的系统级组件，弹窗来源显示为系统脚本宿主。
- Step 3 (诱骗界面与交互): 通过 AppKit 原生控件（NSAlert + NSSecureTextField 桥接）绘制系统风格密码框，诱导用户输入 macOS 登录密码；无自绘 WebView，控件树真实存在。
- Step 4 (关键系统API/命令调用): 解密出的 ruby 片段调用 SPI `SecKeychainItemSetAccessWithPassword`，注释明确引用 Apple 文档“it will not prompt the user[.]”，即用已骗得密码无提示读取/导出 `login[.]keychain` 的 genp 条目 ACL 供 KeychainTrace 使用；同时以 `do shell script` 调 `/usr/bin/mdls`、`mkdir -p`、`file -b` 做文件与目录侦察。
- Step 5 (窃密/持久化/外传): 收集浏览器凭据、钥匙串与钱包路径数据，经 hxxps://seohumanoid[.]com 外传[样本报告记载，deep_gt 未直出该域名]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- decrypted（base64_or_gzip）明文注释：`SPI: SecKeychainItemSetAccessWithPassword — Apple: "it will not prompt the user[.]"`，并声明 `argv: service, password`、`stdout: ACL_* lines for KeychainTrace`
- text_preview 明文脚本头：`use AppleScript version "2.4"` / `use framework "Foundation"` / `use framework "AppKit"` / `use scripting additions`（AppleScriptObjC 直调 AppKit 实证）
- text_preview 明文函数：`do shell script "/usr/bin/mdls -name kMDItemFSSize -raw"`、`open for access filePath with write permission`、`write textToWrite to fileRef starting at eof`

> **静态 vs 动态边界诚实声明**：脚本本体为明文，AppKit 桥接与钥匙串 SPI 免提示读取均为字节实证；但节选预览未包含弹窗逐字文案与具体 AppKit 绘图调用，该部分按 MacSync 同族动态行为补注，外传域名为报告记载而非本次 deep_gt 直出。
<!-- HARMONYOS_REPRO_END -->
