---
title: "[事件] OBTS v7剖析macOS PackageKit框架（system_installd）继承特权与PKShoveInstallOperation缺陷致Root提权及全量TCC绕过案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-10"
hop: "Hop-125B"
ui_self_check: "由于macOS安装框架PackageKit的system_installd进程持有可由子进程继承的com.apple.rootless.install.heritable特权，恶意利用PKShoveInstallOperation目标子路径缺陷即可突破SIP保护并连带实现全量TCC零弹窗绕过。"
---

# [事件] OBTS v7剖析macOS PackageKit框架（system_installd）继承特权与PKShoveInstallOperation缺陷致Root提权及全量TCC绕过案

## 0. §四.4 界面诱骗一句话自检
> 由于macOS安装框架PackageKit的system_installd进程持有可由子进程继承的com.apple.rootless.install.heritable特权，恶意利用PKShoveInstallOperation目标子路径缺陷即可突破SIP保护并连带实现全量TCC零弹窗绕过。

## 1. 事件摘要与核心载体
Objective by the Sea v7演讲《Endless Exploits》（Mickey Jin）深度揭示macOS PackageKit安装框架反复出现的高危权限突破链：系统安装守护进程system_installd拥有极具威力的可继承权限声明com.apple.rootless.install.heritable（赋予服务及其全部子进程更新SIP受保护路径的CS_INSTALLER特权）；当PKShoveInstallOperation将提取载荷从受SIP保护的沙箱仓库移至部分子路径未受SIP保护的目标安装目录时，攻击者可构造路径/逻辑利用链窃取特权上下文，不仅达成Root本地提权与SIP绕过，更意味着直接获得突破全机TCC隐私限制的能力。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者面向macOS终端投递特制PKG安装包或借低权落地载荷触发PackageKit安装流程 → 2. 瞄准携带com.apple.rootless.install.heritable可继承特权的system_installd服务及其PKShoveInstallOperation操作 → 3. 利用目标安装子路径未受SIP严格保护的边界缺口劫持文件移动或子进程执行上下文 → 4. 顺势实现Root提权、穿透SIP防护并零弹窗全量绕过macOS TCC隐私隔离

## 3. 权威披露核心信号与界面诱骗机制
> PackageKit的system_installd持有可继承com.apple.rootless.install.heritable特权，一旦PKShoveInstallOperation遭利用穿透SIP即同步瓦解全机TCC隐私防线。

## 4. 3B Agent 端侧防御与检测要点
端侧SG + HSDR应对外部来源PKG安装脚本（preinstall/postinstall）及system_installd异常向非标准目录执行文件替换与派生非苹果签名子进程的行为实施强拦截。

## 5. 权威一手信源
- [Endless Exploits: PackageKit Framework SIP & TCC Bypass - OBTS v7](https://objectivebythesea.org/v7/talks/OBTS_v7_mJin.pdf)
