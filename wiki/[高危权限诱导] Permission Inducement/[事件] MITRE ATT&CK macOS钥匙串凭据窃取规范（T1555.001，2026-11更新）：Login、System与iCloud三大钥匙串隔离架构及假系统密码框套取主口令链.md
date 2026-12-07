# [事件] MITRE ATT&CK macOS钥匙串凭据窃取规范（T1555.001，2026-11更新）：Login、System与iCloud三大钥匙串隔离架构及假系统密码框套取主口令链

- **追踪批次**：`Hop-163B`
- **涉及地区**：全球
- **披露/更新时间**：2026-11
- **§0 准入自检**：MITRE ATT&CK 2026-11-03更新企业技术规范T1555.001（Credentials from Password Stores: Keychain）明确Login Keychain、System Keychain与Local Items（iCloud）Keychain三大凭据库分层存储架构，揭示macOS窃密木马必以M4假系统密码框套取用户登录口令以解锁并转储整库密码、私钥、证书与支付信息的底层逻辑。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Credentials from Password Stores: Keychain (T1555.001)》（2026年11月3日更新）：macOS钥匙串服务统一存储账号、密码、私钥、证书、支付数据与安全备忘录，并划分为三类——**Login Keychain**（默认用户登录钥匙串，保存个人密码与应用凭据）、**System Keychain**（操作系统与多用户共享项）及**Local Items (iCloud) Keychain**（跨Apple设备同步的高价值凭据）。由于Login Keychain默认绑定用户登录口令加密保护且直接通过`security`命令行访问受ACL弹窗限制，AMOS、ClickLock、Odyssey、Cuckoo等在野macOS窃密木马无一例外均将“借`osascript`或自绘假系统密码框套取明文登录密码（M4）”作为前置关键步骤，拿获主口令后即可离线或在线批量解密导出现存全套钥匙串凭据。

## 2. 端侧四阶段交互链

1. macOS窃密木马借假DMG或ClickFix落地后，锁定`~/Library/Keychains/login.keychain-db`等高价值目标文件 → 2. 为避免触发系统原生钥匙串访问授权弹窗并解开加密保护，木马先弹出高仿系统密码框（`osascript`或自绘AppKit窗）诱骗用户输入登录密码 → 3. 拿到经`dscl`验证通过的明文开机密码后，恶意载荷立即打包`login.keychain-db`或调用钥匙串转储逻辑批量提取密码、私钥与安全备忘录 → 4. 完整钥匙串数据与主口令被同步回传C2，波及受害者名下所有关联网站、企业云与跨端iCloud生态账户

## 3. 核心要点提炼

> Login/System/iCloud三大钥匙串承载了macOS全部核心凭据资产，正是这一高价值目标驱动了几乎所有macOS窃密木马都将M4假系统密码框作为标准标配。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧HSDR应在Endpoint Security中严密保护`~/Library/Keychains/`与`/Library/Keychains/`目录，阻断非白名单进程读取`login.keychain-db`或调用`security dump-keychain`/`find-generic-password`，并将“假密码框弹窗 → 读取钥匙串db”列为最高级M4窃密熔断链。

## 5. 一手验证来源

- [Credentials from Password Stores: Keychain, Sub-technique T1555.001 - MITRE ATT&CK](https://attack.mitre.org/techniques/T1555/001/)
