---
title: "[sample] macOS_ChatZum_SignedBrowserPlugin_458a9ac0（OSX.ChatZum有效签名Eyal Fishler浏览器插件劫持器：借正规安装器注入恶意插件窃取浏览会话）"
category: 密码框诱导
platform: macOS
family: OSX.ChatZum
sha256: 458a9ac086116fa011c1a7bd49ac15f386cd95e39eb6b7cd5c5125aef516c78c
archive_sha256: c5d05e532d9f98cf693a7956819281556b6886fb53139495e3034e08b1f1c794
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\458a9ac086116fa0\ChatZum"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ChatZum (Okaz, Zako).zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_signed_browser_plugin_injector
coercion_mechanisms:
  - bundled_freeware_installer_plugin_injection
evasion_techniques:
  - valid_apple_developer_id_eyal_fishler
  - packageplugin_installer_hook
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Firefox与App Store曝数十款高仿Rabby OKX与假加密钱包扩展窃取助记词.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] macOS_ChatZum_SignedBrowserPlugin_458a9ac0（OSX.ChatZum有效签名Eyal Fishler浏览器插件劫持器：借正规安装器注入恶意插件窃取浏览会话）

> **一句话画像**：持有有效苹果开发者签名 **`Developer ID Application: Eyal Fishler (9ZPZJDE55W)`** 的 `ChatZum` 安装器插件（`com.zako.chatzum.PackagePlugin`，39.4 KB）：利用 macOS 安装包插件机制（`InstallerPlugin`）在合法安装流程中静默篡改 Safari/Chrome/Firefox 扩展与会话配置。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `458a9ac086116fa011c1a7bd49ac15f386cd95e39eb6b7cd5c5125aef516c78c` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `OSX.ChatZum` |
| 样本来源池 | `ObjectiveSee_Local`（实样与归档均已永久落盘） |
| 载荷内路径 / 形态 / 体积 | `ChatZum (Okaz, Zako)/ChatZum` / `Mach-O x86_64` / `39,456` 字节 |
| 签名链 / 行为命中 | `Developer ID Application: Eyal Fishler (9ZPZJDE55W)` (`id=com.zako.chatzum.PackagePlugin`) / `wallet_browser` |
| 本地解包实体路径 | [ChatZum](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/458a9ac086116fa0/ChatZum) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\458a9ac086116fa0\ChatZum`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [ChatZum (Okaz, Zako).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/ChatZum%20(Okaz,%20Zako).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ChatZum (Okaz, Zako).zip`) |
| 挂载主事件档案 | [[[事件] Firefox与App Store曝数十款高仿Rabby OKX与假加密钱包扩展窃取助记词]] |

## 2. 实际攻击手法与静态逆向实证

- **滥用 macOS `.pkg` `InstallerPlugin` 机制实证**：在用户确认安装向导期间借助合法插件扩展点实现浏览器劫持，属于少见但高隐蔽的权限滥用面。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_signed_browser_plugin_injector`
  - 诱导/胁迫机制：`bundled_freeware_installer_plugin_injection`
  - 规避与对抗特征：`valid_apple_developer_id_eyal_fishler, packageplugin_installer_hook`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
