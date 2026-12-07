# [事件] Apple官方macOS App Sandbox文件访问与Security-Scoped Bookmarks规范：跨重启持久文件权传递与Full Disk Access（EPERM）边界

- **追踪批次**：`Hop-156B`
- **涉及地区**：全球
- **披露/更新时间**：2026-06
- **§0 准入自检**：Apple开发者官方文档《Accessing files from the macOS App Sandbox》详述安全作用域书签（Security-Scoped Bookmarks）可跨应用重启持久保留目录访问权并传递至LaunchAgent/XPC进程，同时明确越权访问沙盒外文件将触发EPERM（需Full Disk Access），揭示沙盒应用借选择家目录实现持久文档窃取的潜在诱导路径。

## 1. 机制与诱骗面综述

Apple Developer官方《Accessing files from the macOS App Sandbox》阐述了沙盒化macOS应用获取用户文件的官方通道：通过系统打开/保存面板获取用户选中文件或目录访问权，并可创建Security-Scoped Bookmark在应用退出重启后持久保留对该目录的读写权限，甚至可将书签传递给同组LaunchAgent或XPC后台进程持续访问；若试图直接访问未授权沙盒外文件则会收到NSPOSIXErrorDomain EPERM（错误码1）阻断，唯有引导用户授予Full Disk Access方可越过限制。在安全对抗中，部分伪装为“全盘查重/加密备份/AI本地知识库”的沙盒工具会诱导用户在打开面板中直接选中整个用户家目录（~）或Documents根目录，再借Security-Scoped Bookmark将其持久化至后台XPC服务长期静默扫描外传。

## 2. 端侧四阶段交互链

1. 即便通过Mac App Store审核的沙盒化灰产/窃密工具，虽受App Sandbox限制无法默认读取用户文档，却可合法拉起系统NSOpenPanel文件选择框 → 2. 应用以“一键扫描清理大文件/构建全局本地AI索引”话术，精准诱导用户在文件选择框中选中整个个人主目录（/Users/<name>）或Documents/Desktop根目录并点击“授予访问权限” → 3. 恶意应用随即创建Security-Scoped Bookmark并传递给后台XPC/LaunchAgent进程，在每次重启后持续静默遍历并外传敏感文档 → 4. 端侧防线需对沙盒应用诱导选择整个用户家目录（Home Directory）并持久化书签后触发大规模后台文件读取外传的行为实施异常告警

## 3. 核心要点提炼

> macOS沙盒应用可借Security-Scoped Bookmarks持久化用户选中的目录并传给LaunchAgent/XPC进程，须警惕灰产清理/AI工具诱导授权整个用户家目录实现持久窃密。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应监测沙盒应用在用户选择Home/Documents/Desktop根目录后，经后台XPC或LaunchAgent短时批量读取并加密外发多类文档的异常行为。

## 5. 一手验证来源

- [Accessing files from the macOS App Sandbox | Apple Developer Documentation](https://developer.apple.com/documentation/security/accessing-files-from-the-macos-app-sandbox)
