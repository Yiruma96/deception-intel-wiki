---
title: "[事件] Trend Micro MDR逐行还原破解软件AMOS完整命令流：终端瞬关弹System Preferences死循环验密、拷钥匙串至与tmp并植入.helper案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-09"
hop: "Hop-111B"
ui_self_check: "受害者在破解软件站复制终端命令运行后，Terminal窗口瞬间自动关闭掩盖痕迹，紧接着桌面弹出“System Preferences”密码框死循环索要开机密码，经dscl核验后直拷login.keychain-db至/tmp并下载隐藏.helper驻留。"
---

# [事件] Trend Micro MDR逐行还原破解软件AMOS完整命令流：终端瞬关弹System Preferences死循环验密、拷钥匙串至与tmp并植入.helper案

## 0. §四.4 界面诱骗一句话自检
> 受害者在破解软件站复制终端命令运行后，Terminal窗口瞬间自动关闭掩盖痕迹，紧接着桌面弹出“System Preferences”密码框死循环索要开机密码，经dscl核验后直拷login.keychain-db至/tmp并下载隐藏.helper驻留。

## 1. 事件摘要与核心载体
Trend Micro 托管检测与响应（MDR）团队基于 Trend Vision One 真实企业告警遥测，逐条还原了通过伪装破解软件诱导终端粘贴投递 `Atomic macOS Stealer (AMOS)` 的完整端侧交互与系统命令序列。受害者粘贴执行安装命令拉取临时 AppleScript `update` 后，**恶意脚本第一时间自动关闭 `Terminal` 窗口**以制造安装已无缝转入后台的视觉假象；随即弹出冠以 `System Preferences` 标题的伪造密码输入窗，若用户输入错误口令则反复重弹直至通过本地 `sh -c dscl . -authonly` 核验；获密后木马直接执行 `sh -c cat '/Users/<username>/Library/Keychains/login.keychain-db' > '/tmp/9556/keychain'` 复制登录钥匙串，扫荡浏览器 Cookie、VPN 配置文件、Telegram 聊天与 Apple Notes，并经 `osascript` 下载名为 `.helper` 的隐藏二进制实现持久化。

## 2. 端侧交互行为链（4 阶段）
1. **L0 破解软件站提供DMG或终端粘贴双入口**：诱导用户在仿冒破解软件下载页点击 `Download for MacOS` 或复制安装命令至终端。
2. **L1 拉取update脚本并瞬关Terminal消除疑虑**：下载 AppleScript `update` 至临时目录后立即自动关闭终端窗口，掩盖命令行执行痕迹。
3. **L2 弹出System Preferences死循环密码框与dscl核验**：桌面跳出“系统偏好设置”风格密码框逼迫输入真实 Mac 登录密码，后台反复调用 `dscl` 校验直至成功。
4. **L4 cat直拷login.keychain-db至/tmp并落盘.helper驻留**：将登录钥匙串、浏览器登录态、VPN 配置与备忘录打包至 `/tmp/<数字>` 外传，并落地隐藏二进制 `.helper` 维持持久访问。

## 3. 权威披露原话与界面诱骗信号
> Trend Micro MDR 遥测清晰还原了 AMOS 诱导链的关键心理衔接点：下载脚本后瞬间关闭终端窗口消除异常感，随即弹出 System Preferences 密码死循环框，通过 dscl 校验后直接 cat 复制 login.keychain-db 并植入隐藏 .helper。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：在端点检测规则中联动匹配 `Input Capture via Password Prompt`、`dscl -authonly` 与 `cat .../Library/Keychains/login.keychain-db > /tmp/` 命令流特征。
- **HSDR（高敏行为识别）**：将 `osascript` 下载隐藏文件 `.helper` 或短时内关闭 `Terminal` 后立即派生系统风格密码弹窗的行为定为高置信度窃密阻断事件。
- **3B Agent**：向用户提示正规软件安装绝不会在终端一闪而过后立即由脚本弹出 `System Preferences` 索要开机密码，拦截对 `login.keychain-db` 的非系统进程拷贝。

## 5. 权威一手信源
- [An MDR Analysis of the AMOS Stealer Campaign: Terminal Auto-Close, System Preferences Loop, login.keychain-db Copy & .helper - Trend Micro](https://www.trendmicro.com/pl_pl/research/25/i/an-mdr-analysis-of-the-amos-stealer-campaign.html)
