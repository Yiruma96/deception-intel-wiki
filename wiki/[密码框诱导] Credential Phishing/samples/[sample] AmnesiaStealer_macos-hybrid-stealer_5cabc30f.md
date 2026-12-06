---
sha256: 5cabc30fd1bd2f902b0f10810feeb11678392d734cce3ee574e6f1678012de92
family: "AmnesiaStealer"
package: "macos-hybrid-stealer"
app_name: "System Settings (icns spoofed)"
track: 密码框诱导
source: Objective-See / Jamf Threat Labs / MalwareBazaar
first_seen: "2026"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者在 macOS 端经 ClickFix 假 GitHub 下载页粘贴命令执行 AmnesiaStealer 后，Rust 原生 Mach-O 跳过 osascript 直接渲染加载官方 SystemSettings.icns 的原生 NSAlert 假密码框并经 dscl 校验口令，随后利用 sudo 与 APFS 快照（/tmp/.snap_tcc）绕过 TCC 窃取 Safari Cookie 与钥匙串。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\AmnesiaStealer.zip"
sample_on_disk: true
---

# [深度样本剖析] AmnesiaStealer / `macos-hybrid-stealer`（`5cabc30fd1bd` · Rust 原生 `NSAlert.rs` 假系统设置密码框 × APFS 快照绕过 TCC 实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[AmnesiaStealer.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/AmnesiaStealer.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\AmnesiaStealer.zip`)

> **§4.4 界面诱骗一句话自检**：受害者在伪造 GitHub 的 macOS ClickFix 落地页粘贴命令运行 `AmnesiaStealer` 后，样本内嵌的 Rust 原生模块（`NSAlert.rs`）绕过传统的 `osascript` 命令行监控，直接读取苹果官方 `SystemSettings.icns` 渲染高仿系统密码弹窗并通过 `dscl /Local/Default -authonly` 验证口令真伪，得手后以 `sudo -S` 配合 APFS 快照绕过 TCC 全盘限制窃取 Safari 与钥匙串凭据。

## 一、基础身份与静态指纹（实测 Objective-See 标杆 `M5-03` + MalwareBazaar 2026-10 变体 `5b253125`）

- **标杆归档 SHA-256**：`5cabc30fd1bd2f902b0f10810feeb11678392d734cce3ee574e6f1678012de92`（2026-10 在野关联变体 `agent_389744391.bin`：`5b2531253b7f`）
- **载荷组成（双 ad-hoc 自签名 Rust/Mach-O 架构）**：
  - `AmnesiaStealer/macos-hybrid-stealer`（`5,088,944` B，ad-hoc 自签）
  - `AmnesiaStealer/stream_module`（`5,385,088` B，ad-hoc 自签，支撑交互式会话劫持与 Chrome DevTools 协议窃密）

## 二、实测提取的代码级对抗证据（原生假密码框 + APFS 快照绕过 TCC）

1. **弃用 `osascript`，改用 Rust 绑定原生 AppKit 弹窗并冒用官方系统设置图标**：
   - 二进制内直接检出 Rust 源码路径符号 **`NSAlert.rs`** 与 `NSAlert`，并包含明确跳过脚本分支的调试日志：
     > `"osascript methods skipped. Only direct read (if FDA granted) is attempted."`
   - **直接盗用苹果官方系统图标路径链（跨 macOS Ventura/Sonoma/Sequoia 兼容）**：
     - `/System/Applications/System Settings.app/Contents/Resources/SystemSettings.icns`
     - `/System/Applications/System Preferences.app/Contents/Resources/PrefApp.icns`
     - `/System/Applications/System Preferences.app/Contents/Resources/SystemPreferences.icns`
     - 以及 `ToolbarAdvanced.icns`
2. **本机口令真伪校验与钥匙串解锁链**：
   - `dscl /Local/Default -authonly` → `sudo -S` → `unlock-keychain` → `SecItemCopyMatching` → 读取 `login.keychain-db`、`Chrome Safe Storage`、`Library/Application Support/Google/Chrome`、`Library/Safari`、`Library/Cookies`、`/Desktop/`、`/Documents/`。
3. **APFS 快照绕过 TCC（`kTCCServiceSystemPolicyAllFiles`）实测调试日志**：
   - `"[HYBRID_DEBUG] TCC inject: starting..."`
   - `"/tmp/.snap_tcc"`
   - `"[HYBRID_DEBUG] Safari cookies: trying APFS snapshot bypass..."`
   - 拿到管理员口令后通过 `sudo -S` 挂载 APFS 本地快照绕开 TCC 数据库对 Safari Cookies 与隐私目录的实时拦截。

## 三、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）落地判据

- **针对“去 `osascript` 化”的新防线**：只监控 `osascript` 进程创建弹窗的旧检测规则对 `AmnesiaStealer`（以及 `PamStealer`、`FlexibleFerret`）完全失效；端侧必须直接在 **窗口服务层（WindowServer / 鸿蒙 ArkUI WindowManager）** 校验：凡 ad-hoc 自签名或三方未知进程调用 `NSAlert` / 原生模态窗加载系统设置图标（`SystemSettings.icns`）且包含隐藏密码框，即刻触发 `UserIAM` 宿主伪造高危阻断。
- **后置提权行为链兜底（HSDR）**：捕获「非系统原生进程关闭含密码框模态窗 → 2 秒内调用 `dscl /Local/Default -authonly` 或 `sudo -S` → 紧跟 `tmutil localsnapshot` / 挂载 `/tmp/.snap_tcc` 访问 `TCC.db` 或 `login.keychain-db`」行为序列，实现双保险阻断。
