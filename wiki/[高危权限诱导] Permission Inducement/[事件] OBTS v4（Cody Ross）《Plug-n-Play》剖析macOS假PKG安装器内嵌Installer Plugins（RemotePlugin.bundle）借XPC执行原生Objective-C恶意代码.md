---
title: "[事件] OBTS v4（Cody Ross）《Plug-n-Play》剖析macOS假PKG安装器内嵌Installer Plugins（RemotePlugin.bundle）借XPC执行原生Objective-C恶意代码"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-10"
hop: "Hop-138B"
ui_self_check: "攻击者无需依赖显眼的preinstall/postinstall Shell脚本，可在假PKG安装包中嵌入自定义Objective-C编写的Installer Plugins，经com.apple.InstallerRemotePluginService XPC在正常安装向导界面展示期间静默调用原生macOS API执行载荷。"
---

# [事件] OBTS v4（Cody Ross）《Plug-n-Play》剖析macOS假PKG安装器内嵌Installer Plugins（RemotePlugin.bundle）借XPC执行原生Objective-C恶意代码

## 0. §四.4 界面诱骗一句话自检
> 攻击者无需依赖显眼的preinstall/postinstall Shell脚本，可在假PKG安装包中嵌入自定义Objective-C编写的Installer Plugins，经com.apple.InstallerRemotePluginService XPC在正常安装向导界面展示期间静默调用原生macOS API执行载荷。

## 1. 事件摘要与核心载体
安全研究员Cody Ross在Objective by the Sea v4发表演讲《Plug-n-Play》，系统揭露macOS PKG安装包中常被传统安全工具忽视的高危执行面——Installer Plugins：与广受监控的preinstall/postinstall Shell脚本不同，Installer Plugins允许PKG以Objective-C原生二进制（RemotePlugin.bundle）形式嵌入自定义安装向导界面，并在用户打开Installer.app浏览“欢迎/许可协议”等看似无害的界面阶段，即由com.apple.InstallerRemotePluginService通过XPC加载执行完整原生macOS API；研究同时详述了在macOS 10.16+脱离内核访问后如何依托Endpoint Security Framework（ESF）监控进程、文件I/O与动态库加载以捕获此类隐蔽PKG插件载荷。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者制作不含可疑Shell脚本、但内嵌恶意Objective-C RemotePlugin.bundle的伪装PKG安装包 → 2. 诱导macOS用户双击打开该PKG进入高度逼真的原生Installer.app安装向导界面 → 3. 甚至在受害者尚未点击最终“安装”按钮前，Installer.app已通过XPC服务com.apple.InstallerRemotePluginService加载并执行恶意插件代码 → 4. 借原生macOS API完成环境侦察、假密码框诱导或二阶段载荷落地，同时规避仅查杀安装脚本的静态检测

## 3. 权威披露核心信号与界面诱骗机制
> OBTS v4《Plug-n-Play》揭示macOS PKG可内嵌Objective-C Installer Plugins并经com.apple.InstallerRemotePluginService XPC静默调用原生API，绕过传统安装脚本检测。

## 4. 3B Agent 端侧防御与检测要点
端侧SG在审查外部PKG包时必须同步解包检查Plugins目录下的Mach-O二进制（RemotePlugin.bundle），HSDR应基于ESF监控InstallerRemotePluginService异常外联与落盘行为。

## 5. 权威一手信源
- [Plug-n-Play (macOS Installer Plugins & ESF Analysis) - OBTS v4](https://objectivebythesea.org/v4/talks/OBTS_v4_cRoss.pdf)
