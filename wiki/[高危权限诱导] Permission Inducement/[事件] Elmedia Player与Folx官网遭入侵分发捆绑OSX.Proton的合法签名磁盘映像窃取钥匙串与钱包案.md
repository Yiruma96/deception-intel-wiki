---
title: "[事件] Elmedia Player与Folx官网遭入侵分发捆绑OSX.Proton的合法签名磁盘映像窃取钥匙串与钱包案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-10"
hop: "Hop-88A"
ui_self_check: "受害者从Eltima软件商官网直接下载带有效开发者签名的Elmedia播放器磁盘映像安装运行后，正常显示播放器窗口但后台弹出提权认证窃取钥匙串与加密货币钱包。"
---

# [事件] Elmedia Player与Folx官网遭入侵分发捆绑OSX.Proton的合法签名磁盘映像窃取钥匙串与钱包案

## 0. §四.4 界面诱骗一句话自检
> 受害者从Eltima软件商官网直接下载带有效开发者签名的Elmedia播放器磁盘映像安装运行后，正常显示播放器窗口但后台弹出提权认证窃取钥匙串与加密货币钱包。

## 1. 事件摘要与核心载体
ESET披露黑客入侵知名Mac软件开发商Eltima官网，在主流音视频播放器Elmedia Player与下载工具Folx的官方安装包中植入OSX/Proton远控木马并使用原厂有效Apple开发者证书签名；受害者从官网下载挂载磁盘映像时Gatekeeper无任何警告直接放行，启动后在正常播放器界面掩护下骗取权限窃取macOS钥匙串、SSH私钥与加密货币钱包数据。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者篡改Eltima官方网站下载链路分发携带合法原厂签名的木马化Elmedia磁盘映像 → 2. 用户下载挂载并拖入Applications启动时凭借有效签名零告警通过Gatekeeper检查 → 3. 前台正常打开音视频播放器主窗口并在初始化阶段诱导授予系统管理员权限 → 4. 部署隐藏持久化守护进程批量窃取系统Keychain、浏览器Cookie账号与本地加密钱包文件

## 3. 权威披露原话与界面诱骗信号
> ESET experts noticed that the official website of Eltima was distributing a validly signed version of their Elmedia Player macOS app trojanized with the OSX/Proton malware to steal keychain data, browser information, and cryptocurrency wallets.

## 4. 3B Agent 端侧防御与检测要点
即使应用携带合法Developer ID签名通过Gatekeeper，端侧HSDR仍需对多媒体播放器异常访问Keychain数据库、SSH目录与加密钱包路径实施最小权限阻断。

## 5. 权威一手信源
- [OSX/Proton spreading again through trojanized Elmedia Player installer](https://www.welivesecurity.com/2017/10/20/osx-proton-supply-chain-attack-elmedia/)
