---
title: "[APT] Lazarus组织OSX.WatchCat与OSX.Yort伪装加密货币看盘与交易应用诱导安装植入WebShell远控案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-12"
hop: "Hop-90B"
ui_self_check: "加密货币从业者下载安装伪装行情或交易客户端的macOS应用包后，程序通过launchctl静默加载持久化守护进程并开启带硬编码令牌校验的WebShell与远程命令通道。"
---

# [APT] Lazarus组织OSX.WatchCat与OSX.Yort伪装加密货币看盘与交易应用诱导安装植入WebShell远控案

## 0. §四.4 界面诱骗一句话自检
> 加密货币从业者下载安装伪装行情或交易客户端的macOS应用包后，程序通过launchctl静默加载持久化守护进程并开启带硬编码令牌校验的WebShell与远程命令通道。

## 1. 事件摘要与核心载体
SentinelOne（Phil Stokes）与Objective-See剖析朝鲜Lazarus组织针对macOS加密资产目标部署的OSX.WatchCat与OSX.Yort同源后门家族：延续AppleJeus社会工程脉络，通过高仿加密货币应用诱骗目标下载手动放行安装；程序运行后调用launchctl load静默注册后台LaunchAgent，除具备文件上下传、进程强杀与popen任意Shell命令执行能力外，还罕见内置Auth_WebShell鉴权循环与远控端维持隐蔽交互。

## 2. 端侧交互行为链（4 阶段）
1. 定向推介伪装加密货币交易与资产管理的macOS应用安装包诱导目标下载运行 → 2. 用户放行启动伪装客户端后程序调用popen执行launchctl load静默注册持久化代理 → 3. 启动Auth_WebShell鉴权循环携带硬编码校验令牌向远控基础设施报到 → 4. 接收指令执行任意终端Shell命令、上下传本地私钥文档并在任务后自擦除敏感文件

## 3. 权威披露原话与界面诱骗信号
> Sharing overlaps with Lazarus Group backdoor OSX.Yort, OSX.WatchCat is delivered via trojanized macOS applications, invoking launchctl load for persistence, popen for remote command execution, and a custom Auth_WebShell check-in loop.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR监控新安装的金融看盘类macOS应用调用popen执行launchctl load加载隐藏plist及建立周期性WebShell命令轮询通道的行为。

## 5. 权威一手信源
- [The Mac Malware of 2020: Lazarus OSX.WatchCat and OSX.Yort Backdoor Analysis](https://objective-see.org/downloads/MacMalware_2020.pdf)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_LazarusYort_DotHiddenFlash_ValidMacDevCert_e472ffb6|[sample] macOS_LazarusYort_DotHiddenFlash_ValidMacDevCert_e472ffb6（朝鲜Lazarus OSX.Yort实样：持有有效Apple开发者签名Oleg Krasilnikov+点号隐藏Mach-O .Flash Player+截屏与钥匙串窃密）]]（`sha256:e472ffb6fb34` · 本地实样已落盘）
