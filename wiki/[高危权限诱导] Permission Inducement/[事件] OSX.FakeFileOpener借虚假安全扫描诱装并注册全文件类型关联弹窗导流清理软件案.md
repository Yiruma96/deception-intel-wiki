---
title: "[事件] OSX.FakeFileOpener借虚假安全扫描诱装并注册全文件类型关联弹窗导流清理软件案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧美与全球"
date: "2016-08"
hop: "Hop-96B"
ui_self_check: "Mac用户被网页虚假安全告警诱骗安装捆绑包后，既无异常后台守护进程也无开机启动项，但每当双击任何少见格式文档时系统便弹出带“Search Web”按钮的Mac File Opener提示窗跳转恐吓式清理软件购买页。"
---

# [事件] OSX.FakeFileOpener借虚假安全扫描诱装并注册全文件类型关联弹窗导流清理软件案

## 0. §四.4 界面诱骗一句话自检
> Mac用户被网页虚假安全告警诱骗安装捆绑包后，既无异常后台守护进程也无开机启动项，但每当双击任何少见格式文档时系统便弹出带“Search Web”按钮的Mac File Opener提示窗跳转恐吓式清理软件购买页。

## 1. 事件摘要与核心载体
Malwarebytes（Thomas Reed）与Objective-See联合剖析PCVARK团伙在macOS上独辟蹊径的UI诱导与无守护进程持久化木马`OSX.FakeFileOpener`：攻击者通过虚假中毒恐吓网页诱导用户下载垃圾清理器时静默捆绑释放`Mac File Opener.app`；该应用故意不创建任何易被安全工具查杀的`LaunchAgents`或`LaunchDaemons`，而是在自身`Info.plist`中一次性抢注200余种文档扩展名的系统默认打开方式（LaunchServices Document Handler）——当用户日后双击打开任意非常规文件时，macOS系统自动拉起该应用弹出仿原生“找不到可用应用，点击Search Web搜索”对话框，点击即跳往恐吓网页推销Mac Space Reviver等流氓软件。

## 2. 端侧交互行为链（4 阶段）
1. 恐吓式网页弹出“Mac感染病毒需免费扫描”虚假警告，诱导用户下载运行捆绑式优化工具安装包 → 2. 静默在应用目录落地`Mac File Opener.app`，完全不写LaunchAgent以规避常规启动项检测，转而借`Info.plist`向LaunchServices抢注逾两百种文件类型处理器 → 3. 潜伏至用户日常双击未知或冷门后缀文件时由macOS原生文件关联机制自动唤醒，弹出带“Search Web”按钮的仿系统报错框 → 4. 诱导焦急打开文件的用户点击“Search Web”，浏览器直跳`macfileopener`恐吓站指称报错系木马所致并二次诱装付费流氓清理工具

## 3. 权威披露原话与界面诱骗信号
> Malwarebytes与Objective-See逆向分析指出，OSX.FakeFileOpener摒弃传统的LaunchAgent持久化，转而在Info.plist中将自身注册为海量文件类型的默认文档处理器，待用户打开对应文件时弹出仿系统报错窗诱导点击Search Web跳转恶意清理软件推广页。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG层审计新落地`.app`捆绑包`Info.plist`中的`CFBundleDocumentTypes`声明数量，凡单一非办公套件应用异常抢注上百种无关文件扩展名且内部仅包含跳外链弹窗逻辑者，直接阻止LaunchServices注册并告警。

## 5. 权威一手信源
- [PCVARK Plays Dirty: Mac File Opener Abuses Document Handlers for Scareware Popups - Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2016/08/pcvark-plays-dirty)
- [Mac Malware of 2016: OSX/FakeFileOpener LaunchServices Persistence & Fake Popup Analysis - Objective-See](https://objective-see.org/blog/blog_0x16.html)
