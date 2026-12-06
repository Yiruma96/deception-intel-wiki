---
title: "[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-12"
hop: "Hop-82B"
ui_self_check: "受害者在伪装办公与开发工具的磁盘映像挂载窗口及伪造系统偏好设置弹窗中，被分步右键打开指引与身份验证话术诱导放行程序并输入开机密码，导致钥匙串被解密窃取。"
---

# [事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装办公与开发工具的磁盘映像挂载窗口及伪造系统偏好设置弹窗中，被分步右键打开指引与身份验证话术诱导放行程序并输入开机密码，导致钥匙串被解密窃取。

## 1. 事件摘要与核心载体
MacSync窃密家族伪装常用桌面与加密工具分发大体量诱饵磁盘映像，利用内置多步图文背景引导用户右键绕过拦截，随后弹出高仿系统认证对话框骗取开机密码。

## 2. 端侧交互行为链（4 阶段）
1. 伪装热门桌面应用下发填充诱饵文件的磁盘映像 → 2. 挂载背景图分步指引受害者右键选择打开绕过安全提示 → 3. 弹出高仿系统设置认证框诱导输入并核验管理员密码 → 4. 释放混淆脚本窃取钥匙串秘钥、浏览器凭据与配置数据

## 3. 权威披露原话与界面诱骗信号
> the familiar right-click open instruction is still present in this sample

## 4. 3B Agent 端侧防御与检测要点
检测智能体应识别挂载卷内直接启动程序的异常路径，并拦截非系统进程频繁调用本地目录服务验证用户明文密码的行为。

## 5. 权威一手信源
- [MacSync Stealer Evolves: From ClickFix to Code-Signed Swift Malware - Jamf Threat Labs](https://www.jamf.com/blog/macsync-stealer-evolution-code-signed-swift-malware-analysis/)
- [Kaspersky discovers a new version of MacSync malware stealing credentials and crypto from macOS users](https://www.kaspersky.com/about/press-releases/kaspersky-discovers-a-new-version-of-macsync-malware-stealing-credentials-and-crypto-from-macos-users)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_MacSync_162KB_Unsigned_WWWApp_DMG_202604_47a5467c|macOS 2026-04 MacSync 162KB 标准化无签名 DMG 模板实样（47a5467c）]]（`47a5467c35b3`，`macOS`，永久落盘验证）
- [[samples/[sample] macOS_MeshSorterIO_2025Sep_11MB_FakeToolDMG_6bb0b99e|[sample] macOS_MeshSorterIO_2025Sep_11MB_FakeToolDMG_6bb0b99e（2025-09-06 仿专业软件meshsorterio[.]com 11.5MB无公证DMG实样：大体积虚构SaaS/3D工具磁盘映像绕过轻体积筛选）]]（`sha256:6bb0b99e9d17` · 本地实样已落盘）
- [[samples/[sample] macOS_FakeTheUnarchiver_2024Jul_UtilityDMG_1162e11d|[sample] macOS_FakeTheUnarchiver_2024Jul_UtilityDMG_1162e11d（2024-07-29 仿Mac装机解压神器TheUnarchiver.dmg：906KB无公证DMG借刚需工具搜索投毒窃密）]]（`sha256:1162e11df810` · 本地实样已落盘）
- [[samples/[sample] macOS_MacSync_2026Sep_WavelDMG_PairedJXA_8c5586bd|[sample] macOS_MacSync_2026Sep_WavelDMG_PairedJXA_8c5586bd（2026-09-22 MacSync仿冒Wavel.dmg实样：862KB无公证DMG与Wave 32编译态JXA Wavel安装器形成完整投放闭环）]]（`sha256:8c5586bda2bb` · 本地实样已落盘）
