# Atomic macOS Stealer（AMOS）2026 假工具包与管理员口令诱导链

- **追踪批次**：`Hop 210B`（v8.2.0）
- **涉及地区**：全球（macOS 个人与企业开发者/金融用户）
- **披露/更新时间**：2026-09-16
- **所属子类**：`M2/M4（假安装页 + 系统管理员口令框诱导）`（macOS）
- **§0 准入自检**：通过（具备明确 App/界面诱骗或端侧授权边界突破环节、完整四阶段交互链及端侧四层检测落地）

## 1. 机制与诱骗面综述

Aviatrix 威胁研究中心于 2026 年 9 月披露的 AMOS（Atomic macOS Stealer）2026 年活跃波次分析显示，攻击者利用高频轮换域名搭建高仿 macOS 工具包安装页诱导下载，执行后通过伪造系统级管理员鉴权提示框骗取用户登录口令，并借助隐藏目录与 Shell 脚本建立持久化，全面收割浏览器凭据、Binance/TonKeeper 加密钱包、Telegram 数据、AWS/GCP 云凭据、Docker 配置及 FileZilla 凭据。

## 2. 端侧四阶段交互链

1. 【阶段1·仿冒 macOS 工具包落地页】利用快速轮换域名与搜索引擎投毒分发高仿 macOS 实用工具安装页面，诱导受害者下载恶意安装器。
2. 【阶段2·仿冒管理员密码框诱导】安装器启动后弹出高仿 macOS 系统认证弹窗，以“安装需要管理员权限/修复系统组件”为由循环索取开机登录密码。
3. 【阶段3·口令校验与隐藏持久化】利用骗取的管理员口令解锁敏感数据并创建隐藏目录与 Shell 持久化脚本，规避常规文件列表排查。
4. 【阶段4·全量凭据打包外传】批量采集浏览器 Cookie/密码、加密钱包（Binance、TonKeeper）、Telegram、命令历史、AWS/GCP 云凭证及 Docker/FileZilla 配置，通过 HTTP POST 外传至轮换 C2。

## 3. 核心要点提炼

- 域名、IP 与样本哈希高频轮换，使传统纯静态签名和 URL 黑名单在 2026 波次中明显滞后。
- 核心提权与解锁环节仍高度依赖“仿冒系统管理员密码对话框”这一端侧 UI 诱导原语，是行为检测的高置信度锚点。
- 窃密范围已从消费级加密钱包延伸至企业级 AWS/GCP 凭证、Docker 配置与 Shell 命令历史，对企业 macOS 办公终端威胁显著放大。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态/安装前置风控）**：拦截无合法 Developer ID 公证或来自新注册轮换域名的安装器；对非系统进程发起的伪造密码提示行为建立安装前静态与沙箱预检。
- **HSDR（端侧运行时行为审计）**：监控 `osascript`、未签名二进制发起的密码输入框（`display dialog ... with hidden answer`）及随后对 `~/.aws`、`~/.docker`、浏览器配置目录与钱包路径的短时集中读取和外联行为。
- **page-tagger（界面与话术语义识别）**：识别仿冒 macOS 工具包下载页与非系统进程渲染的“需要管理员密码以继续安装”伪造鉴权弹窗。
- **3B Agent（端侧交互拦截与实时提示）**：3B Agent 在检测到非系统鉴权服务（非 `SecurityAgent`）弹出隐藏输入密码框时立即提示“此密码框由第三方脚本伪造，切勿输入开机密码”，并阻断后续隐藏目录写入。

## 5. 一手验证来源

- [Aviatrix Threat Research — AMOS Stealer Targets macOS: 2026 Campaign Analysis](https://aviatrix.ai/threat-research-center/atomic-macos-amos-stealer-activity-2026/)（收录日期：2026-12-08）
