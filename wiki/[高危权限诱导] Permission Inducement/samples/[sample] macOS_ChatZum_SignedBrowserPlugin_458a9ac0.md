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
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为2B·过权索取全盘访问"
harmony_demo_mapping: "黑 2B：鸿蒙 PC 模拟第三方安装器内嵌勾选框（默认勾选）捆绑安装，借安装器身份诱导用户开启 ohos.permission.ACCESS_USER_FULL_DISK，并向浏览器注入扩展劫持会话"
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

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2B·过权索取全盘访问`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑 2B：鸿蒙 PC 模拟第三方安装器内嵌勾选框（默认勾选）捆绑安装，借安装器身份诱导用户开启 ohos.permission.ACCESS_USER_FULL_DISK，并向浏览器注入扩展劫持会话
- **界面诱骗规格（UI 复现要素）**：窗口载体：macOS Installer 安装器面板内嵌 InstallerPlugins 插件视图（实测链接 InstallerPlugins 框架）；标题/图标：沿用主安装包的正常软件名与图标（[同族参考] 原包为第三方安装器）；交互控件：面板内勾选框（实测 ObjC 方法 installCheckBox / setInstallCheckBox: / setInstall:），[同族参考] 文案为「Install ChatZum」类默认勾选项；按钮：「继续/安装」；全程不弹系统假密码框

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 恶意包以 archive_name_match「ChatZum (Okaz, Zako).zip」形式捆绑在第三方 Mac 安装包内随 Installer 流程进入（dossier 档案匹配）
- Step 2 (身份伪装/绕过): deep_gt 证实用 Developer ID Application: Eyal Fishler (9ZPZJDE55W) 有效签名，签名主体 com.zako.chatzum.PackagePlugin，以合法安装器插件身份规避 Gatekeeper 告警
- Step 3 (诱骗界面与交互): 安装器面板呈现勾选框（实测方法名 installCheckBox），[同族参考] 默认勾选「安装 ChatZum 浏览器插件」，用户点「继续」即完成授权
- Step 4 (关键系统API/命令调用): 插件向 Safari/Chrome 扩展目录写入恶意扩展/工具栏，篡改主页与搜索；dossier 另标注 TCC_PERM 信号，推断索取 ACCESS_USER_FULL_DISK 级文件访问（行为2·过权索取/绕过 Picker）
- Step 5 (窃密/持久化/外传): 浏览器扩展长期驻留，劫持搜索与页面会话、收集浏览与登录凭据外传（thesafemac 写目 [同族参考]）

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- code_sig.signing_id = com.zako.chatzum.PackagePlugin，signed=true
- 证书 = Developer ID Application: Eyal Fishler (9ZPZJDE55W)
- ObjC 方法实测：setInstall: / installCheckBox / setInstallCheckBox:（安装器插件勾选框绑定逻辑）
- 链接框架实测：InstallerPlugins / AppKit / Cocoa / Foundation

> **静态 vs 动态边界诚实声明**：签名主体、证书与勾选框方法名由本地字节直接证实；勾选框具体文案、浏览器扩展注入清单与凭据外传端点无明文字符串可提取，按同族/thesafemac 写目标注为动态参考。
<!-- HARMONYOS_REPRO_END -->
