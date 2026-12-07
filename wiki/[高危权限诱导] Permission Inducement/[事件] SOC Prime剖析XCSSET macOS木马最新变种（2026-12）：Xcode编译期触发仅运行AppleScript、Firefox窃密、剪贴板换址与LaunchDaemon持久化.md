# [事件] SOC Prime剖析XCSSET macOS木马最新变种（2026-12）：Xcode编译期触发仅运行AppleScript、Firefox窃密、剪贴板换址与LaunchDaemon持久化

- **追踪批次**：`Hop-162B`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：SOC Prime 2026-12-03威胁情报与检测工程分析追踪XCSSET macOS开发者木马最新演进：通过被投毒的Xcode工程在开发者构建编译期静默执行仅运行（run-only）编译AppleScript模块（vexyeqj窃密、xmyyeqjx注册LaunchDaemon持久化），扩展Firefox凭据窃取（修改版HackBrowserData）与剪贴板加密钱包地址劫持（M1+M3）。

## 1. 机制与诱骗面综述

依据SOC Prime 2026年12月3日发布的《XCSSET Malware Evolves With New macOS Capabilities》检测分析（结合Microsoft Threat Intelligence披露）：面向Apple/macOS开发者的经典供应链木马XCSSET在最新变种中持续强化隐蔽持久化与凭据窃密能力。其通过被篡改的共享Xcode项目文件在开发者点击Build构建瞬间自动触发，采用难以逆向的仅运行（run-only）编译AppleScript封装核心模块——其中`vexyeqj`模块集成魔改版`HackBrowserData`新增对Firefox浏览器凭据与敏感信息的全量收割，并实时监控剪贴板实施加密货币钱包地址替换；`xmyyeqjx`模块则通过写入`LaunchDaemons`配置与篡改macOS软件更新偏好建立深层重启持久化。

## 2. 端侧四阶段交互链

1. macOS开发者从代码仓库或协作渠道获取并打开被投毒的Xcode工程，常规点击编译构建项目 → 2. 恶意构建脚本静默触发仅运行编译AppleScript（`osascript`），绕过常规静态代码审查并在当前用户上下文执行 → 3. `vexyeqj`模块释放魔改`HackBrowserData`窃取Firefox等浏览器凭据，并驻留后台监听剪贴板实时篡改复制的加密货币地址 → 4. `xmyyeqjx`模块写入恶意`LaunchDaemon` plist并篡改软件更新偏好，实现跨重启隐蔽驻留

## 3. 核心要点提炼

> XCSSET借Xcode构建期静默触发仅运行AppleScript并叠加`LaunchDaemon`与剪贴板换址，是针对macOS开发者群体绕过传统DMG/Gatekeeper交互防线的典型供应链持久化威胁。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧HSDR应在Endpoint Security中严密监控Xcode构建子进程唤起`osascript`执行仅运行脚本、异常修改`/Library/LaunchDaemons`或软件更新偏好及高频读写剪贴板的行为链；开发者端SG应在打开陌生Xcode工程前静态审计`project.pbxproj`中的异常`shellScript`构建阶段。

## 5. 一手验证来源

- [XCSSET Malware Evolves With New macOS Capabilities - SOC Prime](https://socprime.com/active-threats/xcsset-malware-evolves-with-new-modules-and-techniques/)
