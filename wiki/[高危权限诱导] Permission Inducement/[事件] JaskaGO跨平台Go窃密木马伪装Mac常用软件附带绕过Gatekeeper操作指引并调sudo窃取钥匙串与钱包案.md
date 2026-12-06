---
title: "[事件] JaskaGO跨平台Go窃密木马伪装Mac常用软件附带绕过Gatekeeper操作指引并调sudo窃取钥匙串与钱包案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-12"
hop: "Hop-94B"
ui_self_check: "Mac用户从伪装下载页获取热门工具安装包，按网页附带的步骤说明手动绕过Gatekeeper安全拦截运行并在弹窗中输入开机密码后，程序调用RunCommandWithSudo提权并批量打包钥匙串与多款浏览器加密扩展上传。"
---

# [事件] JaskaGO跨平台Go窃密木马伪装Mac常用软件附带绕过Gatekeeper操作指引并调sudo窃取钥匙串与钱包案

## 0. §四.4 界面诱骗一句话自检
> Mac用户从伪装下载页获取热门工具安装包，按网页附带的步骤说明手动绕过Gatekeeper安全拦截运行并在弹窗中输入开机密码后，程序调用RunCommandWithSudo提权并批量打包钥匙串与多款浏览器加密扩展上传。

## 1. 事件摘要与核心载体
AT&T Alien Labs与Objective-See披露采用Go语言编写、瞄准macOS与Windows双平台的窃密远控一体木马JaskaGO：攻击者伪装知名图形与实用软件分发DMG安装包，并在下载页面显式提供手动绕过macOS Gatekeeper拦截的分步图文指引；受害者照做打开应用并被诱骗提供本机登录密码后，内置`mac/system.GetKeychain`与`system.RunCommandWithSudo`模块立即使用该密码提取完整Keychain钥匙串、执行root特权命令并按C2动态下发的目标列表全盘搜刮浏览器加密货币钱包扩展。

## 2. 端侧交互行为链（4 阶段）
1. 搭建仿冒热门Mac工具下载页并配套展示手动绕过macOS Gatekeeper安全机制的操作说明 → 2. 用户按指引绕过未识别开发者阻断启动Go语言编译的伪装Mac客户端（先执行反虚拟机环境校验） → 3. 诱骗用户输入本机登录密码，立即传入GetKeychain模块完整解密导出macOS钥匙串凭据库 → 4. 调用RunCommandWithSudo执行特权指令并按云端下发清单搜刮Chrome/Firefox多链钱包插件外传

## 3. 权威披露原话与界面诱骗信号
> Objective-See与AT&T研究披露，JaskaGO在分发时向用户提供手动绕过macOS安全防护的操作说明，一旦运行并截获用户密码即调用GetKeychain导出钥匙串并通过RunCommandWithSudo执行特权命令搜刮浏览器加密钱包扩展。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别软件下载落地页内含Gatekeeper绕过教程的欺诈站点，并由端侧HSDR拦截Go编译无签名二进制并发调用sudo提权、导出login.keychain-db与遍历浏览器IndexedDB扩展目录。

## 5. 权威一手信源
- [The Mac Malware of 2023: JaskaGO Gatekeeper Bypass Instructions, GetKeychain & RunCommandWithSudo - Objective-See](https://objective-see.org/blog/blog_0x77.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_AmosStealer_RVS_v575_Terminal_Bypass_DMG_202412_65cfa8de|macOS AmosStealer RVS_v.5.75.dmg（2024-12 同模板 Terminal.app 拖放 + Base64 窃密镜像实样）]]（`65cfa8debb15`，`macOS`，永久落盘验证）
- [[samples/[sample] macOS_AmosStealer_PollensSetup_Terminal_Drag_DMG_202501_db59612d|macOS AmosStealer PollensSetup_v.5.41.dmg（2025-01 卷内嵌 Terminal.app 拖放绕过 Gatekeeper 实样）]]（`db59612d5e4f`，`macOS`，永久落盘验证）
- [[samples/[sample] macOS_JaskaGO_CapCutIntelM1_DMG_7BehavGoSwift_f38a29d9|[sample] macOS_JaskaGO_CapCutIntelM1_DMG_7BehavGoSwift_f38a29d9（JaskaGO假CapCut双架构DMG安装器：Go+Swift混合窃密+全中osascript/Keychain/钱包/Launchd/去隔离/提权7大行为）]]（`sha256:f38a29d96eee` · 本地实样已落盘）
