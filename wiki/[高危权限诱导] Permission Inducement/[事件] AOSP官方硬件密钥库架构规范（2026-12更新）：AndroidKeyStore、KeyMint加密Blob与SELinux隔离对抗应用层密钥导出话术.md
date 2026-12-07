# [事件] AOSP官方硬件密钥库架构规范（2026-12更新）：AndroidKeyStore、KeyMint加密Blob与SELinux隔离对抗应用层密钥导出话术

- **追踪批次**：`Hop-159A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：AOSP官方文档Hardware-backed Keystore（2026-12-01更新）明确应用进程通过AndroidKeyStore经Binder调用keystore守护进程与底层TEE KeyMint/Keymaster，私钥材料始终以加密keyblob存放且受SELinux强制访问控制隔离，直接击穿假安全工具宣称“导出/修复系统密钥库需开启无障碍或全盘权限”的伪技术恐吓。

## 1. 机制与诱骗面综述

依据AOSP官方《Hardware-backed Keystore》规范（2026-12-01更新）：Android依托SoC内置的TEE安全环境，通过应用进程内的`AndroidKeyStore`接口、系统`keystore`守护进程（Binder IPC）与底层`KeyMint`（原`Keymaster`）构建硬件级密钥隔离体系。敏感密钥材料由`KeyMint`在TEE内生成并封装为加密`keyblob`，`keystore`守护进程本身亦无法解密明文密钥，且不同应用的密钥访问受到SELinux策略与UID域严格隔离。在野恐吓式安全App与假数字证书修复工具常编造“检测到系统硬件密钥库受损/银行数字证书即将泄露，请立即开启无障碍服务与所有文件访问权限执行密钥备份”的谎言，实则借机窃取用户相册、助记词与金融会话。

## 2. 端侧四阶段交互链

1. 恶意假安全中心或假网银证书助手启动后，渲染“系统硬件密钥库完整性异常，私钥面临泄露风险”的伪造诊断页 → 2. 页面引导用户点击“立即备份并修复系统密钥”，随即跳转系统设置诱导开启无障碍服务与`MANAGE_EXTERNAL_STORAGE`全盘文件权限 → 3. 受害者误信伪技术恐吓完成授权后，恶意App实际根本无法接触TEE内的`KeyMint`密钥，而是趁机全盘扫描钱包助记词截图、文档与网银界面 → 4. 恶意无障碍服务同步锁定防卸载界面并在后台回传窃取的隐私与金融资产

## 3. 核心要点提炼

> AOSP硬件密钥库将私钥严格封存于TEE `KeyMint`加密Blob与SELinux隔离域内，任何第三方App宣称需通过无障碍或全盘权限“修复/备份系统密钥库”均属100%伪技术诱权。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧page-tagger与3B Agent应将“系统密钥库受损/硬件密钥修复/证书防泄露备份”等伪底层话术与无障碍、全盘存储或设备管理器跳转直接绑定为高危拦截规则；HSDR需阻断此类伪诊断App在获取权限后遍历外部存储图片与钱包目录的窃密行为。

## 5. 一手验证来源

- [Hardware-backed Keystore | Security - Android Open Source Project](https://source.android.com/docs/security/features/keystore)
