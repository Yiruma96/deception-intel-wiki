---
title: "[事件] macOS窃密器AppleProcessHub伪装系统动态库libsystd拉取二阶段Bash脚本窃取钥匙串与SSH及终端历史案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-05"
hop: "Hop-100B"
ui_self_check: "Mac技术人员不慎运行伪装成系统底层组件名称（libsystd.dylib）的极低检出率加载器后，程序连接高仿苹果官方服务域名appleprocesshub拉取二阶段Bash脚本，一次性搬空Keychain密码、SSH私钥、GitHub配置及完整zsh与bash历史以横向渗透企业内网。"
---

# [事件] macOS窃密器AppleProcessHub伪装系统动态库libsystd拉取二阶段Bash脚本窃取钥匙串与SSH及终端历史案

## 0. §四.4 界面诱骗一句话自检
> Mac技术人员不慎运行伪装成系统底层组件名称（libsystd.dylib）的极低检出率加载器后，程序连接高仿苹果官方服务域名appleprocesshub拉取二阶段Bash脚本，一次性搬空Keychain密码、SSH私钥、GitHub配置及完整zsh与bash历史以横向渗透企业内网。

## 1. 事件摘要与核心载体
Kandji（Iru）威胁实验室联合Moonlock与MalwareHunterTeam剖析了初始VirusTotal仅2家检出的企业渗透向macOS窃密木马`AppleProcessHub`：攻击者将一阶段Mach-O下载器精心命名为极具系统底层库迷惑性的`libsystd.dylib`，并将C2基础设施架设在高仿苹果官方域名的`appleprocesshub[.]com`上；一旦受害者被诱导运行初始组件，加载器立即从上述伪装域名拉取执行二阶段Bash收集脚本——除常规导出macOS Keychain钥匙串外，该木马高度聚焦企业横向移动情报，专门打包提取`~/.ssh`密钥与known_hosts、`~/.gitconfig`及完整的`~/.zsh_history`与`~/.bash_history`命令行记录，使攻击者得以顺藤摸瓜定位企业内部服务器IP、跳板机域名与生产环境路径。

## 2. 端侧交互行为链（4 阶段）
1. 投递伪装成系统级底层动态库名称`libsystd.dylib`的低检出Mach-O初始下载器诱导Mac用户运行 → 2. 连接冠以`appleprocesshub[.]com`高仿苹果系统服务名称的C2服务器，绕过粗粒度域名信誉巡检拉取二阶段Bash脚本 → 3. 在当前用户上下文执行脚本，精准搜刮Keychain钥匙串、SSH密钥对、GitHub配置及完整`bash/zsh`终端历史记录 → 4. 将打包数据回传C2，供攻击者从终端历史命令中提取内网主机名、私有IP与运维口令将个人失陷升级为全公司内网入侵

## 3. 权威披露原话与界面诱骗信号
> Kandji（Iru）技术拆解报告指出，低检出率的AppleProcessHub窃密器以libsystd.dylib伪装系统文件运行，从高仿域名appleprocesshub[.]com拉取执行二阶段Bash脚本，专门窃取Keychain、GitHub配置、SSH信息及bash/zsh历史以支撑对受害者所属企业的纵深渗透。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR拦截非系统路径进程从含`apple`字样的近期新注册外部域名（如`appleprocesshub[.]com`）执行`curl | bash`内存或落地脚本，并对单进程短时间内并发读取`login.keychain-db`、`~/.ssh/id_*`与`.zsh_history`的行为立即熔断。

## 5. 权威一手信源
- [Dissecting the macOS 'AppleProcessHub' Stealer (libsystd.dylib) Harvesting Keychain, SSH & Shell History - Kandji (Iru)](https://www.kandji.io/blog/macos-appleprocesshub-stealer)
