---
title: "[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动"
schema_version: "2.2"
hop: "Hop-32A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "香港/中国周边"
date: "2024-04"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-32A"
  - "APT"
---

# [APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动

## 1. 事件摘要与核心载体
跨平台模块化监控软件 LightSpy（涵盖 iOS v7.9.0、macOS 与 Android）借助水坑新闻网站与 WebKit 浏览器漏洞链侵入终端，按需下发 17 至 28 个功能插件（含 7 个破坏性擦除插件）实现情报搜集与设备破坏。

## 2. 端侧交互行为链（4 阶段）
1. 搭建仿冒本地新闻或热点资讯水坑站点诱导目标访问 → 2. 浏览器渲染页面触发 WebKit 漏洞链完成静默植入 → 3. 主控端按设备类型动态下发通讯录、定位、聊天记录窃取插件 → 4. 必要时触发破坏性插件擦除关键系统数据或瘫痪设备。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字诱饵文本（主要依托新闻类水坑链接引流）。

## 4. 3B Agent 端侧防御与检测要点
保持移动浏览器与系统内核最新补丁；端侧监控浏览器进程异常写入可执行缓存或拉起非预期原生模块的行为。

## 5. 权威一手信源
- [ThreatFabric: LightSpy Implant for iOS](https://www.threatfabric.com/blogs/lightspy-implant-for-ios)
- [Huntress: LightSpy Variant Targeting macOS](https://www.huntress.com/blog/lightspy-malware-variant-targeting-macos)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_LightSpy_BrowserDelete_Framework_AntiForensic_Wiper_1e7a99e0|LightSpy APT BrowserDelete.framework（Safari 历史/书签与通讯录反取证擦除插件实样）]]（`1e7a99e06573`，`iOS/macOS`，永久落盘验证）
- [[samples/[sample] APT_LightSpy_WifiList_Framework_Leaked_Chinese_ConfuseSh_a933b89e|LightSpy APT WifiList.framework（泄露中文注释混淆脚本 confuse.sh 与 Wi-Fi 钥匙串窃取插件实样）]]（`a933b89ec88f`，`iOS/macOS`，永久落盘验证）
- [[samples/[sample] APT_LightSpy_2025Feb_PushMessageFramework_a838217a|[sample] APT_LightSpy_2025Feb_PushMessageFramework_a838217a（2025-02-18 LightSpy APT iOS/macOS推送消息窃听模块PushMessage.framework.zip：200KB带完整签名目录实时截取通知与验证码）]]（`sha256:a838217a35a4` · 本地实样已落盘）
- [[samples/[sample] APT_LightSpy_2024Oct_CoreLightFramework_27d982e7|[sample] APT_LightSpy_2024Oct_CoreLightFramework_27d982e7（2024-10-30 LightSpy APT核心调度框架light.framework.zip：1.71MB跨iOS/macOS间谍插件主控引擎）]]（`sha256:27d982e7d5dd` · 本地实样已落盘）
- [[samples/[sample] APT_LightSpy_2025Feb_ShellCommandFramework_59d1a108|[sample] APT_LightSpy_2025Feb_ShellCommandFramework_59d1a108（2025-02-18 LightSpy APT iOS/macOS模块化远控插件ShellCommand.framework.zip：1.30MB独立远程命令执行框架）]]（`sha256:59d1a108b96a` · 本地实样已落盘）
- [[[sample] APT_LightSpy_macOS_KeyChains_0f66a4da]] — 真实 Objective-See `LightSpy.zip` 实测 macOS 完整插件化监控包（`0f66a4daba64`，15 项插件组件），含独立编译的钥匙串窃取动态库 `KeyChains.dylib`（`KeychainQuery:`），模块化覆盖钥匙串、音视频窃听、浏览器凭据与通讯应用数据。
