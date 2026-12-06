---
title: "[事件] SecurityWeek解析Rust多阶段AmnesiaStealer：伪GitHub下载页终端投递、覆写Chrome Safe Storage钥匙串键与无头浏览器接管案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-111B"
ui_self_check: "受害者在高仿GitHub开源项目下载页复制命令粘贴进Terminal后，Rust编写的AmnesiaStealer不仅本地验密、尝试两类TCC绕过，还能在接收到remote_stream指令时克隆整个浏览器配置并在后台无头模式接管全部登录态。"
---

# [事件] SecurityWeek解析Rust多阶段AmnesiaStealer：伪GitHub下载页终端投递、覆写Chrome Safe Storage钥匙串键与无头浏览器接管案

## 0. §四.4 界面诱骗一句话自检
> 受害者在高仿GitHub开源项目下载页复制命令粘贴进Terminal后，Rust编写的AmnesiaStealer不仅本地验密、尝试两类TCC绕过，还能在接收到remote_stream指令时克隆整个浏览器配置并在后台无头模式接管全部登录态。

## 1. 事件摘要与核心载体
SecurityWeek 援引 Jamf 深度调查剖析了基于 Rust 构建、配置驱动的三阶段 macOS 窃密与远控威胁 `AmnesiaStealer`。攻击者搭建高仿 GitHub 软件下载页面诱导 Mac 用户将安装命令粘贴至 `Terminal` 执行；第一阶段 Shell 脚本拉起主窃密程序，采用按 macOS 系统版本分支的攻击逻辑——先弹窗索要开机密码并本地验证、复制登录与数据保护钥匙串，并尝试针对 Safari Cookie 与 `TCC.db` 完全磁盘访问的两套 TCC 绕过手法；针对 Chrome、Brave、Arc、Edge 等六款 Chromium 内核浏览器，它在无法直接解密时甚至会**覆写登录钥匙串中对应浏览器的 `Safe Storage` 密钥**；更危险的是第三阶段远控模块：一旦收到 `remote_stream` 指令，木马即克隆受害者完整浏览器 Profile 并以无头（Headless）模式在后台启动，使攻击者实时交互式操控受害者已登录的云盘、网银与企业后台。

## 2. 端侧交互行为链（4 阶段）
1. **L0 高仿GitHub项目下载页终端命令诱导**：通过伪造开源工具下载页诱骗 Mac 用户复制粘贴单行终端指令跳过 Gatekeeper 下载校验。
2. **L1–L2 本地验密、双TCC绕过尝试与钥匙串收割**：弹出假系统密码框经本地校验后复制 `login` 与数据保护钥匙串，同时按系统版本分支尝试挂载快照与注入 `TCC.db` 绕过限制。
3. **L3 覆写Chromium Safe Storage键与LaunchDaemon驻留**：定向扫荡六款 Chromium 浏览器与 Apple Notes，必要时覆写钥匙串中的 `Safe Storage` 项并注册 `LaunchDaemon` 持久化。
4. **L4 remote_stream克隆浏览器配置无头实时接管**：按需拉取第三阶段流控模块，克隆本地浏览器配置文件并在无头浏览器中实现免密码交互式会话劫持。

## 3. 权威披露原话与界面诱骗信号
> SecurityWeek 综述指出，AmnesiaStealer 将 Rust 多阶段构建、按版本分支的 TCC 绕过尝试、破坏性覆写 Chrome Safe Storage 钥匙串键与 remote_stream 无头浏览器会话克隆融为一体，使 macOS 窃密迈向实时交互控管。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测 Rust 编译 Mach-O 中硬编码的多款 Chromium 浏览器配置路径、对 `Safe Storage` 钥匙串项的写操作及 `LaunchDaemon` 注册逻辑。
- **page-tagger（页面打标）**：拦截仿冒 GitHub Releases 页面却不提供标准二进制附件、反而要求粘贴 `Terminal` 命令的钓鱼下载页。
- **HSDR + 3B Agent**：监控非浏览器进程复制完整 Chromium `User Data` 目录并以 `--headless` 参数拉起浏览器实例的异常会话劫持行为并立即阻断。

## 5. 权威一手信源
- [AmnesiaStealer Rust macOS Malware: Counterfeit GitHub Terminal Lure, TCC Bypasses, Safe Storage Overwrite & Headless Browser Hijack - SecurityWeek](https://www.securityweek.com/amnesiastealer-macos-malware-steals-data-controls-browser-sessions/)
