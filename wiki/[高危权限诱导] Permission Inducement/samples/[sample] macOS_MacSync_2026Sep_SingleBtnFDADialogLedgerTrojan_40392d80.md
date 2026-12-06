---
title: "[sample] macOS_MacSync_2026Sep_SingleBtnFDADialogLedgerTrojan_40392d80（2026-09-25 MacSync AppleScript实样：单按钮无取消Full Disk Access弹窗强迫+18类浏览器钱包窃密+Ledger/Trezor客户端投毒替换）"
category: 高危权限诱导
platform: macOS/AppleScript
family: MacSync
sha256: 40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd
archive_sha256: c818d4c2e22473b7d7003ee755505bdcfe0e55fa40596a4dd5ac742250aa4c0e
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\40392d8068a37fad\40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.applescript"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - macos_tcc_full_disk_access_coercion
  - macos_osascript_fake_system_dialog
  - macos_crypto_wallet_binary_replacement
coercion_mechanisms:
  - single_button_continue_only_fda_dialog
  - system_settings_icon_impersonation
evasion_techniques:
  - quarantine_xattr_removal
  - launchagents_persistence
  - trojanized_ledger_trezor_app_swap
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] GhostClaw与MacSync滥用系统设置深链配合指引弹窗诱导开启完全磁盘访问案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
---

# [sample] macOS_MacSync_2026Sep_SingleBtnFDADialogLedgerTrojan_40392d80（2026-09-25 MacSync AppleScript实样：单按钮无取消Full Disk Access弹窗强迫+18类浏览器钱包窃密+Ledger/Trezor客户端投毒替换）

> **一句话画像**：**2026-09-25** 在野捕获的 `MacSync` 第三阶段明文 AppleScript 实样（`stage3_40392d8068a3.applescript`，62.8 KB）：以 `System Settings.app` 图标弹出**仅含唯一 `Continue` 按钮（无取消键）**的强迫式弹窗 **`"Full Disk Access required!" — "Please allow access and reopen the Terminal"`** 诱导用户开启完全磁盘访问权限，随即批量收割 Keychain 与 18 类浏览器/加密钱包目录，并从 `capricecapitalpartners[.]com` 拉取木马化 `Ledger Live` 与 `Trezor Suite` 实施本地替换。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/AppleScript` / `MacSync` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `stage3_40392d8068a3.applescript` / `2026-09-25` / `62,768` 字节 |
| 二进制架构 / 代码签名 ID / 签名状态 | `applescript` / `N/A` / `无代码签名` |
| 静态行为命中 | `osascript_pwd, keychain, wallet, launchd, quarantine_strip, browser_notes` |
| 本地解包实体路径 | [40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.applescript](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/40392d8068a37fad/40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.applescript) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\40392d8068a37fad\40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.applescript`) |
| 本地加密归档包（密码 `infected`） | [40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.zip`) |
| 挂载主事件档案 | [[[事件] GhostClaw与MacSync滥用系统设置深链配合指引弹窗诱导开启完全磁盘访问案]] |

## 2. 实际攻击手法与静态逆向实证

- **逐字实测单按钮无退路强迫弹窗**：脚本明文实证 `display dialog return & "Please allow access and reopen the Terminal" with title "Full Disk Access required!" buttons {"Continue"} default button "Continue" with icon imagePath`（借用 `/System/Applications/System Settings.app` 图标，不提供 Cancel 选项）。
- **全栈窃密 + 硬件钱包客户端投毒替换**：同步覆盖 Chrome/Brave/Safari/Firefox、Exodus/Electrum/Coinomi/Atomic、Keychain 与 LaunchAgents 驻留，并向 `hxxp://capricecapitalpartners[.]com/ledger/...` 及 `/trezor/...` 请求木马客户端覆盖正版钱包应用，与本库 Wave 20 捕获的 `TrezorSuite` 假应用形成完整链条闭环。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_tcc_full_disk_access_coercion, macos_osascript_fake_system_dialog, macos_crypto_wallet_binary_replacement`
  - 诱导/胁迫机制：`single_button_continue_only_fda_dialog, system_settings_icon_impersonation`
  - 规避与对抗特征：`quarantine_xattr_removal, launchagents_persistence, trojanized_ledger_trezor_app_swap`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中 AppleScript 中 `buttons {"Continue"}` 无取消弹窗 + `Full Disk Access` 话术 + `System Settings.app` 图标引用 + 批量钱包/Keychain 路径枚举组合。
  - **HSDR（高敏行为识别）**：在 `osascript` 进程触发 `xattr` 剥离隔离属性、密集遍历浏览器/钱包配置目录或覆写 `/Applications/Ledger Live.app` 时实时拦截。
  - **page-tagger / 3B-Agent**：识别 Terminal 进程借系统设置图标弹出的单按钮强迫授权对话框，精准区分正常应用引导与恶意 TCC 诱导。
