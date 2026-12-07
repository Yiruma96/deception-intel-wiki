# [事件] MITRE ATT&CK代码签名策略篡改规范（T1553.006 v2.0，2026-05更新）：macOS诱导进入恢复模式执行csrutil disable瓦解SIP签名防线

- **追踪批次**：`Hop-166B`
- **涉及地区**：全球
- **披露/更新时间**：2026-05
- **§0 准入自检**：MITRE ATT&CK 2026-05-12更新企业子技术规范T1553.006 v2.0（Subvert Trust Controls: Code Signing Policy Modification）将macOS重启进恢复模式执行csrutil disable关闭SIP确立为瓦解系统代码签名强制策略的最高危防御破坏手法，直接对应盗版破解包与假驱动诱导关闭SIP的M3红线。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Subvert Trust Controls: Code Signing Policy Modification (T1553.006, v2.0)》（2026年5月12日更新）：macOS默认启用System Integrity Protection（SIP）强制守护系统分区、受保护进程与TCC防线。由于Apple在恢复模式下向开发者保留了临时执行`csrutil disable`的调试入口，攻击者在分发未签名/未公证的假驱动、假破解软件或深度系统美化插件时，常通过详尽图文教程诱导普通macOS用户重启进入Recovery恢复模式并亲手执行`csrutil disable`。一旦SIP被关停，不仅系统代码签名强制校验失效，底层TCC防线亦同步崩塌，使后续恶意载荷得以免弹窗写入系统目录与肆意篡改隐私授权库。

## 2. 端侧四阶段交互链

1. 攻击者通过破解资源站或假硬件驱动页向macOS用户分发未签名恶意安装包，并附带“必看安装前置步骤”图文手册 → 2. 手册谎称“因macOS新版本权限限制，必须重启进入恢复模式打开终端输入`csrutil disable`才能激活插件/驱动” → 3. 受害者照做重启并关闭SIP后，macOS核心代码签名强制策略与TCC底层保护同时失效 → 4. 恶意安装包随即免受SIP阻拦植入系统级持久化守护进程并任意读取受保护用户数据

## 3. 核心要点提炼

> 诱导终端用户在恢复模式执行`csrutil disable`（`T1553.006`）等同彻底拆除macOS最高级别签名与TCC护城河，是M3类教程诱骗的绝对零容忍红线。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧HSDR应在每次启动与定期巡检中校验SIP状态（`csrutil status`），一旦发现个人/企业非开发测试终端处于SIP关闭态立即发出最高级别红牌修复指引；page-tagger与3B Agent需对任何网页、DMG说明文档或聊天指引中出现`csrutil disable`直接强阻断。

## 5. 一手验证来源

- [Subvert Trust Controls: Code Signing Policy Modification, Sub-technique T1553.006 - MITRE ATT&CK](https://attack.mitre.org/techniques/T1553/006/)
