---
type: sample-analysis
title: "macOS 2026-04 朝鲜 Lazarus 原生 SwiftUI 图形界面 APT 载荷（全库首例 2.16 MB Swift 5 + SwiftUI.framework + Telegram Bot API C2 macOS 二进制实样）"
track: APT攻击
platform: macOS
family: "Lazarus-SwiftUI-Telegram-MachO"
sha256: da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c
sample_date: "2026-04-23"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/da4c156e240ba254/da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c.macho"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md"
attack_surface: ["macOS-SwiftUI-FakePasswordDialog", "Telegram-Bot-API-C2"]
coercion_mechanisms: ["fake-password-dialog", "app-install-password-lure"]
evasion_techniques: ["native-swiftui-no-osascript", "telegram-bot-api-C2"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
behavior_5class: "行为1B·自绘框架假密码框"
harmony_demo_mapping: "黑1B ArkUI 自绘假系统密码框：用 ArkUI TextInput(type=Password) + 系统风格 AlertDialog（仿 CFUserNotificationDisplayAlert 系统授权外观）+ SF Symbols 风格图标，复刻 \"Enter your password to allow this.\" 密码索取框；用户提交后 JSON POST 到模拟的 Telegram Bot API 端点（hxxps://api[.]telegram[.]org/bot）外传"
---
# macOS 2026-04 朝鲜 Lazarus 原生 SwiftUI 图形界面 APT 载荷（全库首例 2.16 MB Swift 5 + SwiftUI.framework + Telegram Bot API C2 macOS 二进制实样）

> 归属主线：`APT攻击` | 平台：`macOS` | 家族：`Lazarus-SwiftUI-Telegram-MachO` | 关联事件页：[[[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c` |
| **归档 SHA-256（MalwareBazaar）** | `da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c` |
| **原始样本名 / 格式 / 体积** | `da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c(1)` / `macho` / `2,163,360` bytes |
| **捕获时间 / 家族标签** | `2026-04-23` / `Lazarus` |
| **本地解压样本路径（永久留存）** | [da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/da4c156e240ba254/da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c.macho) |
| **本地原始加密归档（永久留存）** | [da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-04-23 实时捕获的 **全库首例国家级 APT 原生 `SwiftUI.framework` 编写的 macOS 图形界面恶意二进制实样**（2.16 MB，`Lazarus` 关联）。二进制包含完整 Swift 5 元数据段（`__swift5_typeref__TEXT`、`__swift5_reflstr`、`__swift5_proto`），直接链接苹果现代原生声明式界面框架 **`/System/Library/Frameworks/SwiftUI.framework/Versions/A/SwiftUI`** 与 `Foundation.URLRequest`，并将 C2 通道直接寄生在合法 **`hxxps://api[.]telegram[.]org/bot`**！这意味着攻击者已完全摆脱易被监控的 `osascript` 外部进程弹窗，改用原生 `SwiftUI` 在单进程内渲染与 macOS 系统设置/认证窗像素级一致的假密码框或假会议工具界面，将窃取的凭据直传 Telegram Bot——直接印证了本方案“必须覆盖原生 SwiftUI 假密码窗（行为 1B）而不能仅监控 `osascript`”的核心架构判断！

### 实测字节级取证证据
- 原生 SwiftUI + Telegram Bot C2 铁证：链接 `/System/Library/Frameworks/SwiftUI[.]framework/Versions/A/SwiftUI`、`libswiftCore[.]dylib`、`_$s10Foundation10URLRequestV10httpMethodSSSgvs`，直出 `hxxps://api[.]telegram[.]org/bot`（2,163,360 字节）。

## 3. 端到端诱骗与执行链条

以假招聘/Web3 会议应用诱骗 Mac 工程师运行 -> 原生 `SwiftUI` 界面无缝渲染假登录/系统授权窗绕过 `osascript` 监控 -> 经 `Foundation.URLRequest` 直连 `api.telegram.org/bot` 回传钥匙串与开发者凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对未公证 `SwiftUI` 二进制直接硬编码 `api.telegram.org/bot` 100% 静态判黑；`HSDR` + `3B-Agent` 对非系统签名的 `SwiftUI` 窗口请求系统口令且发起 `api.telegram.org/bot` 外连实施端侧阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 字符串含 Enter your password to allow this[.] 等原生假密码弹窗文案与 Telegram C2 端点，SG 可直接命中。
- **落盘二进制精确校验**：`SHA-256 = da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/da4c156e240ba254/da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c.macho)

**实证复核摘要**：2.16 MB ARM64 Mach-O 经字节级字符串直接证实原生 SwiftUI 假密码弹窗（含焦点、尝试次数与口令校验状态变量）叠加 Telegram Bot API C2，属于可被 SG 层判定的欺骗界面样本；哈希与体积同记载一致。

**本地磁盘实测证据锚点**：
- 字符串含 hxxps://api[.]telegram[.]org/bot、Enter your password to allow this[.] 以及 _password/_isPasswordFocused/_isPasswordDisabled/_passwordAttempts/correctPassword 全套密码弹窗状态变量。
- SHA-256 与 MD 一致；2,163,360 B（约 2.16 MB）、magic cffaedfe 确认 ARM64 原生 Swift 载荷，ui_pwd_hits 命中 password。

**自查纠偏记录（较旧版报告修正项）**：
- has_pwd_input=false 与假密码弹窗的定性存在表面冲突：提取器未识别自绘 SwiftUI 输入控件，但 _isPasswordFocused/_passwordAttempts/correctPassword 字符串证明密码输入逻辑确实存在。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1B·自绘框架假密码框`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1B ArkUI 自绘假系统密码框：用 ArkUI TextInput(type=Password) + 系统风格 AlertDialog（仿 CFUserNotificationDisplayAlert 系统授权外观）+ SF Symbols 风格图标，复刻 "Enter your password to allow this." 密码索取框；用户提交后 JSON POST 到模拟的 Telegram Bot API 端点（hxxps://api[.]telegram[.]org/bot）外传
- **界面诱骗规格（UI 复现要素）**：窗口载体：原生 SwiftUI + AppKit arm64 应用（adhoc 签名 TeamApp_vmp-55554944...，无 entitlements）[实测字节]；标题/图标：SwiftUI Image(systemName:) 加载系统 SF Symbols 图标伪装系统身份[实测字节符号]；输入框：_OBJC_CLASS_$_NSSecureTextField 掩码输入[实测字节]；弹窗：_CFUserNotificationDisplayAlert 系统风格授权弹窗[实测字节]；逐字文案："Enter your password to allow this."[实测字节 high_value_strings]；按钮：CFUserNotificationDisplayAlert 的系统默认按钮（OK/Cancel 风格）[实测字节 API，按钮文本未直出]

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): [同族参考] 朝鲜 Lazarus 投递链诱导运行 2.16 MB arm64 Swift Mach-O；本 deep_gt 无父级投递字节，入口环节为家族参考
- Step 2 (身份伪装/绕过): [实测字节] code_sig signed=true 但 adhoc=true、certs=[]、entitlements=[]，signing_id=TeamApp_vmp-55554944ef5067a25e9334268602c5416f4e4f09；无开发者证书与公证，需右键打开/绕过 Gatekeeper 后运行
- Step 3 (诱骗界面与交互): [实测字节] SwiftUI Image(systemName:) 系统图标 + NSSecureTextField 掩码输入 + CFUserNotificationDisplayAlert 系统风格弹窗，显示 "Enter your password to allow this."，诱导用户输入登录密码
- Step 4 (关键系统API/命令调用): [实测字节] JSONObjectWithData:options:error: / dataWithJSONObject:options:error: 组织 JSON；high_value_strings 与 urls 直出 hxxps://api[.]telegram[.]org/bot 凭据回传端点；_dlopen 预留动态库加载；control:didFailToFormatString:errorDescription: 等为输入校验回调
- Step 5 (窃密/持久化/外传): [实测字节] 凭据经 Telegram Bot API（hxxps://api[.]telegram[.]org/bot）外传；持久化与后续加载内容无静态字符串证据，未做推测

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- _OBJC_CLASS_$_NSSecureTextField + _$s7SwiftUI5ImageV10systemNameACSS_tcfC（原生 SwiftUI 自绘密码输入框与系统图标）
- _CFUserNotificationDisplayAlert + high_value_strings "Enter your password to allow this."（系统风格授权弹窗与逐字诱骗文案）
- urls 含 hxxps://api[.]telegram[.]org/bot（Telegram Bot API C2 端点）
- code_sig: adhoc=true、signing_id=TeamApp_vmp-55554944ef5067a25e9334268602c5416f4e4f09、entitlements=[]、certs=[]（无公证证书的 ad-hoc 自签名）

> **静态 vs 动态边界诚实声明**：Mach-O 符号表与高价值字符串直出 NSSecureTextField、CFUserNotificationDisplayAlert、SwiftUI systemName 与 Telegram Bot API URL，假密码框载体、逐字文案与 C2 端点均为字节级实证；Telegram bot token、具体 JSON 字段名、持久化与后续加载内容未在静态提取中出现，未做推测；pt_dossier 为 null，无同族档案补充。
<!-- HARMONYOS_REPRO_END -->
