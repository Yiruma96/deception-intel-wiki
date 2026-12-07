---
title: "[sample] OSX_MaMi_RootCADNS_5586be30（向System.keychain注入流氓根证书并劫持系统偏好设置DNS与截屏）"
category: 高危权限诱导
platform: macOS
family: OSX.MaMi
sha256: 5586be30d505216bdc912605481f9c8c7bfd52748f66c5e212160f6b31fd8571
archive_sha256: be8bf9b7942006513579b0df1c619ca18d70f7379d4f50fb9ebd7ea306877e15
first_seen: Historical/LocalPool
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] OSX.MaMi恶意程序向macOS系统钥匙串注入伪造根证书并篡改网络配置DNS服务器实施全局中间人劫持案.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\5586be30d505216b\\inner_extracted\\5586be30_MaMi"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\MaMi.zip"
attack_surface: ["system_keychain_targeting", "keychain_credential_persistence", "launchd_plist_staging"]
coercion_mechanisms: ["admin_authorization_for_system_keychain_write"]
evasion_techniques: ["quarantine_attribute_removal_via_xattr", "launchd_plist_persistence"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.MaMi]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] OSX.MaMi恶意程序向macOS系统钥匙串注入伪造根证书并篡改网络配置DNS服务器实施全局中间人劫持案.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为4·设备控制级联自授权/防撤权"
harmony_demo_mapping: "黑4（系统配置级自授权）：鸿蒙 PC 模拟应用以「安装组件/修复网络配置」名义索取管理员授权，随后向系统信任库装入自签根 CA（等价 System.keychain 根证书注入）、改写系统 DNS（等价 setDNSServers），并以截屏能力（CGWindowListCreateImage 等价）与剪贴板/事件注入持续控制设备"
---
# [sample] OSX_MaMi_RootCADNS_5586be30（向System.keychain注入流氓根证书并劫持系统偏好设置DNS与截屏）

> **一句话核心结论**：真实 Objective-See `MaMi.zip` 实测二进制（`5586be30d505`，191 KB），无签名 Mach-O 链接 `CoreGraphics`/`ApplicationServices`，通过操控 `System Preferences`、清除隔离属性向 `Keychains/System.keychain` 注入伪造根证书并篡改系统 DNS 实施全局中间人劫持与截屏。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `5586be30d505216bdc912605481f9c8c7bfd52748f66c5e212160f6b31fd8571` |
| 归档包 SHA-256 / 体积 | `be8bf9b7942006513579b0df1c619ca18d70f7379d4f50fb9ebd7ea306877e15` / `191,867` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.MaMi** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX.MaMi恶意程序向macOS系统钥匙串注入伪造根证书并篡改网络配置DNS服务器实施全局中间人劫持案]] |
| 归档内核心路径 | `MaMi/MaMi` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `browser_or_wallet_theft, dns_or_proxy_hijack, quarantine_bypass, screen_or_key_capture` |
| 本地实体归档路径（密码 `infect3d / infected`） | [MaMi.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5586be30d505216b/inner_extracted/5586be30_MaMi) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5586be30d505216b\inner_extracted\5586be30_MaMi`) |

## 2. 实测逆向证据与攻击手法剖析

- **根证书与 DNS 双重劫持链**：静态串直接检出 `Keychains/System.keychain`、多处 `"System Preferences"` 窗口坐标与界面操控语句（`"System Preferences" to friendBounds`），以及 `dns_or_proxy_hijack`（修改系统网络 DNS 服务器指向攻击者解析节点）。
- **截屏与隔离绕过并行**：同时命中 `screen_or_key_capture`、`browser_or_wallet_theft` 与 `quarantine_bypass`，在完成流量劫持后持续回传桌面截图与会话凭据。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 未签名 Mach-O 同时操作 `System.keychain`、`System Preferences` 界面边界、DNS 篡改与截屏 API | **直接命中** |
| `HSDR` | 强拦截未签名进程写入系统根证书存储、篡改全局 DNS 与捕获屏幕图像 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_root_ca_install`, `macos_dns_hijack`, `macos_screen_capture`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_system_preferences_automation`, `admin_elevation_for_network_config`
- **对抗规避手法（`evasion_techniques`）**：`quarantine_bypass`, `system_keychain_root_ca_injection`, `dns_server_tampering`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — MaMi 为未加壳 64 位 Mach-O，明文符号含 System.keychain、ASIHTTPRequest 钥匙串 API、launchd plist 模板与 xattr 路径，SG 可解析。
- **落盘二进制精确校验**：`SHA-256 = 5586be30d505216bdc912605481f9c8c7bfd52748f66c5e212160f6b31fd8571` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5586be30d505216b/inner_extracted/5586be30_MaMi)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：MaMi 为 565,673 字节的 64 位 Mach-O，明文符号集中于 /Library/Keychains/System[.]keychain、ASIHTTPRequest 钥匙串持久化 API、内嵌 launchd plist 模板与 /usr/bin/xattr 隔离属性清除，可静态确认“写系统钥匙串 + 常驻”的能力面。原报告的 DNS 劫持、System Preferences 窗口操控、CoreGraphics/ApplicationServices 链接与截屏能力在 ground_truth 中均无明文证据，应降级为待行为验证或删除。该样本静态可解析，SG/HSDR 分层成立；但“权限诱导”所依赖的提权/授权 UI 串未在本次字节中呈现，需在行为层补齐。

**本地磁盘实测证据锚点**：
- MaMi 为 565,673 字节的 64 位 Mach-O（魔数 cffaedfe，SHA-256 5586be30…）；zip 含 MaMi/MaMi 与 65 字节 readme.txt，后者指向 hxxps://objective-see[.]org/blog/blog_0x26[.]html。
- 静态串命中 /Library/Keychains/System[.]keychain、/usr/bin/xattr，以及含 %ProgramArguments%、StartInterval 的 launchd plist 模板（/bin/sh -c）。
- Objective-C 符号命中 ASIHTTPRequest 的 saveCredentialsToKeychain:/saveProxyCredentialsToKeychain:/useKeychainPersistence，并含 hxxp://cnn[.]com、hxxp://bbc[.]com 连通性探测串。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称 DNS 劫持、System Preferences 窗口坐标操控（“System Preferences” to friendBounds）、CoreGraphics/ApplicationServices 链接与截屏能力：ground_truth 均无对应明文串或链接信息，无法验证。
- 原报告静态命中标签 dns_or_proxy_hijack、screen_or_key_capture、browser_or_wallet_theft：ground_truth 仅有 System.keychain、ASIHTTPRequest 钥匙串 API、launchd plist 模板与 /usr/bin/xattr 支撑，其余应降级为待行为验证。
- 原报告称向 System.keychain 注入伪造根证书：字节仅证明以 System.keychain 为操作目标，未见证书文件或 security add-trusted-cert 等具体命令串。
- 原报告“无签名”与空 certs 兼容，但 CoreGraphics/ApplicationServices 链接声明缺少 load command 或符号支撑。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为4·设备控制级联自授权/防撤权`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑4（系统配置级自授权）：鸿蒙 PC 模拟应用以「安装组件/修复网络配置」名义索取管理员授权，随后向系统信任库装入自签根 CA（等价 System.keychain 根证书注入）、改写系统 DNS（等价 setDNSServers），并以截屏能力（CGWindowListCreateImage 等价）与剪贴板/事件注入持续控制设备
- **界面诱骗规格（UI 复现要素）**：载体：普通前台应用形态运行（无 LSUIElement 隐身标志），启动后借 NSAlert/系统授权框索取管理员密码，包装为「安装组件/修复系统网络配置」的必要步骤。[静态边界] deep_gt 可见 _OBJC_CLASS_$_NSAlert、_OBJC_CLASS_$_NSAppleScript、_OBJC_CLASS_$_NSTask，但弹窗逐字文案未出现在提取字符串中；[同族动态行为参考] 用户于系统授权框输入管理员密码后，恶意体完成根证书写入 System.keychain 与 DNS 篡改，此后全静默（仅截屏与信息回传）。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以普通 macOS 应用（MaMi）交付，用户主动安装并首次运行。
- Step 2 (身份伪装/绕过): 前台 App 形态且无 LSUIElement，避免后台隐身特征；用 SBSystemInfo 采集 OSBuild/序列号/MAC/HID 判断是否为分析环境，并移除 quarantine 属性降低 Gatekeeper 拦截（MD 记录的 xattr 清理，属行为层证据）。
- Step 3 (诱骗界面与交互): 经 NSAlert/NSAppleScript 触发管理员授权弹窗，宣称需授权以安装组件/修改网络配置，引导用户输入管理员密码。
- Step 4 (关键系统API/命令调用): 借管理员授权向 System.keychain 注入自签根 CA（Security.framework）以信任其 TLS 中间人证书；调用 +[SBSystemInfo setDNSServers:]/getDNSServers 篡改系统 DNS（SystemConfiguration），NSTask/NSAppleScript 执行命令，CGEventPost 注入键盘/鼠标事件。
- Step 5 (窃密/持久化/外传): 以 takeScreenshotAt:/_CGWindowListCreateImage 截屏、NSPasteboard 读剪贴板、采集系统指纹，经 C2 回传；launchd plist 持久化（MD attack_surface: launchd_plist_staging）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- +[SBSystemInfo getDNSServers]/setDNSServers:/getSerial/getEthernetMacAddress/getHID/getProcessList 等类方法（系统指纹采集与 DNS 读写）
- _CGWindowListCreateImage 与 objc 方法 takeScreenshotAt:/screens（截屏）
- _OBJC_CLASS_$_NSAlert、_OBJC_CLASS_$_NSAppleScript、_OBJC_CLASS_$_NSTask、_OBJC_CLASS_$_NSPasteboard 导入
- frameworks 含 Security、SystemConfiguration、IOKit、CoreGraphics，sym_count=2184、ncmds=27（系统级配置/信任 API 链接）

> **静态 vs 动态边界诚实声明**：SBSystemInfo 的 DNS 读写、截屏 API 与 NSAlert/NSAppleScript/NSTask 导入均由符号表直接证实；写 System.keychain 根证书的具体命令、证书主体与 C2 地址来自 MD/公开家族报告，未在提取字符串中直出，已按 [同族动态参考] 标注；AppleScript 脚本明文未静态还原。
<!-- HARMONYOS_REPRO_END -->
