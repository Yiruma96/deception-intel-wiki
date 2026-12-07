---
title: "[事件] Apple Platform Security《Startup Disk security policy control》：Apple Silicon每系统独立启动策略与社工诱导降级“降低安全性”防线"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-12"
hop: "Hop-145B"
ui_self_check: "Apple官方启动磁盘安全策略控制文档明确Apple Silicon Mac为每个已安装macOS实例独立维护启动安全策略（Full/Reduced/Permissive），揭示盗版驱动与高阶间谍软件诱导用户进恢复模式将启动策略降级为“降低安全性”以加载恶意Kext的社工路径。"
---

# [事件] Apple Platform Security《Startup Disk security policy control》：Apple Silicon每系统独立启动策略与社工诱导降级“降低安全性”防线

## 0. §四.4 界面诱骗一句话自检
> Apple官方启动磁盘安全策略控制文档明确Apple Silicon Mac为每个已安装macOS实例独立维护启动安全策略（Full/Reduced/Permissive），揭示盗版驱动与高阶间谍软件诱导用户进恢复模式将启动策略降级为“降低安全性”以加载恶意Kext的社工路径。

## 1. 事件摘要与核心载体
Apple官方《Startup Disk security policy control for a Mac with Apple silicon》说明了Apple Silicon Mac与Intel Mac在启动安全管控上的根本差异：安全策略按每个已安装操作系统实例独立绑定，用户在recoveryOS的“启动安全性实用工具（Startup Security Utility）”中需先选中目标启动盘（如Macintosh HD），再在完整安全性（Full Security）与降低安全性（Reduced Security，允许加载旧版用户核准内核扩展Kext）之间切换。由于默认Full Security彻底禁止任何第三方内核扩展加载，黑产盗版外设驱动、破解软件与部分高阶监控工具专门编写图文指引，诱骗用户关机长按电源键进入启动选项并手动勾选“降低安全性”与“允许用户管理来自被认可开发者的内核扩展”。

## 2. 端侧交互行为链（4 阶段）
1. 伪装为专业音频/显卡加速驱动、盗版破解插件或底层监控工具的恶意安装包需要加载未受现代完整模式信任的内核扩展或未签名底层组件 → 2. 在Apple Silicon Mac默认Full Security策略下加载直接失败，安装器随即弹出图文步骤卡，诱导用户关机长按电源键进入recoveryOS打开Startup Security Utility → 3. 受害者按指引输入管理员密码并将启动盘策略降级为Reduced Security（降低安全性）勾选允许内核扩展，重启后恶意底层组件即获放行 → 4. 端侧防线与3B Agent应对任何软件安装向导诱导进入recoveryOS修改Startup Security Utility安全策略的行为触发最高级别社工阻断

## 3. 权威披露核心信号与界面诱骗机制
> Apple Silicon Mac通过Startup Security Utility为每个macOS实例强制完整启动安全策略，任何安装向导诱导进入recoveryOS降级为“降低安全性”均为极高危信号。

## 4. 3B Agent 端侧防御与检测要点
端侧3B Agent与HSDR应将引导进入recoveryOS操作Startup Security Utility降级安全策略的话术/图文列为红色高危拦截项，并持续校验本机启动安全策略是否发生异常降级。

## 5. 权威一手信源
- [Startup Disk security policy control for a Mac with Apple silicon - Apple Support](https://support.apple.com/guide/security-pdf/startup-disk-security-policy-control-sec7d92dc49f/web)
