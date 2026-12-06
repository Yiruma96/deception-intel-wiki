---
title: "[事件] Choziosi与Spigot借伪装转换工具磁盘映像向导强制挂载浏览器扩展并阻断打开卸载页案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-05"
hop: "Hop-86B"
ui_self_check: "受害者扫描二维码或点广告下载格式转换工具磁盘映像双击Install图标后，浏览器被带参数强制重启修改搜索主页且试图打开扩展管理页时被自动跳离。"
---

# [事件] Choziosi与Spigot借伪装转换工具磁盘映像向导强制挂载浏览器扩展并阻断打开卸载页案

## 0. §四.4 界面诱骗一句话自检
> 受害者扫描二维码或点广告下载格式转换工具磁盘映像双击Install图标后，浏览器被带参数强制重启修改搜索主页且试图打开扩展管理页时被自动跳离。

## 1. 事件摘要与核心载体
Choziosi Loader（ChromeLoader）与Spigot通过二维码与恶意广告伪装免费文档转换与影音资源磁盘映像，诱导macOS用户在挂载窗口双击Install图标运行内置脚本；脚本拉取恶意扩展并通过命令行--load-extension参数强制重启接管Chrome或弹出Safari扩展信任弹窗，同时写入LaunchAgents并在用户访问chrome://extensions卸载页时强制重定向阻止清除。

## 2. 端侧交互行为链（4 阶段）
1. 恶意广告与二维码将检索免费资源或格式转换的用户引流下载伪装苹果磁盘映像 → 2. 挂载虚拟卷展示伪装安装图标诱导用户双击运行底层Shell与AppleScript加载脚本 → 3. 强制带扩展加载参数重启Chrome或诱导点击Safari扩展信任框完成持久化驻留 → 4. 劫持全部搜索流量并在检测到用户打开浏览器扩展设置页试图卸载时立即强制跳转关闭

## 3. 权威披露原话与界面诱骗信号
> ChromeLoader, also known as Choziosi Loader, takes the form of a malicious Chrome extension distributed via DMG files that hijacks the user's search engine queries and prevents users from accessing the extensions page to remove it.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR拦截从挂载磁盘映像启动Shell脚本杀停浏览器并附加--load-extension命令行参数重拉起浏览器的劫持链。

## 5. 权威一手信源
- [ChromeLoader: a pushy malvertiser](https://redcanary.com/blog/threat-detection/chromeloader/)
- [Adware.Spigot Malwarebytes Threat Analysis](https://www.malwarebytes.com/blog/detections/adware-spigot)
