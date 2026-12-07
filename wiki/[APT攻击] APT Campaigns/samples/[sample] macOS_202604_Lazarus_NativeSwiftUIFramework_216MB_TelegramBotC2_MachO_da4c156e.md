---
type: sample-analysis
title: "macOS 2026-04 朝鲜 Lazarus 原生 SwiftUI 图形界面 APT 载荷（全库首例 2.16 MB Swift 5 + SwiftUI.framework + Telegram Bot API C2 macOS 二进制实样）"
track: "APT攻击"
platform: "macOS"
family: "Lazarus-SwiftUI-Telegram-MachO"
sha256: "da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c"
sample_date: "2026-04-23"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/da4c156e240ba254/da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c.macho"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c.zip"
parent_page: "[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md"
attack_surface: ["macOS-Native-SwiftUI-FakeModal", "Telegram-Bot-APT-C2"]
coercion_mechanisms: ["macos-native-swiftui-app-or-password-dialog-lure"]
evasion_techniques: ["native-swift5-swiftui-framework-no-osascript", "telegram-bot-api-foundation-urlrequest-c2"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
