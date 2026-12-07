---
title: "[事件] Apple官方Finder（com.apple.finder）描述文件规范揭示支持手动安装的.mobileconfig禁用前往文件夹与隐藏外置卷阻挠用户排查"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-141B"
ui_self_check: "Apple官方com.apple.finder描述文件支持macOS手动安装（Allow manual install: macOS），可设置ProhibitGoToFolder=true、ProhibitEject=true与ShowRemovableMediaOnDesktop=false，在恶意描述文件场景下可阻挠受害者进入隐藏路径排查或弹出恶意挂载卷。"
---

# [事件] Apple官方Finder（com.apple.finder）描述文件规范揭示支持手动安装的.mobileconfig禁用前往文件夹与隐藏外置卷阻挠用户排查

## 0. §四.4 界面诱骗一句话自检
> Apple官方com.apple.finder描述文件支持macOS手动安装（Allow manual install: macOS），可设置ProhibitGoToFolder=true、ProhibitEject=true与ShowRemovableMediaOnDesktop=false，在恶意描述文件场景下可阻挠受害者进入隐藏路径排查或弹出恶意挂载卷。

## 1. 事件摘要与核心载体
Apple Developer官方设备管理规范《Finder》（PayloadType: com.apple.finder）明确该配置描述文件同时支持设备通道、用户通道及macOS本地手动安装（Allow manual install: macOS），并开放一系列直接控制桌面与文件浏览体验的高权布尔键——包括ProhibitGoToFolder（禁止使用“前往文件夹”跳转~/Library等隐藏目录）、ProhibitEject（禁止弹出挂载卷）、ShowRemovableMediaOnDesktop=false（在桌面隐藏可移动媒体与挂载镜像）及WarnOnEmptyTrash=false。若被恶意.mobileconfig组合利用，可显著增加普通受害者自行定位~/Library/LaunchAgents隐藏木马或卸载恶意挂载DMG的排查阻力。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者将com.apple.finder策略载荷（配置ProhibitGoToFolder=true与ProhibitEject=true）混入伪装系统优化或安全证书的.mobileconfig → 2. 诱导macOS用户双击并在系统设置手动安装该描述文件 → 3. 受害者事后察觉异常试图在Finder中按Shift+Cmd+G前往~/Library排查木马或右键弹出异常挂载卷时被系统策略拦截 → 4. 延缓用户自助清除恶意载荷与持久化组件的时间窗口

## 3. 权威披露核心信号与界面诱骗机制
> Apple官方Finder描述文件规范支持macOS手动安装并可启用ProhibitGoToFolder与ProhibitEject，在恶意.mobileconfig场景下可直接阻挠用户排查隐藏木马目录。

## 4. 3B Agent 端侧防御与检测要点
端侧SG在扫描外部下载的.mobileconfig时应对包含com.apple.finder且开启ProhibitGoToFolder、ProhibitEject等限制自查键值的描述文件触发异常告警。

## 5. 权威一手信源
- [Finder (com.apple.finder) | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/finder)
