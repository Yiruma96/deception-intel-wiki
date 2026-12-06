---
title: "macOS 2026-03 明文 AppleScript 单按钮假密码框窃密实样（xxx89413 / C2 172[.]94[.]9[.]250）"
type: sample_analysis
track: "密码框诱导"
platform: "macOS"
family: "AMOS-MacSync-AppleScript"
sha256: "91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc"
archive_sha256: "46e518d18875ecd0749d3fce39e82861e965f6927a76673de70820f4a0e15b1c"
first_seen: "2026-03-06"
source_pool: "local_malwarebazaar_mac"
parent_event: "[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\91bd5c7ce5da1747\xxx89413.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc.zip"
attack_surface: ["macOS-Fake-System-Password-Dialog", "macOS-Keychain-Wallet-Exfil"]
coercion_mechanisms: ["single-button-no-cancel-modal", "fake-application-helper-prompt", "dscl-password-verification-loop"]
evasion_techniques: ["osascript-inline-payload", "custom-icon-spoofing", "direct-ip-exfil"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# macOS 2026-03 明文 AppleScript 单按钮假密码框窃密实样（xxx89413 / C2 172[.]94[.]9[.]250）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc` |
| **原始交付文件名 / 归档** | `xxx89413.zip` |
| **归属家族 / 赛道** | `AMOS-MacSync-AppleScript` / **密码框诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2026-03-06`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `7,626` 字节 |
| **本地落盘路径（永久留存）** | [xxx89413.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/91bd5c7ce5da1747/xxx89413.zip) |
| **本地归档路径** | [91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc.zip) |
| **父级事件档案** | [[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]] |

## 2. 核心发现摘要

2026-03-06 捕获的 16.59 KB 明文 AppleScript 窃密实样 `xxx89413`（与同日 50.8 KB 多态混淆样本 `2b528e87` 共享同一 C2 **`hxxp://172[.]94[.]9[.]250`**）。脚本通过 `osascript -e` 弹出**无“取消”键的单按钮强制密码框** `"Required Application Helper. Please enter device password to continue."`（`buttons {"Continue"}` + 自定义应用图标 `with icon imagePath`），并用 `dscl` 本地校验密码真伪，随后打包 `Keychain`、`Chrome`、`Exodus`、`Atomic` 数据回传 C2。

## 3. 逆向与静态结构实证

- 单按钮强制密码框原文：`display dialog "Required Application Helper. Please enter device password to continue." default answer "" with icon imagePath buttons {"Continue"} default button "Continue"`（剥夺 Cancel 选项，制造强心理压迫）。
- 闭环验真与窃密集合：脚本显式调用 `dscl` 核验受害者输入的系统登录密码是否正确，并按自定义函数 `mkdir`/`isDir`/`readfile` 枚举窃取 `keychain`、`Chrome`、`Exodus`、`Atomic` 后经 `curl` 外传至 `hxxp://172[.]94[.]9[.]250`。
- 对照基准价值：作为同日同 C2 多态变形对（`91bd5c7c` 明文 16.5 KB vs `2b528e87` 混淆 50.8 KB）的“未混淆母本”，清晰暴露了 2026 年 macOS 脚本窃密器的全部业务骨架。

## 4. 完整诱导与攻击链还原

ClickFix 终端粘贴或无签名 DMG 触发 `osascript -e` -> 弹出无取消键的伪系统助手密码对话框 -> `dscl` 校验口令直至输入真实登录密码 -> 打包钥匙串、Chrome 与钱包文件直传 `172[.]94[.]9[.]250`。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-Fake-System-Password-Dialog`, `macOS-Keychain-Wallet-Exfil`
- **诱导心理机制**：`single-button-no-cancel-modal`, `fake-application-helper-prompt`, `dscl-password-verification-loop`
- **对抗逃逸特征**：`osascript-inline-payload`, `custom-icon-spoofing`, `direct-ip-exfil`
- **分层落地判定**：`SG` 规则直接命中 `osascript` + `display dialog ... default answer "" ... buttons {"Continue"}` + `dscl` 经典三元组；`HSDR` 在非系统授权代理进程调用 `osascript` 采集口令并紧接调用 `dscl` 验密时零延迟拦截；`page-tagger` 识别仅单按钮且标题含 `Application Helper` 的 `osascript` 密码模态框；`3B-Agent` 结合弹窗来源进程与后续密钥库读取确认为凭据窃密。
