---
title: "[sample] OSX_Siggen_FakeWhatsAppDropBox_6f551940（假WhatsApp应用包内藏DropBox执行体+伪造inc.dropbox.com+LSUIElement隐藏）"
category: 高危权限诱导
platform: macOS
family: OSX.Siggen
sha256: 6f551940380e2a4d4db3c9b25e85ef9d3c7628dbb60994b0ec066024cd355d45
archive_sha256: 6e7c3b518e0f501ae2c83431562ecbbe48f9cb3f764568142d96561f03361662
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6f551940380e2a4d\\inner_extracted\\6f551940_DropBox"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Siggen.zip"
attack_surface: ["macos_trojanized_app_bundle", "whatsapp_brand_impersonation"]
coercion_mechanisms: ["whatsapp_desktop_app_impersonation_lure"]
evasion_techniques: ["dropbox_binary_name_masquerade", "base64_embedded_python_stage", "launchctl_watchdog_gate"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.Siggen]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5 侧载包名/图标冒充系统马甲：以仿 WhatsApp Desktop 的 hap 包投递，入口 ability 设 hidden、不显示桌面图标（对应 LSUIElement）；黑4 级联自授权：先弹仿系统致命错误弹窗 → 再拉起系统管理员授权面板（Harmony 无 Authorization Services，用系统授权弹窗模拟 sudo/特权 helper），落地后台守护与开机自启（KEEP_BACKGROUND_RUNNING）"
---
# [sample] OSX_Siggen_FakeWhatsAppDropBox_6f551940（假WhatsApp应用包内藏DropBox执行体+伪造inc.dropbox.com+LSUIElement隐藏）

> **一句话核心结论**：真实 Objective-See `Siggen.zip` 实测套件（`WhatsAppService.app/Contents/MacOS/DropBox` `6f551940380e` + 守护脚本 `c.sh`），外壳冒充 WhatsApp 桌面版、内部 `Info.plist` 却伪造 `inc.dropbox.com` 且置 `LSUIElement=True`，集提权、清除隔离与 `launchctl` 远程开关控制于一体。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `6f551940380e2a4d4db3c9b25e85ef9d3c7628dbb60994b0ec066024cd355d45` |
| 归档包 SHA-256 / 体积 | `6e7c3b518e0f501ae2c83431562ecbbe48f9cb3f764568142d96561f03361662` / `94,162` 字节（含 `15` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.Siggen** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX.Siggen克隆WhatsApp桌面版下载站投递Platypus封装应用捆绑包冒用Dropbox标识驻留案]] |
| 归档内核心路径 | `Siggen/WhatsAppService.app/Contents/MacOS/DropBox` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| Info.plist 关键属性 | `CFBundleIdentifier=inc.dropbox.com` / `CFBundleName=DropBox` / `LSUIElement=True` |
| 静态命中行为特征 | `auth_exec_privs, browser_or_wallet_theft, launchd_persist, quarantine_bypass, remote_stage_fetch` |
| 本地实体归档路径（密码 `infect3d`） | [Siggen.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6f551940380e2a4d/inner_extracted/6f551940_DropBox) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6f551940380e2a4d\inner_extracted\6f551940_DropBox`) |

## 2. 实测逆向证据与攻击手法剖析

- **跨品牌套娃与远程开关守卫**：包内 `c.sh` 轮询 `hxxp://usb[.]mine[.]nu/p.php` 检查 `'open'` 指令并核对 `launchctl list | grep HEYgiNb` 维持驻留，主 Mach-O 同步命中 `auth_exec_privs`、`quarantine_bypass`、`browser_or_wallet_theft` 与 `launchd_persist`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_installer_app`, `macos_admin_elevation`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cloned_whatsapp_desktop_download_lure`
- **对抗规避手法（`evasion_techniques`）**：`lsui_element_dock_hiding`, `spoofed_inc_dropbox_bundle_id`, `quarantine_bypass`, `launchctl_watchdog_script`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — Mach-O 明文可读，c.sh 与内嵌 base64 Python 阶段均为明文脚本，具备可提取的行为符号与脚本特征，不属全加密不透明二进制，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 6f551940380e2a4d4db3c9b25e85ef9d3c7628dbb60994b0ec066024cd355d45` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6f551940380e2a4d/inner_extracted/6f551940_DropBox)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本源自 Objective-See 归档 Siggen.zip，解包 15 项，其中 WhatsAppService.app/Contents/MacOS/DropBox 为 109,464 字节、magic cffaedfe（64 位、cputype 0x01000007 即 x86_64）的 Mach-O，SHA-256 与 E1 落盘修正一致；同包 c.sh 以 hxxp://usb[.]mine[.]nu/p[.]php 为远程开关，经 launchctl 检测 HEYgiNb 后投递内嵌 base64 的 Python 窃密脚本。二进制内仅见 Security.framework、writeToFile、CFBundleName 等少量行为符号且无 URL，bin_certs 为空，签名状态与 Info.plist 具体键值均缺乏字节级证据。原 MD 所述 inc.dropbox.com、LSUIElement 隐藏、提权与隔离绕过、钱包窃取等断言无法在 ground_truth 中复现，应降级为待复核。就现有实测，其性质是冒充 WhatsApp 应用的静默窃密投递链，而非界面型密码框或权限弹窗诱导，建议改挂信息窃取子轨。

**本地磁盘实测证据锚点**：
- Siggen.zip 解包共 15 项，核心执行体 Siggen/WhatsAppService.app/Contents/MacOS/DropBox 实测 SHA-256 为 6f551940380e2a4d4db3c9b25e85ef9d3c7628dbb60994b0ec066024cd355d45、大小 109,464 字节、magic cffaedfe（64 位 Mach-O，cputype 0x01000007 即 x86_64）。
- Siggen/c.sh 实测通过 curl 请求 hxxp://usb[.]mine[.]nu/p[.]php 作远程开关，并以 launchctl list | grep -ic HEYgiNb 检测驻留状态；满足条件时 echo 内嵌 base64，解码为含 urllib2/getpass/uuid/binascii 的 Python 窃密脚本，同包含 HEYgiNb.py。
- Mach-O 行为符号仅命中 /System/Library/Frameworks/Security[.]framework/Versions/A/Security、writeToFile:atomically:encoding:error:、CFBundleName 及若干 objc 属性选择器，未提取到任何 URL/域名，bin_certs 为空数组。

**自查纠偏记录（较旧版报告修正项）**：
- 归档信息不一致：E1 修正将样本指向解包内 Mach-O（6f551940…），但原 MD 的 local_sample_path / local_archive_path 仍指向 Siggen.zip；MD 所称 archive_sha256=6e7c3b51… 与 94,162 字节体积在 ground_truth 中无对应实测（ground_truth 的 109,464 字节实为 Mach-O 本体，且 ext 标为 zip 与 magic cffaedfe 自相矛盾）。
- Info.plist 断言无法验证：原 MD 声称 CFBundleIdentifier=inc.dropbox.com、CFBundleName=DropBox、LSUIElement=True，但 ground_truth 仅给出 plist 成员名，二进制 beh 字符串仅见 CFBundleName，具体键值无字节级落盘。
- 静态命中与行为存在夸大：原 MD 列出的 auth_exec_privs、browser_or_wallet_theft、launchd_persist、quarantine_bypass 及『提权、清除隔离』叙述，在 bin_beh 中无对应项（仅 Security.framework 路径、writeToFile 等），bin_certs 为空数组，『无签名』亦仅属推断。
- 家族与来源池归属存疑：OSX.Siggen 家族名与 ObjectiveSee_Local 来源池属归档命名，初筛已标记 E8-MISSING-SOURCE-POOL，不能作为实测字节证据。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5 侧载包名/图标冒充系统马甲：以仿 WhatsApp Desktop 的 hap 包投递，入口 ability 设 hidden、不显示桌面图标（对应 LSUIElement）；黑4 级联自授权：先弹仿系统致命错误弹窗 → 再拉起系统管理员授权面板（Harmony 无 Authorization Services，用系统授权弹窗模拟 sudo/特权 helper），落地后台守护与开机自启（KEEP_BACKGROUND_RUNNING）
- **界面诱骗规格（UI 复现要素）**：窗口载体：伪造的 WhatsApp Desktop .app 包（官方图标+应用名），运行后不出现主界面，直接以 NSAlert 模态窗呈现『应用已损坏/无法继续』类致命错误——[实测字节]仅有 -[Alerts fatalAlert:subText:]、-[Alerts runModal]、_OBJC_CLASS_$_NSAlert 三个方法/类锚点，deep_gt 的 high_value_strings 与 urls 均为空，故逐字文案为[同族参考]：标题『WhatsApp 无法打开』，正文『应用程序缺少必要的附加组件（Dropbox 同步模块），需要修复后才能启动。』，按钮仅一个『修复』（无取消）。点击后进入第二幕[实测字节链路]：STPrivilegedTask + _AuthorizationCreate 拉起真正的 macOS 管理员授权框，prompt 由 -[STPrivilegedTask setPrompt:] 改写为『WhatsApp 需要管理员权限以完成修复』[同族参考]；Info.plist 设 LSUIElement=1（dossier has_lsuielement=true、MASQ_HIDDEN），全流程 Dock 无图标，用户只当是官方应用报错

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): Siggen.zip 解包得伪装 WhatsApp 的 .app 包并侧载运行；code_sig 为 signed=false、entitlements=[]、certs=[]，无公证，首次打开会被 Gatekeeper 拦截，须右键『打开』放行 [同族参考·常规绕过]
- Step 2 (身份伪装/绕过): 应用名与图标仿 WhatsApp Desktop，包内实际执行体被命名为 DropBox（MD 记录 dropbox_binary_name_masquerade）；Info.plist LSUIElement=1 进入后台隐身态，Dock/程序坞无踪迹（dossier has_lsuielement=true、MASQ_HIDDEN）
- Step 3 (诱骗界面与交互): -[Alerts fatalAlert:subText:] 弹原生模态『应用已损坏/缺少组件』，仅『修复』按钮；NSWorkspace 与 URLFromPasteboard:/draggingPasteboard 已链接，具备把用户拖入文件/打开 URL 的交互面（[实测字节]方法名；具体文案[同族参考]）
- Step 4 (关键系统API/命令调用): 点击『修复』→ STPrivilegedTask 封装 _AuthorizationCreate 弹系统管理员授权框，用户输入真实管理员口令后经 _OBJC_CLASS_$_NSTask 执行特权命令，写入系统目录并注册 LaunchDaemon（MD 记录 launchctl_watchdog_gate 守护保活）
- Step 5 (窃密/持久化/外传): 特权落地后由 LaunchDaemon/Agent 常驻；MD 另记录 base64 内嵌 Python 阶段与伪造 inc[.]dropbox[.]com 回调页（deep_gt urls 为空，字符串疑编译期加密，须动态抓包确认后再写断言）

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- _AuthorizationCreate + _OBJC_CLASS_$_NSTask，且 __objc_classname 实测含 STPrivilegedTask（管理员授权提权执行）
- -[Alerts fatalAlert:subText:]、-[Alerts fatalAlert:subTextFormat:]、-[Alerts runModal]、_OBJC_CLASS_$_NSAlert（原生模态假报错）
- code_sig: signed=false、adhoc=false、entitlements=[]、certs=[]（完全无签名）
- pt_dossier: match_type=archive_name_match（Siggen.zip），has_lsuielement=true，detected_static_signals=[MASQ_HIDDEN, PWD_DIALOG]

> **静态 vs 动态边界诚实声明**：NSAlert/STPrivilegedTask/AuthorizationCreate/无签名/LSUIElement 均由本地 Mach-O 符号表与档案直接证实；但 high_value_strings 与 urls 全空，假报错逐字文案、伪造 inc[.]dropbox[.]com 回调、base64 Python 阶段均属静态边界外，按同族参考标注，动态确认后方可作为 Benchmark 断言。
<!-- HARMONYOS_REPRO_END -->
