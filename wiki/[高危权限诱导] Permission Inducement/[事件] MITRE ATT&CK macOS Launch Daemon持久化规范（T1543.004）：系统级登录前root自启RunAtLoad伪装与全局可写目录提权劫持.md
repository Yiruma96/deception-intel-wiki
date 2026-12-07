# [事件] MITRE ATT&CK macOS Launch Daemon持久化规范（T1543.004）：系统级登录前root自启RunAtLoad伪装与全局可写目录提权劫持

- **追踪批次**：`Hop-165B`
- **涉及地区**：全球
- **披露/更新时间**：2025-10
- **§0 准入自检**：MITRE ATT&CK企业子技术规范T1543.004（Create or Modify System Process: Launch Daemon）系统阐明macOS `/Library/LaunchDaemons/`在用户登录前即以root身份静默运行（RunAtLoad=true）的提权持久化机制，直指假安装器借M4管理员密码框得手后植入系统级伪装守护进程的终极落脚点。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Create or Modify System Process: Launch Daemon (T1543.004)》技术规范：相比仅作用于单用户的LaunchAgent，位于`/Library/LaunchDaemons/`的Launch Daemon在macOS开机初始化阶段、**任意用户登录之前**即由`launchd`以**root管理员权限**无交互自动启动（配置`RunAtLoad: true`与`Program`路径）。恶意软件（如AMOS、SHAMOS、XCSSET等）往往先借假DMG安装器或`osascript`假密码框骗取管理员密码（M2/M4），随后向`/Library/LaunchDaemons/`写入伪装为Apple系统组件（如`com.finder.helper.plist`）的plist文件实现全机root持久驻留；此外，若第三方包管理器导致`/usr/local/bin`等目录变为全局可写，攻击者亦可借篡改既有Launch Daemon引用的可执行文件直接提权。

## 2. 端侧四阶段交互链

1. 受害者运行假DMG/PKG安装器或受ClickFix诱导在假系统密码框中输入管理员密码（M2/M4） → 2. 恶意脚本利用拿获的管理员权限向`/Library/LaunchDaemons/`写入伪装为系统帮助服务的`.plist`配置（设`RunAtLoad`为`true`） → 3. 下次设备开机尚未进入桌面登录前，`launchd`即自动以root权限静默拉起恶意守护进程 → 4. 恶意root后门长期驻留底层，持续为攻击者提供全机最高权限通道并抵抗普通用户清理

## 3. 核心要点提炼

> 假安装器与M4假密码框骗取管理员口令后的头号高危落点即向`/Library/LaunchDaemons/`植入伪装系统名的root级`RunAtLoad`守护进程。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧HSDR应在Endpoint Security中对任何非Apple官方安装进程向`/Library/LaunchDaemons/`写入或修改`.plist`（尤其是冒用`com.apple.*`/`com.finder.*`名称或指向临时/隐藏路径的二进制）触发实时AUTH拦截；定期审计`/usr/local/bin`等目录写权限杜绝既有守护进程被劫持。

## 5. 一手验证来源

- [Create or Modify System Process: Launch Daemon, Sub-technique T1543.004 - MITRE ATT&CK](https://attack.mitre.org/techniques/T1543/004/)
