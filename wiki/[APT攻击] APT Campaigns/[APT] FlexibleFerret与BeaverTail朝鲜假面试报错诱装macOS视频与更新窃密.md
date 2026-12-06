---
title: "[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-37B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "全球/科技开发者"
date: "2025-02"
tactics: ["Initial Access", "Persistence"]
tags:
  - "Hop-37B"
  - "APT"
---

# [APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密

## 1. 事件摘要与核心载体
属于朝鲜“Contagious Interview”行动，Unit 42 与 SentinelOne 披露其针对 macOS 开发者投递 Qt 版 BeaverTail 与绕过 XProtect 签名的 FlexibleFerret：假面试官借视频面试链接抛出摄像头异常报错，诱骗安装伪造的 `VCam`/`CameraAccess`/`ChromeUpdate` 部署持久化后门。

## 2. 端侧交互行为链（4 阶段）
1. 假招聘官发送视频面试链接并刻意触发“摄像头/会议组件异常”报错提示 → 2. 诱导求职者下载安装伪装会议插件或 Chrome 更新包 → 3. 前台展示假登录/更新窗掩护，后台经脚本落地伪装系统进程的 Go 后门与持久化代理 → 4. 静默窃取浏览器密码、加密钱包与企业开发资料。

## 3. 权威披露原话与诱骗信号
> Targets are typically asked to communicate with an interviewer through a link that throws an error message and a request to install or update some required piece of software such as VCam or CameraAccess for virtual meetings.

## 4. 3B Agent 端侧防御与检测要点
任何在线面试网页要求下载安装外部“摄像头修复/视频插件”均属极高危诱骗；3B Agent 识别“面试报错 + 引导安装外部 DMG/插件”高危交互链并强拦截。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_Lazarus_FlexibleFerret_MacPatchSh_SplitPlistKeys_4faf5672|朝鲜 Lazarus FlexibleFerret macpatch.sh（Objective-See 双架构分流 + 字符串拼接 RunAtLoad/KeepAlive 绕过实样）]]（`4faf567238e2`，`macOS`，永久落盘验证）
- [[samples/[sample] APT_Lazarus_BeaverTail_ConfigJS_InterleavedC2_XOR_Stealer_40645f90|朝鲜 Lazarus BeaverTail config.js（6KB 纯 Node.js 10 字节交织切片 C2 与 slice(1) 异或窃密实样）]]（`40645f9052e0`，`Cross-Platform`，永久落盘验证）
- [[samples/[sample] APT_Lazarus_BeaverTail_SandwichBot_Uniswap_MEV_Repo_104926c2|朝鲜 Lazarus BeaverTail sandwich_bot（伪装 Uniswap MEV 夹子机器人代码库暗植跨平台窃密实样）]]（`104926c2c937`，`Cross-Platform`，永久落盘验证）
- [[samples/[sample] APT_ContagiousInterview_2025Dec_MeetLab_FakeMeetingDMG_23008119|[sample] APT_ContagiousInterview_2025Dec_MeetLab_FakeMeetingDMG_23008119（2025-12-10 假视频面试客户端MeetLab.dmg：5.02MB无公证DMG高度契合朝鲜Contagious Interview假会议投毒剧本）]]（`sha256:230081198d15` · 本地实样已落盘）
- [[samples/[sample] APT_Lazarus_BeaverTail_ArbFrontV2_DeFiInterviewTrap_12c0f44a|[sample] APT_Lazarus_BeaverTail_ArbFrontV2_DeFiInterviewTrap_12c0f44a（朝鲜Lazarus BeaverTail DeFi前端面试陷阱arb_front_v2.zip：8.50MB含钱包窃密模块诱骗Web3工程师npm运行即失陷）]]（`sha256:12c0f44a931b` · 本地实样已落盘）
- [[samples/[sample] APT_Lazarus_BeaverTail_ICO_MaliciousCRXExtension_1c905fa3|[sample] APT_Lazarus_BeaverTail_ICO_MaliciousCRXExtension_1c905fa3（朝鲜Lazarus BeaverTail实样Shared with you ICO.zip.crx：479KB伪装ICO共享包的恶意Chrome扩展定向窃取Web3钱包与凭据）]]（`sha256:1c905fa3a108` · 本地实样已落盘）
- [[samples/[sample] APT_DPRK_InvisibleFerret_Python_10f86be3|[sample] APT_DPRK_InvisibleFerret_Python_10f86be3（朝鲜Contagious Interview核心Python窃密件InvisibleFerret.py：定向收割Electrum/MetaMask与密码文档）]]（`sha256:10f86be3e564` · 本地实样已落盘）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `FlexibleFerret / BeaverTail` / `Chrome.MediaPatcher` | `f101fda6093f1275...` | 83 MB Go 膨胀包内嵌 Swift 原生 `NSAlert+NSSecureTextField` 假密码框逐字原话 + `versus.pkg` 假 Gatekeeper 损坏窗 + 2026-07 Windows `windows.body` 便携 Node 落地链 | [查看完整逆向](./samples/%5Bsample%5D%20FlexibleFerret_MediaPatcher.app_M1A05.md) |

## 5. 权威一手信源
- [SentinelOne: macOS FlexibleFerret DPRK Malware Variants](https://www.sentinelone.com/blog/macos-flexibleferret-further-variants-of-dprk-malware-family-unearthed/)
- [Unit 42: Contagious Interview BeaverTail & InvisibleFerret](https://unit42.paloaltonetworks.com/north-korean-threat-actors-lure-tech-job-seekers-as-fake-recruiters/)
- [BeaverTail / DPRK Contagious Interview (`9b80897b`) — 759KB esbuild打包Node.js跨平台钥匙串/Solana私钥/200配置档窃密器实测逆向](samples/[sample]%20BeaverTail_DPRK_NodeStealer_9b80897b.md)
- [[[sample] BeaverTail_PreinstallSudo_247fdba5]] — 2025-09-11 捕获的朝鲜 DPRK Contagious Interview（BeaverTail/FlexibleFerret）macOS `.pkg` 预安装脚本（404 B），读取前序假密码弹窗缓存于 `~/.myvars` 中的明文系统口令并 Base64 外传至 `172[.]86[.]93[.]139:3000/pawr/`，随即滥用该口令静默 `sudo` 提权执行托管于 GitHub 的二阶段载荷 `downx64.sh`。
- [[[sample] APT_DPRK_BeaverTailJami_0f5f0a3a]] — 真实 Objective-See `BeaverTail.zip` 实测套件（21.3 MB，含冒充开源视频会议客户端的 `Jami` `0f5f0a3ac843` 与 Python 加载器 `downloader.py`），借“技术面试视频会议软件”诱饵落地，直取 `Keychains/login.keychain-db` 与浏览器钱包并外传至 `95[.]164[.]17[.]24:1224`。
