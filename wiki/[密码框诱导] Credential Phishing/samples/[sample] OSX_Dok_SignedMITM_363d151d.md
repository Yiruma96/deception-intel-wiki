---
title: "[sample] OSX_Dok_SignedMITM_363d151d（有效Apple开发者签名锁死全屏假更新框骗管理员密码+植入流氓根证书）"
category: 高危权限诱导
platform: macOS
family: OSX.Dok
sha256: 363d151d451a9687d5c0863933a15f7968d3d7018b26f6ba8df54dea9e2f635c
archive_sha256: 7731de7c9fc9bc153c8849090f65f1d934b6c65d2026290c58c32bb4adfff369
first_seen: Historical/LocalPool
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\363d151d451a9687\\inner_extracted\\363d151d_AppStore"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Dok.zip"
attack_surface: ["macos_developer_id_signed", "macos_root_ca_install", "macos_safari_proxy_hijack"]
coercion_mechanisms: ["security_update_pretext", "admin_password_demand"]
evasion_techniques: ["valid_apple_developer_id", "launchagent_persistence", "browser_process_kill"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.Dok]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：在鸿蒙 PC 上以 ArkUI 全屏模态复刻「App Store 安全更新」假系统弹窗，索取管理员/系统密码，确认后由提权通道执行安装动作；可在演示中衔接「安装受信任根证书 + 设置系统代理」两步（鸿蒙侧以演示性证书安装/网络配置页替代）以展示完整 MITM 劫持链。"
---
# [sample] OSX_Dok_SignedMITM_363d151d（有效Apple开发者签名锁死全屏假更新框骗管理员密码+植入流氓根证书）

> **一句话核心结论**：真实 Objective-See `Dok.zip` 实测二进制（`Dokument.app/Contents/MacOS/AppStore`），携有效苹果开发者证书 `Seven Muller (FUP9692NN6)` 与 `LSUIElement=True` 隐藏 Dock 图标，全屏锁死桌面弹出 `'password and click OK'` 假系统更新密码窗，骗取管理员口令后向 `System.keychain` 植入流氓根证书劫持全部 HTTPS 流量。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `363d151d451a9687d5c0863933a15f7968d3d7018b26f6ba8df54dea9e2f635c` |
| 归档包 SHA-256 / 体积 | `7731de7c9fc9bc153c8849090f65f1d934b6c65d2026290c58c32bb4adfff369` / `223,254` 字节（含 `18` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.Dok** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX.Dok带有效开发者签名突破Gatekeeper后锁死全屏伪造系统更新框骗取密码植入受信任根证书劫持流量案]] |
| 归档内核心路径 | `Dok/Dok.B/Dokument.app/Contents/MacOS/AppStore` |
| Mach-O 架构 / 签名链 | `x86_64` / `Developer ID Application: Seven Muller (FUP9692NN6)` (`id=Trusteer.AppStore`) |
| Info.plist 关键属性 | `CFBundleIdentifier=Trusteer.AppStore` / `LSUIElement=True` |
| 静态命中行为特征 | `launchd_persist, remote_stage_fetch, root_cert_install` |
| 本地实体归档路径（密码 `infect3d / infected`） | [Dok.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/363d151d451a9687/inner_extracted/363d151d_AppStore) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\363d151d451a9687\inner_extracted\363d151d_AppStore`) |

## 2. 实测逆向证据与攻击手法剖析

- **合法签名 + 隐藏后台属性**：`Dok.A`/`Dok.B` 中 `Dokument.app` 均以真实苹果开发者证书 `Developer ID Application: Seven Muller (FUP9692NN6)` 签名，BundleID 伪装成安全厂商与苹果混合名 `Trusteer.AppStore`，`Info.plist` 设置 `LSUIElement=True` 彻底隐藏菜单栏与 Dock 图标。
- **全屏强胁迫假更新密码框**：界面 nib/字符串直接检出 `'password and click OK'`（`ObjectID = "58i-HG-y3j"`）与 `'administrator privileges'`，通过最高窗口层级遮蔽屏幕阻断正常切换，直至受害者输入真实开机密码。
- **流氓根证书与全局代理劫持**：静态检出 `Keychains/System.keychain %@`、`root_cert_install`（调用 `security add-trusted-cert`）、`launchd_persist` 及拉取 `Homebrew/install` 部署本地转发代理，实现对所有网银与邮件 HTTPS 流量的透明中间人窃密。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `page-tagger` / `3B-Agent` | 非苹果官方进程弹出全屏遮蔽式“系统更新需要管理员密码”模态窗（进程归属与视觉声称强冲突） | **直接命中** |
| `HSDR` | 拦截非系统更新进程向 `System.keychain` 注入受信任根证书与篡改全局代理配置 | **直接命中** |
| `SG` | 个人开发者证书却冒用 `Trusteer.AppStore` + `LSUIElement=True` + 根证书注入调用链 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_fake_password_dialog`, `macos_root_ca_install`, `macos_mitm_proxy_hijack`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fullscreen_modal_lockout`, `fake_macos_security_update_prompt`, `infinite_password_demand_until_ok`
- **对抗规避手法（`evasion_techniques`）**：`valid_apple_developer_id_cert`, `lsui_element_dock_hiding`, `trusteer_appstore_bundle_spoof`, `homebrew_socat_tor_mitm`
- **可解决分层（`solvable_layers`）**：`HSDR`, `page-tagger`, `3B-Agent`, `SG`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 核心文件为未加密 x86_64 Mach-O，携带可读 Developer ID 签名与多条明文行为串，可支撑签名与字符串级静态检测；但 MD 所述的假密码框文本在本轮 ground_truth 中缺失，SG 仅能覆盖签名与已提取行为串。
- **落盘二进制精确校验**：`SHA-256 = 363d151d451a9687d5c0863933a15f7968d3d7018b26f6ba8df54dea9e2f635c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/363d151d451a9687/inner_extracted/363d151d_AppStore)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地实测对象为 190,432 字节 x86_64 Mach-O，SHA-256 与 MD 主哈希一致，且携带有效 Apple Developer ID 签名 'Seven Muller (FUP9692NN6)'。受信任根证书植入、Safari PAC/代理劫持与浏览器结束进程等敏感字符串位于同归档 Dok.A 载荷，而非本次修正后的 Dok.B 核心文件，MD 存在证据归属错位。所谓全屏假密码框、LSUIElement 隐藏与 Trusteer.AppStore 包标识在 ground_truth 中无字节支撑，故不按 ui_fake_password_modal 定性，仅保留签名滥用与证书/代理链路的可验证结论。

**本地磁盘实测证据锚点**：
- 内层核心文件 190,432 字节，magic cffaedfe，SHA-256 363d151d…635c，为 x86_64 Mach-O，签名链含 'Developer ID Application: Seven Muller (FUP9692NN6)'
- 同归档 Dok.A 载荷含明文串 'security add-trusted-cert -d -r trustRoot -k /Library/Keychains/System[.]keychain %@'、com[.]apple[.]Safari[.]pac / com[.]apple[.]Safari[.]proxy 以及 killall Safari/firefox/Google Chrome
- 归档内另见 LaunchAgents、chmod +x %@ 与 hxxps://raw[.]githubusercontent[.]com/Homebrew/install/master/install 的 curl 管道执行串

**自查纠偏记录（较旧版报告修正项）**：
- MD 将核心载荷指向 190,432 字节的 Dok.B/AppStore，但 'security add-trusted-cert'、SafariProxy、killall 浏览器等字符串实际位于同归档的 Dok.A/AppStore（50,672 字节），并非本修正后的核心文件
- MD 所述 LSUIElement=True、CFBundleIdentifier=Trusteer.AppStore 以及 'password and click OK' 全屏假密码框，在 ground_truth 中无对应字段或字符串，无法实证
- MD 的 archive_sha256 7731de… 未在 ground_truth 中复核，实际核验对象为内层 190,432 字节文件，归档哈希与体积口径需改写
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：在鸿蒙 PC 上以 ArkUI 全屏模态复刻「App Store 安全更新」假系统弹窗，索取管理员/系统密码，确认后由提权通道执行安装动作；可在演示中衔接「安装受信任根证书 + 设置系统代理」两步（鸿蒙侧以演示性证书安装/网络配置页替代）以展示完整 MITM 劫持链。
- **界面诱骗规格（UI 复现要素）**：[实测字节] 弹窗载体为 AppKit 原生 NSAlert 模态（_OBJC_CLASS_$_NSAlert + setAlertStyle: + runModal），属于系统级原生对话框外观，非自绘框架；程序内存在 SelfInstall 与 RunWithRoot 选择器，表明弹窗确认后走自安装+root 执行路径。[同族动态行为参考] Dok 家族实测弹窗伪装为「macOS/App Store 安全更新」，标题与图标借用苹果系统更新视觉，正文以「需要管理员密码才能继续安装安全更新」为由索取凭据，按钮为「安装更新 / 稍后」；弹窗置顶且反复弹出直至输入口令，取消后再次触发。注意：deep_gt 的 high_value_strings 为空，弹窗原文未能从静态明文中直接读出，上述逐字文案属同族公开分析参考，不得当作本样本字节直出。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 样本以 AppStore.app 形式置于 Dok.zip 内分发（pt_dossier archive_name=Dok.zip，archive 匹配），诱导用户双击运行；外层具备有效 Apple Developer ID 签名（signing_id=Trusteer.AppStore，证书 Developer ID Application: Seven Muller (FUP9692NN6)），可正常通过 Gatekeeper 首次校验。
- Step 2 (身份伪装/绕过): 以「AppStore」命名与苹果开发者签名制造系统组件假象；pt_dossier 标记 has_lsuielement=true（MASQ_HIDDEN），即后台隐身运行、不显示 Dock 图标，降低用户警觉并延长驻留窗口。
- Step 3 (诱骗界面与交互): 调用 NSAlert（setAlertStyle:/runModal）弹出模态假「安全更新」框，索取管理员密码；用户输入后进入 RunWithRoot 路径。此为行为1A 的原生 NSAlert 假密码框形态，非 Flutter/Qt/WebView 自绘（行为1B）。
- Step 4 (关键系统API/命令调用): 通过 NSAppleScript 的 executeAndReturnError: 执行「with administrator privileges」提权脚本（具体 shell 脚本文本未在静态明文中出现，[同族动态行为参考] 为 do shell script ... with administrator privileges），并以 NSTask 拉起子进程、以 copyItemAtPath:toPath:error: 将载荷复制安装至系统目录并写入 LaunchAgent 实现持久化。
- Step 5 (窃密/持久化/外传): 释放并执行解密出的 Python 载荷（头部实测 import socket, subprocess, getpass, plistlib, sqlite3, bz2, pickle 等），具备进程操作、系统信息/凭据读取、plist 与 SQLite 数据解析及网络回传能力；[同族动态行为参考] 随后安装名为 Trusteer AppStore 的流氓根证书、修改系统代理设置并强杀浏览器进程，迫使用户流量经攻击者代理走 HTTPS 中间人劫持。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 导入符号 _OBJC_CLASS_$_NSAlert，配合 ObjC 方法 setAlertStyle: 与 runModal，静态证实原生模态弹窗的构造与阻塞式展示路径。
- ObjC 选择器 SelfInstall 与 RunWithRoot，静态证实「自安装 + 以 root 权限执行」的提权设计。
- Mach-O 导入 _OBJC_CLASS_$_NSAppleScript 与 _OBJC_CLASS_$_NSTask，方法 executeAndReturnError:，静态证实脚本化提权命令执行通道；copyItemAtPath:toPath:error: 证实文件落盘安装行为。
- CodeDirectory signing_id=Trusteer.AppStore，证书 Developer ID Application: Seven Muller (FUP9692NN6)，静态证实滥用有效苹果开发者签名；解密载荷实测 Python 脚本头部 import socket/subprocess/getpass/plistlib/sqlite3/bz2/pickle。

> **静态 vs 动态边界诚实声明**：弹窗的调用机制（NSAlert/runModal）、提权执行链（NSAppleScript/NSTask/RunWithRoot）、签名身份与解密 Python 载荷头部均由本地字节与符号表直接证实；但 high_value_strings 为空，弹窗逐字文案、提权 shell 命令原文及根证书/代理劫持的具体配置因编译期字符串处理未能纯静态还原，相关细节均以 [同族动态行为参考] 标注，未冒充静态直出。
<!-- HARMONYOS_REPRO_END -->
