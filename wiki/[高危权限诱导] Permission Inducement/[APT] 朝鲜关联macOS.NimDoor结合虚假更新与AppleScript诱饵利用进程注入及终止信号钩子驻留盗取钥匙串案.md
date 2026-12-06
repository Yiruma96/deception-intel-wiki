---
title: "[APT] 朝鲜关联macOS.NimDoor结合虚假更新与AppleScript诱饵利用进程注入及终止信号钩子驻留盗取钥匙串案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-07"
hop: "Hop-100B"
ui_self_check: "Web3企业员工被社交工程诱骗运行伪装更新的AppleScript引导脚本后，后台落地的Nim语言编译二进制不仅通过进程注入和加密WebSocket回连，一旦用户发现异常尝试强制结束进程或重启关机，捕获终止信号的钩子反而瞬间自动写回持久化启动项。"
---

# [APT] 朝鲜关联macOS.NimDoor结合虚假更新与AppleScript诱饵利用进程注入及终止信号钩子驻留盗取钥匙串案

## 0. §四.4 界面诱骗一句话自检
> Web3企业员工被社交工程诱骗运行伪装更新的AppleScript引导脚本后，后台落地的Nim语言编译二进制不仅通过进程注入和加密WebSocket回连，一旦用户发现异常尝试强制结束进程或重启关机，捕获终止信号的钩子反而瞬间自动写回持久化启动项。

## 1. 事件摘要与核心载体
SentinelLabs与Huntress追踪披露朝鲜APT组织针对Web3与加密货币初创公司投放的罕见多语言混合macOS攻击链`macOS.NimDoor`：攻击者延续高仿社工沟通与虚假组件更新脚本诱导受害者在macOS端运行第一阶段AppleScript，随后协同加载C++与在macOS恶意软件中极为罕见的Nim语言原生编译二进制及Bash窃密脚本；除了调用Bash脚本窃取macOS Keychain钥匙串凭据、浏览器数据与Telegram本地会话并经TLS加密`wss://`协议外传、以及实施macOS上少见的跨进程注入外，NimDoor独创“基于信号处理的反杀持久化（Signal-Based Persistence）”——专门注册捕获`SIGINT`与`SIGTERM`终止信号，每当用户通过活动监视器结束进程或系统关机重启发送退出信号瞬间，钩子函数立即在临死前重新写入持久化驻留配置。

## 2. 端侧交互行为链（4 阶段）
1. 定向社工接触Web3从业人员，以会议组件或开发环境虚假更新为诱饵诱导运行初始AppleScript引导脚本 → 2. 分阶段拉起轻量级AppleScript信标、Bash窃密器与罕见的Nim编译原生Mach-O核心载荷 → 3. 实施macOS进程注入并经加密`wss`通道通信，同步由Bash脚本打包提取Keychain钥匙串、浏览器及Telegram会话数据 → 4. 注册`SIGINT/SIGTERM`信号处理器拦截进程退出与系统关机事件，在被终止瞬间触发回写持久化配置实现“越杀越驻留”

## 3. 权威披露原话与界面诱骗信号
> SentinelLabs分析指出，朝鲜威胁组织针对Web3平台投放的macOS.NimDoor广泛使用AppleScript作为初始诱饵与轻量信标，结合Bash脚本窃取Keychain和Telegram数据，并在Nim二进制中首创利用SIGINT/SIGTERM终止信号处理器在进程被杀或系统重启时自动安装持久化。

## 4. 3B Agent 端侧防御与检测要点
结合HSDR在端侧清理可疑Nim/Mach-O进程时必须优先发送不可被用户态捕获拦截的`SIGKILL (-9)`而非`SIGTERM (-15)`，以防触发其临终信号处理器反写`LaunchAgents`持久化文件，并拦截Bash子进程批量读取Telegram `tdata`与钥匙串。

## 5. 权威一手信源
- [macOS NimDoor | DPRK Threat Actors Target Web3 with AppleScript Lures, Nim Binaries & SIGTERM Persistence - SentinelOne](https://www.sentinelone.com/labs/macos-nimdoor-dprk-threat-actors-target-web3-and-crypto-platforms-with-nim-based-malware/)
