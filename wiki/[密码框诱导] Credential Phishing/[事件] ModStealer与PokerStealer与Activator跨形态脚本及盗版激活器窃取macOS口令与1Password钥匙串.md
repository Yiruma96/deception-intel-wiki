---
title: "[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串"
category: 密码框诱导
tags: [密码框诱导, ModStealer, PokerStealer, Activator, DevilRobber, 1Password, macOS窃密]
created: 2026-12-06
updated: 2026-12-06
---

# [事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串

## 1. 事件与攻击范式概述
除主流商业 C++/Swift MaaS 窃密器外，macOS 生态长期并存多类脚本与盗版破解载体凭据窃取范式：2025 年曝光的跨平台 Node.js `ModStealer` 扫描全盘 `*password*`/`*secret*`/`*credential*` 配置文件；`PokerStealer` 谎称“偏好设置文件损坏”弹隐藏口令窗并 `sudo` 提权；`Activator` 与 `DevilRobber` 则藏身盗版软件激活向导直取系统钥匙串与 `1Password.agilekeychain`。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_MB_ProseCommentObfuscated_JXADropper_fe77b6b0|[sample] macOS_MB_ProseCommentObfuscated_JXADropper_fe77b6b0（英文散文注释伪装混淆JXA脚本实样：69KB随机十六进制变量+文学句段注释稀释熵值规避静态脚本查杀）]]（`sha256:fe77b6b06013` · 本地实样已落盘）
- [[samples/[sample] macOS_OSAMiner_InstallLOL_RunOnlyApplet_ec3a3a23|[sample] macOS_OSAMiner_InstallLOL_RunOnlyApplet_ec3a3a23（OSAMiner假英雄联盟安装器Install-LOL.app实样：仅25KB双架构Run-Only编译AppleScript逃逸源码审计）]]（`sha256:ec3a3a23177e` · 本地实样已落盘）
- [[samples/[sample] macOS_FindZip_PiratedOffice2016Patcher_c74cd121|[sample] macOS_FindZip_PiratedOffice2016Patcher_c74cd121（OSX.FindZip/Patcher 5.3MB盗版Office 2016 Patcher.app：Swift编写+伪造xattr+文件锁勒索）]]（`sha256:c74cd121724b` · 本地实样已落盘）
- [[samples/[sample] macOS_FileCoder_EarlyRansomKeyPHP_c9c7c7f1|[sample] macOS_FileCoder_EarlyRansomKeyPHP_c9c7c7f1（OSX.FileCoder 363KB早期macOS勒索与凭据目标样本：扫描浏览器/文档并回传key.php）]]（`sha256:c9c7c7f1afa1` · 本地实样已落盘）
- [[samples/[sample] macOS_Dummy_NodePkgCryptoTrojan_ced05b1f|[sample] macOS_Dummy_NodePkgCryptoTrojan_ced05b1f（OSX.Dummy 35.4MB Node.js/pkg封装加密社区木马：终端诱跑+代理劫持+钱包凭据窃密）]]（`sha256:ced05b1f429a` · 本地实样已落盘）
- [[samples/[sample] macOS_Flasfa_PythonGetpassPersist_d852ee72|[sample] macOS_Flasfa_PythonGetpassPersist_d852ee72（Flasfa Python macOS窃密后门：内置getpass交互索密与/Users/Shared/update.py持久化）]]（`sha256:d852ee72d275` · 本地实样已落盘）
- [[samples/[sample] macOS_Renepo_OpenerKeychainCrack_b0ac156a|[sample] macOS_Renepo_OpenerKeychainCrack_b0ac156a（OSX.Renepo/Opener 42KB Bash凭据收割脚本：转储NVRAM与钥匙串并自下载John与dsniff）]]（`sha256:b0ac156a6da6` · 本地实样已落盘）
- [[[sample] ModStealer_CrossPlatformNodeJS_75484707]] — 2025 年 9 月曝光时主流杀软检出率为零的跨平台 Node.js 窃密样本 `ModStealer/decoded.js`（`754847071523`），经高度混淆封装并按通配符 `*password*`、`*secret*`、`*config*`、`*credential*`、`*.json` 扫描收割开发密钥与浏览器钱包，辅以 `osascript` 与 `LaunchAgents` 驻留。
- [[[sample] PokerStealer_CorruptPrefDialog_2cbb404c]] — 真实 Objective-See `PokerStealer (CorPref).zip` 实测 `Pokerstealer.sh`（`2cbb404c7233`），函数 `request_password()` 以 `A corrupt preference file has...` 系统报错恐吓弹出带当前用户名的 `osascript` 隐藏口令框，随即借 `sudo -S` 提权并将口令与公网 IP 回传 `psidude[.]com/mailer/mail.php`。
- [[[sample] Activator_PiratedTorrentGUI_37348e18]] — 真实 Objective-See `Activator.zip` 实测载荷 `GUI`（`37348e1864b8`，Universal Fat，Ad-Hoc 极简标识 `-.GUI`），伪装成 BT 种子盗版 Mac 软件激活器界面，借 `AuthorizationExecuteWithPrivileges` 诱骗管理员密码后窃取加密钱包并植入持久化后门。
- [[[sample] DevilRobber_1PasswordDump_79432096]] — 真实 Objective-See `DevilRobber.zip` 实测样本集（含 `launch.sh` 隐匿路径 `Library/evoCam4/fxagent` 与 `DiabloMiner`），静态直出定向检测 `1Password/1Password.agilekeychain` 及 `keychain -d > s_dump.txt` 导出系统密码库命令，揭示密码管理器保险库同样是端侧重点防护对象。
