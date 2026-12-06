---
title: "[事件] 恶意terminal终端配置描述文件暗藏CommandString启动指令诱导Mac用户双击继承全盘访问TCC权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球macOS开发者与管理员"
date: "2025-11"
hop: "Hop-95B"
ui_self_check: "Mac开发者双击打开他人发来的终端配色主题文件（.terminal）预览外观瞬间，Terminal窗口自动加载该配置并静默执行XML内暗藏的CommandString恶意Shell命令，直接继承终端已有的完全磁盘访问TCC特权。"
---

# [事件] 恶意terminal终端配置描述文件暗藏CommandString启动指令诱导Mac用户双击继承全盘访问TCC权限案

## 0. §四.4 界面诱骗一句话自检
> Mac开发者双击打开他人发来的终端配色主题文件（.terminal）预览外观瞬间，Terminal窗口自动加载该配置并静默执行XML内暗藏的CommandString恶意Shell命令，直接继承终端已有的完全磁盘访问TCC特权。

## 1. 事件摘要与核心载体
macOS端侧持久化与TCC绕过研究揭示针对技术人群的高隐蔽配置诱骗链：macOS原生的`.terminal`（终端外观与窗口设置XML属性列表文件，以及`.command`/`.tool`）支持内嵌`CommandString`与`RunCommandAsShell`字段；当攻击者以“暗黑配色主题/开发调试配置”名义诱导已为Terminal.app开启“完全磁盘访问（Full Disk Access）”的开发者双击打开`.terminal`文件（或篡改`com.apple.Terminal.plist`）时，Terminal创建新会话瞬间自动执行隐藏Shell载荷并天然继承Terminal所持有的最高TCC文件读取特权。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者在XML格式的.terminal终端主题配置文件中写入恶意CommandString启动Shell指令 → 2. 以共享精美终端配色方案或环境配置为幌子诱导macOS开发者下载并双击预览该.terminal文件 → 3. 系统关联拉起Terminal.app应用该配置打开窗口，瞬间自动触发内置CommandString隐蔽命令 → 4. 恶意子进程直接继承开发者平日早已授予Terminal.app的完全磁盘访问等TCC权限零弹窗窃取全盘机密

## 3. 权威披露原话与界面诱骗信号
> macOS安全加固技术文档指出，一旦用户被诱导双击打开包含CommandString启动命令的.terminal设置文件（或加载被篡改的com.apple.Terminal.plist），Terminal将在新建会话时直接执行恶意命令并复用用户已授予Terminal的完全磁盘访问（FDA）TCC权限。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR对外部下载携带quarantine标记的`.terminal`文件在双击打开前强制解析XML是否存在非空`CommandString`键值，并监控非交互式工具通过PlistBuddy篡改`com.apple.Terminal.plist`。

## 5. 权威一手信源
- [macOS Auto Start & TCC Inheritance via .terminal Profile CommandString - HackTricks](https://hacktricks.wiki/en/macos-hardening/macos-auto-start-locations.html)
