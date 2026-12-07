# [事件] Infosecurity Magazine 披露 Huntress Go 语言 macOS 窃密木马（2026-08）：假 CAPTCHA ClickFix 与 `DRAIN` 加密钱包抽干链

- **追踪批次**：`Hop-173B`
- **涉及地区**：全球（macOS 终端，关联受制裁防弹主机商 Aeza Group 基础设施）
- **披露/更新时间**：2026-08-10
- **§0 准入自检**：满足 §0 准入要求：聚焦 Huntress 于 2026 年 6 月发现、8 月披露的 Go 语言 macOS ClickFix 窃密木马，涵盖假 CAPTCHA 终端粘贴诱骗、按架构拉取 Go Mach-O 载荷、收割浏览器/Apple 钥匙串及内置 `DRAIN` 钱包抽干模块。

## 1. 机制与诱骗面综述

2026 年 8 月 10 日，Infosecurity Magazine 报道 MDR 厂商 Huntress 披露的新型 Go 语言 macOS 窃密木马（其加载器与 C2 基础设施关联至受制裁俄罗斯防弹主机商 Aeza Group）。该活动依托 **假 CAPTCHA 验证弹窗型 ClickFix** 社工手法诱导 macOS 用户将长串命令复制粘贴至 Terminal 执行，随后先运行 Bash 环境探测加载器识别芯片架构（Intel / Apple Silicon），再拉取匹配的 Go 编写 Mach-O 窃密载荷，全量收割浏览器密码库、Apple 钥匙串与缓存凭据，并内置专用 **`DRAIN`** 函数自动检测加密钱包余额并立即将资产转移至攻击者地址。

## 2. 端侧四阶段交互链

1. 阶段 1（假人机验证 ClickFix 弹窗诱骗）：受害者在受污染网页遭遇高仿 CAPTCHA 人机验证弹窗，被要求“复制长串验证命令并粘贴到 Terminal 终端运行”。
2. 阶段 2（Bash 架构探测与精准载荷下发）：粘贴执行的终端命令拉取 Bash 探测脚本收集系统版本与 CPU 架构，按需下载适配本机的原生 Go Mach-O 二进制，全程绕过浏览器 Quarantine 标记。
3. 阶段 3（浏览器与钥匙串全量凭据刮取）：Go 载荷结合社工套密或本地存储读取，集中窃取主流浏览器密码库、Apple 钥匙串数据与本地缓存凭据。
4. 阶段 4（`DRAIN` 模块自动化抽干加密资产）：内置 `DRAIN` 函数自动核查本地加密钱包余额并直接发起资金重定向，将部分或全部数字资产迅速转入攻击者控制钱包。

## 3. 核心要点提炼

- 从静态窃密升级为主动资产抽干：内置 `DRAIN` 自动化余额检测与转账逻辑，大幅压缩受害者发现异常并转移资产的应急窗口。
- Go 跨架构原生 Mach-O 趋势：相比纯 AppleScript，Go 编译的原生双架构载荷更易于封装复杂加密钱包交互逻辑并规避传统脚本特征。
- 前端拦截与隔离并重：除教育与 DNS 拦截外，一旦误执行 ClickFix 命令需立即将 Mac 切换至网络隔离模式并全量轮换凭据与钱包。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：建立“交互式终端粘贴执行外部脚本 -> 下载架构匹配未公证 Go Mach-O -> 读取浏览器密码库/钥匙串及本地加密钱包目录”的高危窃密图谱。
- **HSDR（高敏权限动态收敛）**：在 macOS 26.4+ 开启系统级终端粘贴命令预扫描，并对未公证二进制访问浏览器凭据与加密钱包目录实施强拦截。
- **page-tagger**：精准识别冒充 CAPTCHA 人机校验、引导用户复制命令打开 Terminal 粘贴运行的 ClickFix 网页弹窗。
- **3B Agent**：串联浏览器剪贴板写入、Terminal 粘贴执行与未公证 Go 二进制首次访问加密钱包路径的完整证据链，在 `DRAIN` 转账触发前强制冻结进程。

## 5. 一手验证来源

- [Go-Based macOS Malware Steals Crypto and Secrets - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/gobased-macos-malware-crypto-and/)
