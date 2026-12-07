# [事件] MITRE ATT&CK浏览器凭据窃取规范（T1555.003 v1.2，2026-09更新）：macOS窃密木马收割Chrome、Safari与Firefox登录库与会话撞库链

- **追踪批次**：`Hop-166B`
- **涉及地区**：全球
- **披露/更新时间**：2026-09
- **§0 准入自检**：MITRE ATT&CK 2026-09-11更新企业子技术规范T1555.003 v1.2（Credentials from Password Stores: Credentials from Web Browsers）梳理攻击者通过读取Chrome、Firefox与Safari加密登录数据库及进程内存批量提取明文网站密码并实施跨系统凭证撞库的机理，直接解释macOS窃密木马连环骗取M4假密码框与M1 FDA权限的终极变现目标。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Credentials from Password Stores: Credentials from Web Browsers (T1555.003, v1.2)》（2026年9月11日更新）：现代桌面用户将绝大多数网银、云控制台、企业SSO与加密交易所密码及会话Cookie保存于Chrome、Firefox与Safari本地凭据库中。在macOS平台上，Chrome/Edge加密密钥托管于Login Keychain（需用户主口令解锁），而Safari容器与Firefox配置目录则受TCC隐私目录与沙盒保护（macOS 26+进一步对Safari容器实施硬隔离）。因此AMOS、ClickLock、Odyssey、SHAMOS、XCSSET等macOS窃密木马必然先借M3 ClickFix/假DMG落地，再借M4假系统密码框套取开机密码或借M1诱导FDA全盘权限，随后批量导出并离线解密浏览器`Login Data`与Cookie，进而利用凭证复用撞击企业云与高权限管理账户。

## 2. 端侧四阶段交互链

1. macOS窃密木马通过假DMG或ClickFix终端粘贴落地，锁定本机Chrome、Firefox、Brave与Safari的用户配置目录 → 2. 为解开托管于Login Keychain的浏览器加密主密钥并绕过目录拦截，木马先弹出M4假系统密码框套取明文开机密码（或诱导开启M1完全磁盘访问） → 3. 拿获密码或权限后，恶意程序批量拷贝各浏览器`Login Data`、Cookie与钱包扩展数据，并尝试扫描浏览器进程内存 → 4. 打包回传离线解密后，攻击者将窃得的明文凭据与有效会话Cookie直接用于企业账号接管与跨平台撞库

## 3. 核心要点提炼

> 浏览器加密登录库与会话Cookie（`T1555.003`）是驱动macOS M1/M3/M4全链路权限诱骗的最核心高价值标的，必须与钥匙串一并纳入Endpoint Security文件访问红线保护。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧HSDR应在Endpoint Security中对非浏览器本尊进程读取Chrome/Edge/Firefox `Login Data`、`Cookies`、`logins.json`及Safari容器目录的行为直接执行AUTH拒绝并告警；企业与个人应启用独立硬件Passkey与受管密码管理器降低浏览器本地明文暴露面。

## 5. 一手验证来源

- [Credentials from Password Stores: Credentials from Web Browsers, Sub-technique T1555.003 - MITRE ATT&CK](https://attack.mitre.org/techniques/T1555/003/)
