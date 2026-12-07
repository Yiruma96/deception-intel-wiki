# [事件] MITRE ATT&CK Sudo 缓存滥用提权规范（T1548.003）：macOS 伪造密码弹窗后静默延续管理员权限链

- **追踪批次**：`Hop-167B`
- **涉及地区**：全球（MITRE ATT&CK Enterprise macOS 规范）
- **披露/更新时间**：2025-10-24
- **§0 准入自检**：满足 §0 准入要求：聚焦 macOS 伪造系统密码弹窗（M4）或 ClickFix 终端粘贴诱骗拿到首次管理员凭据后，滥用 `sudo` 缓存时间戳（`/var/db/sudo`、`timestamp_timeout`）或 `/etc/sudoers` 实现免密静默提权的行为链。

## 1. 机制与诱骗面综述

MITRE ATT&CK Enterprise `T1548.003`（Abuse Elevation Control Mechanism: Sudo and Sudo Caching）详细刻画了攻击者在 macOS/Linux 上利用 `sudo` 鉴权缓存机制（如 `/var/db/sudo` 下的时间戳窗口 `timestamp_timeout`、`tty_tickets` 配置）以及修改 `/etc/sudoers`（如写入 `NOPASSWD` 规则）来绕过重复密码验证的提权链。在 macOS 窃密与持久化木马中，该技术紧接于假系统密码框诱骗或终端命令粘贴之后，将“单次用户输入密码”放大为“持续静默 root 权限”。

## 2. 端侧四阶段交互链

1. 阶段 1（首次密码诱骗）：通过高仿系统更新弹窗、假 DMG 安装提示或 ClickFix 终端修复指令，诱导用户在终端或对话框中输入本机管理员密码。
2. 阶段 2（首次提权与缓存建立）：恶意脚本校验密码有效性并触发 `sudo` 提权，在默认缓存窗口期内建立有效时间戳，或借机探查当前终端会话是否已存在未过期的 `sudo` 缓存。
3. 阶段 3（静默延续与免密固化）：在用户以为仅完成一次常规授权的窗口内，静默连续执行多项高危特权操作，部分变种进一步篡改 `/etc/sudoers` 策略以消除后续密码提示。
4. 阶段 4（全链路权限收割）：在不再弹出任何系统密码框的前提下，完成系统级守护进程植入、证书安装或高敏配置修改。

## 3. 核心要点提炼

- 单次诱骗的杠杆效应：用户往往仅感知到一次“安装/修复输入密码”，却未意识到缓存窗口或被改写的 `sudoers` 策略已让攻击者获得持续静默特权。
- 开发者与运维人群高危：习惯频繁在终端使用 `sudo` 的 macOS 用户更容易存在活跃缓存窗口，增大被同会话或跨终端脚本搭便车的风险。
- 与 M4 假弹窗无缝衔接：先用 `osascript` 或自绘对话框套取密码，再用 `sudo` 静默执行特权动作已成为 AMOS/SHAMOS 等木马的标配模式。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：实时监控 `/etc/sudoers` 与 `/etc/sudoers.d/` 的非预期修改，关联“伪造密码弹窗/剪贴板粘贴命令 + 短时内高频 `sudo` 特权子进程链”。
- **HSDR（高敏权限动态收敛）**：建议在受管 macOS 终端缩短或归零 `timestamp_timeout` 并保持 `tty_tickets` 隔离，降低特权缓存被跨进程搭便车的暴露面。
- **page-tagger**：识别网页端 ClickFix“复制命令到终端运行并输入开机密码”类诱导卡片及仿冒系统密码弹窗界面。
- **3B Agent**：结合终端执行源、父进程信誉与 `sudo` 提权后的敏感路径写入序列，快速甄别“一次诱骗触发的多阶段静默提权”攻击。

## 5. 一手验证来源

- [Abuse Elevation Control Mechanism: Sudo and Sudo Caching, Sub-technique T1548.003 - Enterprise | MITRE ATT&CK](https://attack.mitre.org/techniques/T1548/003/)
