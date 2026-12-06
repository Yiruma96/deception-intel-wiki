---
title: "[事件] CrateDepression仿冒Rust高精度计算库诱导macOS开发者构建触发Poseidon远控案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-05"
hop: "Hop-96B"
ui_self_check: "macOS系统上的Rust开发者在项目依赖或命令行误引拼写相近的`rustdecimal`库并执行`cargo build`编译时，构建脚本暗中拉取`/tmp/git-updater.bin`植入具备截屏与键盘记录能力的Mythic Poseidon后门。"
---

# [事件] CrateDepression仿冒Rust高精度计算库诱导macOS开发者构建触发Poseidon远控案

## 0. §四.4 界面诱骗一句话自检
> macOS系统上的Rust开发者在项目依赖或命令行误引拼写相近的`rustdecimal`库并执行`cargo build`编译时，构建脚本暗中拉取`/tmp/git-updater.bin`植入具备截屏与键盘记录能力的Mythic Poseidon后门。

## 1. 事件摘要与核心载体
SentinelLabs与Objective-See（Patrick Wardle《Mac Malware of 2022》）披露针对Rust生态及macOS研发终端的供应链诱骗攻击CrateDepression：攻击者在crates.io上架仿冒知名金融高精度十进制库`rust_decimal`（去掉下划线）的恶意包`rustdecimal`；一旦macOS开发者在受信终端或IDE中引入并编译该项目，包内自定义构建逻辑即检测CI/本地环境并从伪装GitHub域名的`api.githubio.codes`下载Mach-O载荷保存为`/tmp/git-updater.bin`执行，植入开源红队框架Mythic的macOS专用后门Poseidon，注册LaunchAgent/Login Item持久化并直接调用截屏（screencapture）、键盘记录与SOCKS代理模块。

## 2. 端侧交互行为链（4 阶段）
1. 在Rust官方仓库发布去掉下划线的仿冒包`rustdecimal`，精准钓鱼检索高精度小数计算库的开发者 → 2. 诱导macOS工程师将其写入`Cargo.toml`并在已授权本地开发环境的终端执行`cargo build`触发编译期代码执行 → 3. 构建脚本连接高仿域名`api.githubio.codes`拉取Mach-O载荷写入`/tmp/git-updater.bin`静默启动 → 4. 部署Mythic Poseidon远控代理并写入启动项，继承终端上下文执行屏幕截取、按键记录、端口扫描与SOCKS内网穿透

## 3. 权威披露原话与界面诱骗信号
> Objective-See与SentinelLabs报告披露，CrateDepression通过拼写仿冒Rust热门库诱导macOS与Linux开发者编译执行，从伪造GitHub接口下载/tmp/git-updater.bin释放Mythic Poseidon后门，注册启动项并开启截屏、键盘记录及SOCKS代理功能。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG层建立包管理器（crates.io/PyPI/npm）同音近形包名编辑距离告警，并由HSDR阻断编译器构建子进程（`build-script-build`）向`/tmp`释放伪装`git-updater`的无签名Mach-O及注册持久化启动项。

## 5. 权威一手信源
- [The Mac Malware of 2022: CrateDepression Rust Typosquatting Dropping Mythic Poseidon - Objective-See](https://objective-see.org/blog/blog_0x71.html)
- [SentinelLabs Analysis of CrateDepression and PyMafka macOS Supply Chain Beacons - SentinelOne](https://www.sentinelone.com/labs/use-of-obfuscated-beacons-in-pymafka-supply-chain-attack-signals-a-new-trend-in-macos-attack-ttps/)
