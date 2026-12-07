# [事件] MITRE ATT&CK安装恶意根证书规范（T1553.004）：macOS系统信任库植入自签CA证书消音HTTPS告警的M5描述文件与提权劫持链

- **追踪批次**：`Hop-164B`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：MITRE ATT&CK企业子技术规范T1553.004（Subvert Trust Controls: Install Root Certificate）详述攻击者通过命令行向macOS系统钥匙串植入恶意受信任根CA证书（或借M5配置描述文件诱导安装），彻底消音浏览器对中间人代理与钓鱼站的HTTPS证书警告，构成M4/M5流量劫持的核心信任破坏环。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Subvert Trust Controls: Install Root Certificate (T1553.004)》技术规范：现代浏览器与操作系统高度依赖根证书颁发机构（CA）验证HTTPS服务端身份。攻击者在macOS上既可通过提权后执行`security add-trusted-cert`将自签恶意根证书写入System Keychain，也可通过M5配置描述文件（`.mobileconfig`内嵌`com.apple.security.root`载荷）以“企业Wi-Fi认证/加速代理安全证书”话术诱导受害者在系统设置中手动信任安装；一旦恶意根CA进入系统信任库，受害者连接攻击者控制的中间人代理或仿冒金融域名时，Safari/Chrome将显示绿色安全锁而不再弹出任何TLS告警。

## 2. 端侧四阶段交互链

1. 攻击者通过假代理/假企业Wi-Fi描述文件（M5）或假安装器提权弹窗（M4）获取系统信任库写入授权 → 2. 恶意脚本执行`security add-trusted-cert`向System Keychain植入自签根CA，或引导受害者在“描述文件/钥匙串访问”中手动勾选“始终信任” → 3. 配合本地代理或恶意VPN规则将银行、云服务与企业SSO流量牵引至攻击者中间人网关 → 4. 由于恶意根CA已被系统信任，浏览器对伪造站点证书完全静默放行，明文账密与会话Cookie遭全程解密截获

## 3. 核心要点提炼

> 植入恶意根CA证书（`T1553.004`）是从密码学底层瓦解HTTPS信任并让M5代理/VPN劫持完全静默化的关键一步。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧HSDR应在Endpoint Security中强监控`security add-trusted-cert`命令与System Keychain信任设置变更事件；SG与3B Agent应对任何非企业官方MDM下发的`.mobileconfig`中包含根CA证书载荷的安装流程触发最高级别红色阻断警示。

## 5. 一手验证来源

- [Subvert Trust Controls: Install Root Certificate, Sub-technique T1553.004 - MITRE ATT&CK](https://attack.mitre.org/techniques/T1553/004/)
