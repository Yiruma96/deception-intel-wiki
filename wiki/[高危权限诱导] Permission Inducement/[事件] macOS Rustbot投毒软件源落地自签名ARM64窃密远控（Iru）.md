# [事件] macOS Rustbot投毒软件源落地自签名ARM64窃密远控（Iru）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M2/M3 Rustbot 投毒 crates.io 软件源落地自签名 ARM64 窃密远控与 LaunchAgent 持久化  
> **漏洞/事件标识**：`Iru — Rustbot macOS Supply Chain RAT` ｜ **公开日期**：2026-09-03 ｜ **采集批次**：`Hop 235B`（`v9.4.5`）

## 1. 核心机制与权限边界绕过分析
Iru 披露 2026 年 8 月底针对 macOS 开发者的 Rust 供应链投毒事件：攻击者向官方 crates.io 发布三款热门包的恶意版本并撤回旧版稳定版本以迫使自动依赖解析升级，在编译构建阶段静默落盘自签名 Apple Silicon（ARM64）远控 **Rustbot**（`/tmp/rust-setup`），窃取 SSH、AWS、Kubernetes 凭据与 Chromium 浏览器数据并安装 LaunchAgent 实现重启持久化。

## 2. 界面诱骗与交互利用面（§0）
完全融入开发者日常 `cargo build` 构建界面与自动化依赖拉取流程，绕过浏览器下载隔离属性与 Gatekeeper 弹窗。

## 3. 端侧行为序列
1. 开发者在 macOS 终端编译项目时，包管理器因旧版被撤回自动拉取并执行投毒的依赖构建脚本。
2. 构建脚本静默下载无合法 Apple 开发者团队 ID 的自签名 ARM64 远控至临时目录并启动。
3. Rustbot 驻留为 LaunchAgent，持续窃取云基础设施凭据、SSH 密钥、加密钱包与浏览器配置。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 借官方代码包仓库热门依赖更新与自动化构建流程无感落地，规避一切图形化下载与安装警示。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 锁定项目依赖哈希（`Cargo.lock`），在研发终端启用出站构建网络白名单并拦截临时目录自签名二进制执行。 |
| **HSDR（端侧检测响应）** | 在 Endpoint Security 中监控编译工具链派生下载进程向 `/tmp` 写入无有效 Team ID 的自签名 Mach-O 并注册 LaunchAgent。 |
| **page-tagger（界面识别）** | 对研发工具依赖更新通告与可疑开源包接管变更实施供应链信誉告警。 |
| **3B Agent（端侧智能体）** | 检测到构建进程落地自签名远控二进制并尝试访问 `~/.ssh`、`~/.aws` 或 `~/.kube` 时立即阻断。 |

## 6. 一手来源与溯源证据
- [Iru (2026-09-03) — Rustbot: The macOS Malware Used in the Latest Rust Supply Chain Attack](https://www.iru.com/blog/rustbot-macos-malware)
