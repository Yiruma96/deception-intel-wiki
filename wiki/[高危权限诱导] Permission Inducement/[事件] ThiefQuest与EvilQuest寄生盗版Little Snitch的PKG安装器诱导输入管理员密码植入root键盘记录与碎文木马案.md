---
title: "[事件] ThiefQuest与EvilQuest寄生盗版Little Snitch的PKG安装器诱导输入管理员密码植入root键盘记录与碎文木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-07"
hop: "Hop-91B"
ui_self_check: "Mac用户从资源论坛下载破解版防火墙工具Little Snitch或混音软件PKG安装包，按标准安装器流程输入本机管理员密码完成安装后，个人目录文档与钥匙串文件被后台root守护进程一边窃取一边不可逆加密破坏。"
---

# [事件] ThiefQuest与EvilQuest寄生盗版Little Snitch的PKG安装器诱导输入管理员密码植入root键盘记录与碎文木马案

## 0. §四.4 界面诱骗一句话自检
> Mac用户从资源论坛下载破解版防火墙工具Little Snitch或混音软件PKG安装包，按标准安装器流程输入本机管理员密码完成安装后，个人目录文档与钥匙串文件被后台root守护进程一边窃取一边不可逆加密破坏。

## 1. 事件摘要与核心载体
Malwarebytes与Objective-See披露伪装成勒索软件的破坏性数据窃取木马OSX.ThiefQuest（又名EvilQuest）：攻击者将恶意postinstall脚本与载荷捆绑进热门付费Mac软件（如Little Snitch网络防火墙、Mixed In Key音频工具）的盗版.pkg安装器投放在种子论坛；由于正版Little Snitch安装本就需要管理员特权，受害者在原生Installer界面毫无戒心输入Mac开机密码，木马遂直接获取root权限部署LaunchDaemon与隐藏驻留体，启动全局键盘记录、检索外传钱包密钥与证书，并以假勒索信掩盖不可恢复的文件加密破坏。

## 2. 端侧交互行为链（4 阶段）
1. 将恶意安装后脚本混入热门Mac防火墙Little Snitch等破解版PKG安装包投放共享社区 → 2. 受害者双击运行标准macOS Installer向导并按常规软件安装提示输入管理员账号密码 → 3. postinstall脚本借合法获取的root权限在系统与用户目录双向部署隐藏持久化守护进程 → 4. 开启底层键盘记录与全盘敏感证书钱包搜刮外传，同时加密破坏用户文件弹出无真实恢复通道的假勒索窗

## 3. 权威披露原话与界面诱骗信号
> Distributed as a pirated Little Snitch .pkg installer on torrent forums, OSX.ThiefQuest (EvilQuest) leverages the administrator password entered during standard package installation to deploy root persistence, keylogging, data exfiltration, and irreversible file encryption.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR审计PKG安装包内preinstall/postinstall脚本及隐藏载荷签名一致性，拦截安装脚本在完成软件释放后向系统目录注入无签名隐藏守护进程与CGEventTap键盘钩子。

## 5. 权威一手信源
- [OSX.ThiefQuest Data Stealer and Keylogger Distributed via Little Snitch Installer - Malwarebytes](https://www.malwarebytes.com/blog/detections/osx-thiefquest)
- [Ransom.OSX.EvilQuest Threat Analysis - Malwarebytes Labs](https://www.malwarebytes.com/blog/detections/ransom-osx-evilquest)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] OSX_EvilQuest_KeyloggerRansom_5a024ffa]] — 真实 Objective-See `EvilQuest.zip` 实测核心载荷 `patch`（`5a024ffabefa`，10.8 MB 归档），寄生于盗版 Little Snitch 防火墙 `.pkg` 安装包骗取管理员密码落地，利用 `CoreGraphics` 底层 `CGEventTapCreate` 捕获全局击键并同步实施文件加密与钱包窃取。
