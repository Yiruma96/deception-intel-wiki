# [事件] MITRE ATT&CK Emond 事件守护进程滥用规范（T1546.014 v1.1，2026-11 更新）：macOS 管理员至 Root 隐蔽提权驻留链

- **追踪批次**：`Hop-167B`
- **涉及地区**：全球（MITRE ATT&CK Enterprise macOS 规范）
- **披露/更新时间**：2026-11-03
- **§0 准入自检**：满足 §0 准入要求：聚焦 macOS 诱骗获取管理员权限（如假安装器/密码框）后，滥用系统原生事件监控守护进程 `/sbin/emond`、`/etc/emond.d/rules/` 与 `/private/var/db/emondClients` 实现隐蔽 root 驻留的完整链条。

## 1. 机制与诱骗面综述

MITRE ATT&CK Enterprise `T1546.014`（Event Triggered Execution: Emond，v1.1，2026-11-03 更新）记录了 macOS 环境下滥用系统事件监控守护进程（Event Monitor Daemon，`/sbin/emond`）实现隐蔽持久化与权限提升的机制。攻击者在通过假安装器或假系统密码框诱骗获取管理员权限后，向 `/etc/emond.d/rules/` 写入自定义规则属性列表并在 `/private/var/db/emondClients` 放置触发标记，从而借由 `com.apple.emond.plist` 在系统启动或用户认证事件发生时以 root 身份自动触发恶意指令。

## 2. 端侧四阶段交互链

1. 阶段 1（管理员权限诱骗）：通过伪造软件安装向导、系统更新弹窗或恶意 `.pkg` 诱导用户输入管理员密码，突破标准用户权限边界。
2. 阶段 2（冷门规则目录落盘）：避开安全产品重点盯防的常规登录项与 `LaunchAgents` 目录，转而向 `/etc/emond.d/rules/` 写入伪装的系统事件规则文件。
3. 阶段 3（守护进程激活条件满足）：在 `/private/var/db/emondClients` 中创建队列标记文件，使系统原生的 `com.apple.emond.plist` 满足非空启动条件。
4. 阶段 4（事件驱动 Root 驻留）：当系统重启或发生用户登录认证等事件时，`/sbin/emond` 自动解析恶意规则并以 root 权限静默拉起后门载荷。

## 3. 核心要点提炼

- 绕过传统持久化检查点：相比常规 `LaunchDaemons`，`emond` 规则路径在不少传统终端排查清单中处于盲区，隐蔽性强。
- 依托原生签名进程触发：载荷由系统自带的 `/sbin/emond` 解析触发，降低了陌生二进制直接常驻内存的告警概率。
- 前置仍高度依赖权限诱导：写入 `/etc/emond.d/rules/` 与 `/private/var/db/emondClients` 需要管理员权限，因此在真实攻防中与 M2/M4 诱骗高度绑定。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：将 `/etc/emond.d/rules/` 与 `/private/var/db/emondClients` 纳入高敏持久化监控目录，对非系统更新进程写入规则文件或 `/sbin/emond` 异常派生 shell 子进程实时拦截。
- **HSDR（高敏权限动态收敛）**：在 macOS 端点基线审计中定期核查异常事件规则与系统守护进程触发条件，阻断未签名或来源不明的规则生效。
- **page-tagger**：在诱骗前置阶段拦截伪造 macOS 系统更新或驱动修复的安装器与密码索取界面，阻止攻击者获取初始管理员凭据。
- **3B Agent**：结合前置安装器/密码弹窗风险与后端冷门持久化目录变更，生成端到端提权驻留证据链并辅助自动清理。

## 5. 一手验证来源

- [Event Triggered Execution: Emond, Sub-technique T1546.014 - Enterprise | MITRE ATT&CK](https://attack.mitre.org/techniques/T1546/014/)
