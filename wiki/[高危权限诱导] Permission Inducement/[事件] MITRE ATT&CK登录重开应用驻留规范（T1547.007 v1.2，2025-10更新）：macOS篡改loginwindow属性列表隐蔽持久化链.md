# [事件] MITRE ATT&CK 登录重开应用驻留规范（`T1547.007` v1.2，2025-10 更新）：macOS 篡改 `loginwindow` 属性列表隐蔽持久化链

- **追踪批次**：`Hop-168B`
- **涉及地区**：全球（MITRE ATT&CK Enterprise macOS 规范）
- **披露/更新时间**：2025-10-24
- **§0 准入自检**：满足 §0 准入要求：聚焦 macOS 图形界面注销/重启时“再次登录时重新打开窗口”选项所对应的 `~/Library/Preferences/ByHost/com.apple.loginwindow.[UUID].plist` 持久化机制，无需触发后台项目新增提示即可实现重启驻留。

## 1. 机制与诱骗面综述

MITRE ATT&CK Enterprise `T1547.007`（Boot or Logon Autostart Execution: Re-opened Applications，v1.2，2025-10-24 更新）刻画了 macOS 特有的登录重开应用持久化技术。当用户通过 macOS 图形界面注销或重启时，系统默认勾选“再次登录时重新打开窗口（Reopen windows when logging back in）”，并将当前打开的应用写入 `~/Library/Preferences/ByHost/com.apple.loginwindow.[UUID].plist`。恶意软件在通过假 DMG 或 ClickFix 获初始执行后，可直接向该用户态 plist 注入恶意应用路径，实现无需管理员权限且绕过常规登录项通知的静默重启自启。

## 2. 端侧四阶段交互链

1. 阶段 1（用户态诱骗落盘）：受害者在伪造软件下载、假文档或 ClickFix 引导下首次执行恶意程序，载荷以普通用户权限将持久化副本隐藏于用户目录。
2. 阶段 2（定位并修改重开列表）：载荷定位 `~/Library/Preferences/ByHost/` 下对应设备 UUID 的 `com.apple.loginwindow.[UUID].plist`，将自身伪装应用路径写入待重开列表。
3. 阶段 3（借用户日常重启触发）：由于多数 macOS 用户在重启或注销时保持勾选“重新打开窗口”，系统在下次登录时自动由 `loginwindow` 拉起列表中的恶意应用。
4. 阶段 4（低噪长期驻留）：该方式不依赖系统级 `/Library/LaunchDaemons/`，也不易触发新登录项的显眼系统弹窗，从而长期隐蔽运行。

## 3. 核心要点提炼

- 零提权即可落盘：目标 plist 位于当前用户主目录 `~/Library/Preferences/ByHost/` 下，普通用户权限即可直接修改。
- 绕过常规登录项排查：安全管理员与普通用户通常只检查“系统设置 -> 登录项”与 `LaunchAgents`，容易忽略 `loginwindow` 重开状态文件。
- 天然契合用户习惯：macOS 图形界面重启对话框默认勾选“重新打开窗口”，为该机制提供了极高的触发可靠性。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：将 `~/Library/Preferences/ByHost/com.apple.loginwindow.*.plist` 纳入文件完整性与异常写入监控，拦截非系统进程向其中注入隐藏路径或未签名应用。
- **HSDR（高敏权限动态收敛）**：在登录自启审计基线中同时覆盖 `loginwindow` 重开清单，发现指向 `/tmp`、隐藏目录或未公证二进制的条目时自动清理并告警。
- **page-tagger**：在前置入口拦截假冒 macOS 常用工具安装包与 ClickFix 诱骗页，防止初始用户态载荷落盘。
- **3B Agent**：关联首次下载执行事件与 `ByHost` 偏好文件被非系统进程改写的时序关系，精准判定隐蔽持久化企图。

## 5. 一手验证来源

- [Boot or Logon Autostart Execution: Re-opened Applications, Sub-technique T1547.007 - Enterprise | MITRE ATT&CK](https://attack.mitre.org/techniques/T1547/007/)
