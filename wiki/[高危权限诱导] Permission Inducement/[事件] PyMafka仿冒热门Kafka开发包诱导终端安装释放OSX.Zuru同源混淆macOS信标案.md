---
title: "[事件] PyMafka仿冒热门Kafka开发包诱导终端安装释放OSX.Zuru同源混淆macOS信标案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-05"
hop: "Hop-96B"
ui_self_check: "企业macOS研发人员在配置Apache Kafka开发环境时手误在终端输入`pip install pymafka`，看似正常的包安装输出背后已静默向`/var/tmp/zad`写入继承终端全部TCC权限的混淆Cobalt Strike后门信标。"
---

# [事件] PyMafka仿冒热门Kafka开发包诱导终端安装释放OSX.Zuru同源混淆macOS信标案

## 0. §四.4 界面诱骗一句话自检
> 企业macOS研发人员在配置Apache Kafka开发环境时手误在终端输入`pip install pymafka`，看似正常的包安装输出背后已静默向`/var/tmp/zad`写入继承终端全部TCC权限的混淆Cobalt Strike后门信标。

## 1. 事件摘要与核心载体
Sonatype与SentinelLabs相继披露针对企业级macOS与Linux开发者的PyPI拼写仿冒（Typosquatting）供应链投毒事件PyMafka：攻击者注册与下载量超424万次的知名Apache Kafka客户端库`pykafka`仅一字之差的恶意包`pymafka`；当macOS工程师在已获完全磁盘访问（Full Disk Access）或开发目录TCC授权的iTerm2/Terminal中执行`pip install`时，`setup.py`自动识别Darwin系统并从云服务器拉取名为`MacOs`的Mach-O载荷落地至监控盲区`/var/tmp/zad`赋权执行——SentinelLabs逆向证实其UPX脱壳后的二进制混淆特征与搜索推广木马`OSX.Zuru`高度同源，直接借终端父进程信任上下文向阿里云IP回连Cobalt Strike信标。

## 2. 端侧交互行为链（4 阶段）
1. 在PyPI官方源上架与企业高频库`pykafka`视觉和拼写极度近似的恶意包`pymafka`设置输入陷阱 → 2. 诱导macOS研发人员在已持有高敏TCC授权的本地终端或IDE命令行交互执行`pip install pymafka` → 3. 安装钩子`setup.py`检测macOS环境，静默下载远端`MacOs`二进制写入非常规临时目录`/var/tmp/zad`并赋予可执行权限 → 4. 无需触发Gatekeeper弹窗即直接复用终端父进程权限运行OSX.Zuru同源混淆的Cobalt Strike信标回连C2

## 3. 权威披露原话与界面诱骗信号
> Sonatype与SentinelLabs联合分析指出，恶意PyPI包pymafka通过拼写仿冒下载逾424万次的pykafka诱导开发者在终端安装，在macOS端自动下载具有OSX.Zuru独有混淆特征的Mach-O版Cobalt Strike信标至/var/tmp/zad静默驻留。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR在开发者终端执行`pip/npm/cargo`安装期间监测`setup.py`或构建子进程异常外连裸IP下载无签名Mach-O二进制并落地`/var/tmp`立即调用`chmod +x`拉起驻留信标的供应链越权链。

## 5. 权威一手信源
- [New 'pymafka' Malicious Package Drops Cobalt Strike on macOS, Windows, Linux - Sonatype](https://www.sonatype.com/blog/new-pymafka-malicious-package-drops-cobalt-strike-on-macos-windows-linux)
- [Use of Obfuscated Beacons in 'pymafka' Supply Chain Attack Signals a New Trend in macOS Attack TTPs - SentinelOne](https://www.sentinelone.com/labs/use-of-obfuscated-beacons-in-pymafka-supply-chain-attack-signals-a-new-trend-in-macos-attack-ttps/)
