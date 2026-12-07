---
title: "[sample] macOS_ChatZum_SignedBrowserPlugin_458a9ac0（OSX.ChatZum有效签名Eyal Fishler浏览器插件劫持器：借正规安装器注入恶意插件窃取浏览会话）"
category: 密码框诱导
platform: macOS
family: OSX.ChatZum
sha256: 458a9ac086116fa011c1a7bd49ac15f386cd95e39eb6b7cd5c5125aef516c78c
archive_sha256: c5d05e532d9f98cf693a7956819281556b6886fb53139495e3034e08b1f1c794
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\458a9ac086116fa0\\ChatZum"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\ChatZum (Okaz, Zako).zip"
source_pool: ObjectiveSee_Local
attack_surface: ["signed_macho_package_plugin", "browser_extension_hijack"]
coercion_mechanisms: ["bundled_installer_distribution"]
evasion_techniques: ["valid_apple_developer_id_signature", "no_plaintext_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 可提取字符串仅剩 5 条 Apple 证书链 CRL/OCSP 基础设施 URL，无任何浏览器扩展、凭据弹窗或钱包相关明文行为串，SG 静态语义层在本二进制上无可解材料，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 458a9ac086116fa011c1a7bd49ac15f386cd95e39eb6b7cd5c5125aef516c78c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/458a9ac086116fa0/ChatZum)

**实证复核摘要**：本地实样为 39,456 字节的 Mach-O 64 位可执行体，持有有效第三方 Developer ID 签名（Eyal Fishler, 9ZPZJDE55W），签名链可验证至 Apple 根证书。静态可提取字符串极度贫瘠，仅有 5 条 Apple CRL/OCSP/CA 基础设施 URL，未出现任何浏览器扩展路径、插件标识、钱包或凭据相关明文串，属于典型的编译期不透明二进制，静态层无法还原其运行时行为。原报告关于 PackagePlugin 注入 Safari/Chrome/Firefox、劫持浏览会话与 `wallet_browser` 命中的叙述均缺乏本次字节取证支撑，且其 [密码框诱导] 赛道归属与样本形态（签名插件/广告注入器）不符，应改判至浏览器插件劫持子赛道并重写证据口径。

**本地磁盘实测证据锚点**：
- 实样 SHA-256 与磁盘字节一致：458a9ac086116fa011c1a7bd49ac15f386cd95e39eb6b7cd5c5125aef516c78c，体积 39,456 字节，magic `cffaedfe07000001` 判定为 Mach-O 64 位小端可执行文件。
- 签名链实测为 Apple Certification Authority → Developer ID Certification Authority → `Developer ID Application: Eyal Fishler (9ZPZJDE55W)`，属有效第三方开发者 ID 签名，非 Apple 自有签名。
- 可提取字符串仅 5 条 Apple 基础设施 URL（hxxp://crl[.]apple[.]com/root[.]crl、hxxps://www[.]apple[.]com/appleca/、hxxp://ocsp[.]apple[.]com/ocsp-devid01、hxxp://crl[.]apple[.]com/timestamp[.]crl），无浏览器扩展注入或凭据窃取明文证据。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD声称 `com.zako.chatzum.PackagePlugin` 已静默篡改 Safari/Chrome/Firefox 扩展并命中 `wallet_browser`，但 ground_truth 的 bin_beh 仅含 5 条 Apple CRL/OCSP/CA URL，无任何浏览器路径、插件 bundle id 或钱包相关明文串，相关行为均无法实证。
- 原MD将样本归入 [密码框诱导]，但 ground_truth 中不存在假密码弹窗、网页登录框或银行覆盖层证据，签名浏览器插件/广告注入与该赛道口径不符。
- 原MD挂载的父事件（高仿 Rabby/OKX 加密钱包扩展窃取助记词）与本地二进制的字节事实无任何可验证关联。
- 原MD标注 solvable_layers 含 SG，与其自身承认的“无行为字符串”不透明二进制事实相矛盾。
- archive_sha256（c5d05e53…1c794）未在 ground_truth 中出现，无法核对归档包一致性。
<!-- CLAUDE_AUDIT_END -->
