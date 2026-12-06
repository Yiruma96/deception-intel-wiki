---
title: "[事件] 无签名DynamicLake.dmg伪装Mac灵动岛美化工具诱导用户执行拖入终端操作绕过Gatekeeper窃取云与开发凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球个人与开发者Mac"
date: "2026-04"
hop: "Hop-102B"
ui_self_check: "Mac用户访问高仿灵动岛插件官网dynamiclake.org下载无签名DynamicLake.dmg后，按网页图文引导将挂载卷内的安装程序直接鼠标拖拽进Terminal窗口按回车运行，瞬间绕过Gatekeeper未知开发者拦截导致钥匙串及SSH、AWS、K8s凭据被洗劫。"
---

# [事件] 无签名DynamicLake.dmg伪装Mac灵动岛美化工具诱导用户执行拖入终端操作绕过Gatekeeper窃取云与开发凭据案

## 0. §四.4 界面诱骗一句话自检
> Mac用户访问高仿灵动岛插件官网dynamiclake.org下载无签名DynamicLake.dmg后，按网页图文引导将挂载卷内的安装程序直接鼠标拖拽进Terminal窗口按回车运行，瞬间绕过Gatekeeper未知开发者拦截导致钥匙串及SSH、AWS、K8s凭据被洗劫。

## 1. 事件摘要与核心载体
微软Defender专家威胁狩猎团队（Microsoft Defender Experts）披露利用macOS桌面交互盲区绕过Gatekeeper的无签名DMG投递链：攻击者搭建仿冒热门Mac刘海屏灵动岛增强工具的钓鱼站`dynamiclake[.]org`分发完全未签名公证的`DynamicLake.dmg`；由于用户在Finder中直接双击未签名应用会被macOS Sequoia/Tahoe Gatekeeper硬阻断，网页与磁盘映像专门配套展示直观的**“拖入终端（Drag-into-Terminal）”**分步操作指引，诱导用户打开系统Terminal并将挂载的二进制/脚本直接拖入终端窗口回车执行——借已经过系统签名的Terminal父进程上下文规避Finder启动路径的Gatekeeper弹窗拦截，无缝窃取钥匙串、浏览器密码库及`~/.ssh`、Kubernetes配置与AWS开发者凭据。

## 2. 端侧交互行为链（4 阶段）
1. 架设高仿Mac桌面美化工具官网`dynamiclake[.]org`吸引用户下载未签名的`DynamicLake.dmg`磁盘映像 → 2. 针对直接双击触发Gatekeeper拦截的问题，在网页与挂载界面提供“打开Terminal并将图标拖入终端窗口回车”的交互引导 → 3. 用户执行“Drag-into-Terminal”动作，由受信任的`Terminal.app`交互式Shell直接拉起挂载卷内未公证二进制从而规避Finder端Gatekeeper阻断 → 4. 载荷落地搜刮macOS Keychain、主流浏览器凭据库及SSH私钥、Kubernetes集群配置、AWS密钥与数字货币钱包

## 3. 权威披露原话与界面诱骗信号
> 微软Defender专家团队追踪指出，攻击者通过仿冒站点dynamiclake[.]org投递无签名磁盘映像DynamicLake.dmg，专门诱导用户遵循“拖入终端（drag-into-Terminal）”执行路径绕过Gatekeeper防护，进而窃取钥匙串及SSH、Kubernetes与AWS开发凭据。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层监控交互式`zsh/bash`直接执行位于只读挂载卷`/Volumes/*/`下的无签名可执行文件或隐藏脚本（典型Drag-into-Terminal特征），并结合`DisableLocalAdminMerge`防止木马骗取本地管理员权限后自加杀软排除项。

## 5. 权威一手信源
- [Hunting Infostealers - macOS Threats: DynamicLake.dmg Drag-into-Terminal Gatekeeper Bypass - Microsoft Defender Experts](https://techcommunity.microsoft.com/blog/microsoft-defender-experts/hunting-infostealers---macos-threats/4494435)
