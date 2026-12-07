# [事件] MITRE ATT&CK macOS Launch Agent持久化规范（T1543.001，2026-10更新）：Cuckoo Stealer、Dok与CrossRAT借登录代理实现重启驻留与流量重定向

- **追踪批次**：`Hop-163B`
- **涉及地区**：全球
- **披露/更新时间**：2026-10
- **§0 准入自检**：MITRE ATT&CK 2026-10-22更新企业技术规范T1543.001（Launch Agent）系统总结Cuckoo Stealer、Dok、Dacls与CrossRAT等macOS恶意软件在假安装器/提权诱骗得手后，通过写入LaunchAgent实现跨重启持久化及全机流量重定向（如Dok安装双LaunchAgent劫持网络）的攻击模式（M2+M3）。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Create or Modify System Process: Launch Agent (T1543.001)》（2026年10月22日更新）：写入用户级（`~/Library/LaunchAgents`）或系统级（`/Library/LaunchAgents`）属性列表（`.plist`）是macOS恶意软件（涵盖Cuckoo Stealer、Dok、Dacls、CrossRAT及最新AMOS/MiniRAT变种）在骗过Gatekeeper或诱骗输入管理员密码后最核心的持久化落脚点。例如Cuckoo Stealer通过注册LaunchAgent周期性重复执行窃密载荷，Dok则通过安装两个协同LaunchAgent强行重定向整机网络流量以实施中间人钓鱼。在macOS 13+引入BTM登录项通知后，攻击者进一步在假安装器界面叠加“请勿在登录项中关闭后台进程”的社工话术维持驻留。

## 2. 端侧四阶段交互链

1. 受害者运行假DMG/PKG安装器或执行ClickFix终端脚本，恶意载荷绕过Gatekeeper落地 → 2. 恶意程序在`~/Library/LaunchAgents`或`/Library/LaunchAgents`中写入伪装为Apple系统服务或常见办公组件的`.plist`文件 → 3. 面对macOS BTM弹出的“已添加后台项目”通知，假安装器用前景话术诱导用户忽略或保持开启 → 4. 每次用户登录或系统重启时，`launchd`自动拉起恶意窃密程序或流量重定向代理持续运作

## 3. 核心要点提炼

> LaunchAgent持久化（`T1543.001`）是macOS假安装器与窃密木马从一次性执行升级为长期驻留与流量劫持的核心枢纽，也是Endpoint Security BTM监控的必守关口。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧HSDR应订阅`ES_EVENT_TYPE_NOTIFY_BTM_LAUNCH_ITEM_ADD`与文件系统监控，对向`LaunchAgents`目录写入指向`/tmp`、`/Users/Shared`、隐藏目录或未公证/临时签名二进制的`.plist`（尤其是冒用`com.apple.*`前缀者）立即阻断并清除。

## 5. 一手验证来源

- [Create or Modify System Process: Launch Agent, Sub-technique T1543.001 - MITRE ATT&CK](https://attack.mitre.org/techniques/T1543/001/)
