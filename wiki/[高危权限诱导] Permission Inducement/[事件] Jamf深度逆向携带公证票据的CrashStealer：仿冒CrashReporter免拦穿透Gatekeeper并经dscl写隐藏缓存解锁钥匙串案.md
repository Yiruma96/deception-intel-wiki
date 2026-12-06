---
title: "[事件] Jamf深度逆向携带公证票据的CrashStealer：仿冒CrashReporter免拦穿透Gatekeeper并经dscl写隐藏缓存解锁钥匙串案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-07"
hop: "Hop-108B"
ui_self_check: "从第三方链接下载带有合法Developer ID签名与公证票据的安装器免警告直接打开，随即释放同名CrashReporter.app弹出高度逼真的macOS授权密码框并循环校验直至正确。"
---

# [事件] Jamf深度逆向携带公证票据的CrashStealer：仿冒CrashReporter免拦穿透Gatekeeper并经dscl写隐藏缓存解锁钥匙串案

## 0. §四.4 界面诱骗一句话自检
> 从第三方链接下载带有合法Developer ID签名与公证票据的安装器免警告直接打开，随即释放同名CrashReporter.app弹出高度逼真的macOS授权密码框并循环校验直至正确。

## 1. 事件摘要与核心载体
Jamf Threat Labs 发布对 C++ 编写的 macOS 信息窃取木马 `CrashStealer` 的完整逆向剖析。攻击者在外层投放器（Dropper）上使用了真实有效的 Apple `Developer ID` 签名并装订（stapled）官方公证票据（Notarization ticket），使其首次双击即可无感通过 Gatekeeper 检查；随后投放器释放仅具临时自签名（ad-hoc signed）的伪系统崩溃报告组件 `CrashReporter.app`（伴随持久化项 `com.apple.crashreporter.helper`），主动清除自身 `com.apple.quarantine` 隔离扩展属性，弹出仿原生系统授权密码框，调用 `/bin/sh -c dscl . -authonly` 本地循环验密，将通过校验的密码混淆写入权限为 `600` 的 `~/.cache/.sys_auth`，进而调用苹果原生命令解锁并复制 `login.keychain-db` 与 60+ 浏览器/钱包资产。

## 2. 端侧交互行为链（4 阶段）
1. **L0 公证签名投放器零警告首启**：受害者运行带有效 `Developer ID` 与装订公证票据的外层安装器，Gatekeeper 顺利放行无拦截弹窗。
2. **L1 伪装系统CrashReporter自清隔离**：释放冒用苹果官方图标与元数据的 `CrashReporter.app`，自删 `com.apple.quarantine` 属性并注册 `com.apple.crashreporter.helper` 启动代理。
3. **L2 原生风格密码框与dscl死循环核验**：展示仿系统授权密码输入框，后台调用 `dscl . -authonly` 校验账号口令，若密码错误则阻塞流程并重弹直至输入真密码。
4. **L4 落盘.sys_auth并解锁拷贝登录钥匙串**：将有效密码低熵混淆存入 `~/.cache/.sys_auth`（权限 `600`），解锁 `login.keychain-db` 并连同明文 `password.txt`、钱包与密码管理器数据分块加密外传。

## 3. 权威披露原话与界面诱骗信号
> 逆向揭示了公证外层投放器与自签名内层载荷的接力拆盾结构：外层靠合法 Developer ID 与公证票据跨过 Gatekeeper 大门，内层伪装苹果内置 CrashReporter 自抹隔离属性并借 dscl -authonly 死循环榨取真实开机密码。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：拦截非 `/System/Library/CoreServices/` 路径下命名为 `CrashReporter.app` 或注册 `com.apple.crashreporter.*` LaunchAgent 的第三方自签名二进制。
- **HSDR（高敏行为识别）**：将非系统组件派生 `/bin/sh -c dscl . -authonly` 后紧接着写入 `~/.cache/.sys_auth` 并解锁 `login.keychain-db` 定为高置信度窃密阻断链。
- **3B Agent**：向用户明确提示 macOS 崩溃报告工具随系统内置，凡第三方启动后立即索要开机密码的“CrashReporter”均为仿冒木马。

## 5. 权威一手信源
- [CrashStealer: C++ macOS Infostealer Posing as CrashReporter with Notarized Dropper & dscl .sys_auth Validation - Jamf Threat Labs](https://www.jamf.com/blog/crashstealer-macos-infostealer-analysis/)
