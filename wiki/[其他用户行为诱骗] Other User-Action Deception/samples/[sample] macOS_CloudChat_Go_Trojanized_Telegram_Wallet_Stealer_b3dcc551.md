---
title: "macOS CloudChat（Objective-See 5.47MB Go 木马化 Telegram 客户端窃密与剪贴板劫持实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: macOS
family: "CloudChat"
sha256: b3dcc551d655d59946b6be8562c5036530f29d8f2308ed19342898a752ea4aaa
archive_sha256: "2300dd2acf7d6a9c3a7dc012aa79af390c877ea24adbc995654287f70a87da9f"
first_seen: "2023-09-01"
source_pool: local_objective_see
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b3dcc551d655d599\\CloudChat_libCloudchat.dylib"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\CloudChat.zip"
attack_surface: ["macos-macho-dylib", "security-framework-link"]
coercion_mechanisms: ["trojanized-app-lure"]
evasion_techniques: ["golang-macho-dylib", "sparse-string-table"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# macOS CloudChat（Objective-See 5.47MB Go 木马化 Telegram 客户端窃密与剪贴板劫持实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `b3dcc551d655d59946b6be8562c5036530f29d8f2308ed19342898a752ea4aaa` |
| **原始交付文件名 / 归档** | `CloudChat.zip` |
| **归属家族 / 赛道** | `CloudChat` / **密码框诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2023-09-01`（来源：`local_objective_see`） |
| **实测样本大小** | `5,600,896` 字节 |
| **本地落盘路径（永久留存）** | [CloudChat_libCloudchat.dylib](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b3dcc551d655d599/CloudChat_libCloudchat.dylib) |
| **本地归档路径** | [CloudChat.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/CloudChat.zip) |
| **父级事件档案** | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 核心发现摘要

Objective-See 收录的 `CloudChat`（5.47 MB `x86_64` Go Mach-O，应用包 `CFBundleIdentifier=com.tdesktop.CloudChat` v2.25.0，ad-hoc 链接器签名 `libCloudchat-55554944`）。该样本高仿知名即时通讯客户端 Telegram Desktop（借用 `com.tdesktop.*` 包前缀），运行后主动清除隔离属性、通过 `ip-api[.]com/json` 定位受害者地域，并从硬编码 C2 **`hxxp://45[.]77[.]179[.]89/static/clipjson`** 拉取钱包地址替换规则实施加密资产与凭据窃取。

## 3. 逆向与静态结构实证

- 身份仿冒与签名：`Info.plist` 声明 `CFBundleIdentifier: com.tdesktop.CloudChat`、`CFBundleShortVersionString: 2.25.0`，主可执行体仅具 ad-hoc 链接器标记 `libCloudchat-55554944`，无任何 Apple Developer ID 证书。
- 核心 C2 与窃密行为：静态直接提取 `hxxp://45[.]77[.]179[.]89/static/clipjson`（剪贴板钱包劫持配置接口）与 `hxxp://ip-api[.]com/json`，同时命中 `wallet` 与 `quarantine_strip` 高危行为标签。
- 完整应用伪装：外层 ZIP 含 28 个完整 `.app` 资源文件，利用完整 IM 登录交互界面诱导加密行业从业者输入手机号、验证码及两步验证密码。

## 4. 完整诱导与攻击链还原

以加密社群专用 Telegram 加速/衍生客户端 `CloudChat` 诱导下载安装 -> 伪造真实 IM 登录界面诱骗登录并同步聊天数据 -> 后台同步向 `45[.]77[.]179[.]89/static/clipjson` 拉取地址池劫持剪贴板并扫描本地钱包。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-Trojanized-IM-Client`, `macOS-Crypto-Clipboard-Hijack`
- **诱导心理机制**：`fake-telegram-desktop-client-lure`, `crypto-community-im-onboarding`
- **对抗逃逸特征**：`golang-macho-binary`, `quarantine-xattr-stripping`, `ip-api-geo-recon`, `adhoc-linker-signature`
- **分层落地判定**：`SG` 建立官方包名白名单签名校验，凡声明 `com.tdesktop.*` 却仅为 ad-hoc 签名 `*-55554944` 且内嵌裸 IP `/static/clipjson` 接口立即标黑；`HSDR` 监控 IM 进程高频轮询系统剪贴板与访问本地钱包目录；`page-tagger` 校验非官方签名 IM 登录窗体；`3B-Agent` 综合伪冒包名、裸 IP C2 与剪贴板劫持链阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — dylib 静态字符串稀疏且无 UI 或 URL 明文，SG 语义不可验证，不盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = b3dcc551d655d59946b6be8562c5036530f29d8f2308ed19342898a752ea4aaa` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b3dcc551d655d599/CloudChat_libCloudchat.dylib)

**实证复核摘要**：5.60MB Mach-O dylib（CloudChat，源自 Objective-See 归档），本机解析仅剩 Security.framework 链接这一行为边界线索；木马化客户端诱饵与剪贴板劫持在 ground_truth 中无法静态核验，应按后台窃密口径重新归类。

**本地磁盘实测证据锚点**：
- magic 为 0xcffaedfe（64 位 Mach-O dylib）、5,600,896 字节，724 条字符串中明文仅见 Security[.]framework 路径，printable_ratio 0.161
- 实测 urls=[]、ui_pwd_hits=[]、has_pwd_input=false，无任何剪贴板或密码框相关明文字符串

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称木马化 Telegram 客户端诱饵与剪贴板劫持，但 GT 仅见 Security.framework 路径，无 UI 或 URL 明文可核
<!-- CLAUDE_AUDIT_END -->
