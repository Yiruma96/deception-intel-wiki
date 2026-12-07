# [事件] The Hacker News 深度解析 AmnesiaStealer（2026-08）：原生假弹窗套密、macOS 26 FDA 边界与 Chromium 实时劫持链

- **追踪批次**：`Hop-169B`
- **涉及地区**：全球（macOS 终端，含 macOS 26 适配分支）
- **披露/更新时间**：2026-08-13
- **§0 准入自检**：满足 §0 准入要求：聚焦 AmnesiaStealer 优先调用原生弹窗（失败时降级 `osascript`）套取开机密码，复用至 `sudo -S` 与 `security unlock-keychain -p`、仿冒 Apple 崩溃报告落地 root `LaunchDaemon` 并下发 Rust 载荷实时接管 Chromium 浏览器的完整端侧链。

## 1. 机制与诱骗面综述

2026 年 8 月 13 日，The Hacker News 深度报道 Jamf 披露的多阶段 macOS 窃密木马 **AmnesiaStealer**。该木马在密码诱骗与系统对抗上展现出高度精细化：优先通过原生 macOS 弹窗（失败时才回退至 `osascript`）诱骗用户输入开机密码，随即复用于 `sudo -S` 特权读取与 `security unlock-keychain -p` 解锁钥匙串，并明文落盘至 `~/.pwd`；同时伪装 Apple 崩溃报告服务建立 root 级 `LaunchDaemon` 驻留，针对 macOS 26 显式识别无完全磁盘访问（FDA）权限时的受限边界，并支持经 C2 `remote_stream` 指令拉取第二阶段 Rust 二进制实时劫持 Chromium 浏览器会话。

## 2. 端侧四阶段交互链

1. 阶段 1（ClickFix 假 GitHub 页初始执行）：受害者受假冒开源项目 macOS 下载页诱骗在终端运行命令，拉起首阶段窃密载荷。
2. 阶段 2（双模假系统密码弹窗套密）：载荷优先渲染与原生系统无异的对话框索取开机密码（规避对 `osascript` 的专项监控，仅在失败时降级调用 `osascript`），捕获密码后保存至 `~/.pwd`。
3. 阶段 3（密码复用提权与假崩溃守护进程驻留）：将捕获密码直接管道送入 `sudo -S` 与 `security unlock-keychain -p` 完成提权与钥匙串解锁，并落地伪装 Apple 崩溃报告服务的 root `LaunchDaemon`。
4. 阶段 4（动态适配 FDA 边界与实时浏览器劫持）：在 macOS 26 上自动跳过缺乏 FDA 权限无法读取的受保护容器，同时响应 C2 `remote_stream` 指令拉取 Rust 模块实现对受害者 Chromium 浏览器的实时远程操控。

## 3. 核心要点提炼

- 绕过 `osascript` 单一监控：优先走原生弹窗、仅失败回退 `osascript` 的策略使传统仅盯防 `osascript` 假弹窗的规则出现盲区。
- 密码一次套取全链复用：单个开机密码即可贯通 `sudo -S`、钥匙串解锁与 root `LaunchDaemon` 安装，凸显 M4 假密码框的致命放大效应。
- 从静默窃密升级为实时控浏览器：二阶段 Rust 模块支持 `remote_stream` 实时接管 Chromium，直接绕过部分离机 Cookie 重放风控。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：将“非系统进程弹出密码输入窗（含原生弹窗与 `osascript`）+ 短时内调用 `sudo -S`、`security unlock-keychain -p` 或写入 `~/.pwd` 与仿冒 Apple 命名的 `LaunchDaemon`”设为高危拦截图谱。
- **HSDR（高敏权限动态收敛）**：严格审计 `/Library/LaunchDaemons/` 中仿冒 `com.apple.*` 命名但签名主体非 Apple 的守护进程，并强化 macOS 26+ 浏览器容器的 TCC 硬隔离。
- **page-tagger**：识别仿冒 GitHub Releases 下载页的 ClickFix 终端粘贴卡片及高仿系统密码提示窗口。
- **3B Agent**：串联终端异常首阶段执行、密码弹窗触发、钥匙串解锁及二阶段 Rust 模块拉取行为，即时阻断实时浏览器劫持链路。

## 5. 一手验证来源

- [AmnesiaStealer Hijacks Chromium Sessions to Give Attackers Live Browser Control on macOS - The Hacker News](https://thehackernews.com/2026/08/amnesiastealer-hijacks-chromium.html)
