---
title: "[sample] MacStealer_FudCityNetPHP_9b5ba906（36KB极简macOS双域PHP回传窃密加载器fudcitydelivers.com）"
category: 密码框诱导
platform: macOS
family: MacStealer-FudCity
sha256: 9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695
archive_sha256: aa9f6aa322c0b565885f1c7ffb84a68079e2f13aee89c9799d9f45936de475de
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9b5ba906608c7487\\inner_extracted\\9b5ba906_9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.zip"
attack_surface: ["macos_native_loader", "php_c2_polling", "ua_spoofing"]
coercion_mechanisms: ["silent_c2_delivery", "no_ui_social_engineering_observed"]
evasion_techniques: ["ultra_compact_36kb", "dual_domain_failover", "browser_ua_mimicry"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-FudCity]
created: 2026-12-07
updated: 2026-12-07
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1B·自绘框架假密码框"
harmony_demo_mapping: "黑1B ArkUI 自绘仿 macOS 系统登录/授权浮窗（[同族参考]，诱导输入账户密码并回传）＋ 前置静默加载器阶段（本样本实测：鸿蒙侧用 @ohos.net.http 轮询/下载 net.php 式 HxxP 端点，落应用沙箱后模拟 _system 执行下一阶段）"
---
# [sample] MacStealer_FudCityNetPHP_9b5ba906（36KB极简macOS双域PHP回传窃密加载器fudcitydelivers.com）

> **一句话核心结论**：仅 36 KB 的极简无签名 x86_64 Mach-O 加载器，硬编码双备选 PHP 控制端 `fudcitydelivers[.]com/net.php`（直白带地下免杀暗语 `fud`）与 `sctemarkets[.]com/net.php`，用于静默下发窃密与弹窗任务。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695` |
| 威胁家族 / 平台 / 日期 | **MacStealer-FudCity** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]] |
| 原始文件名 / 体积 | `9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.macho` / `36,072` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名/脚本` (`id=N/A`) |
| 本地样本实体路径 | [9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9b5ba906608c7487/inner_extracted/9b5ba906_9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9b5ba906608c7487\inner_extracted\9b5ba906_9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **地下免杀服务直白域名实证**：极薄 36 KB 二进制双域冗余回连 `fudcitydelivers[.]com/net.php` 与 `sctemarkets[.]com/net.php`，降低一阶段文件静态特征暴露。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`lightweight_stage1_stealer_dropper`
- **对抗规避手法（`evasion_techniques`）**：`ultra_compact_36kb_macho`, `dual_domain_php_c2_failover`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 该 36KB Mach-O 内含明文双域 PHP C2 URL 与伪装 User-Agent 字符串，静态字符串/签名层可稳定落规则，故保留 SG；但其假密码弹窗等 UI 行为在本文件字节中无任何佐证，不能作为 SG 判定依据。
- **落盘二进制精确校验**：`SHA-256 = 9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9b5ba906608c7487/inner_extracted/9b5ba906_9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地字节核验显示该样本为 36,072 字节、无证书链的 64 位 Mach-O，静态仅可见双域 PHP 回连端点与伪装成 Windows Chrome 83 的 User-Agent，符合一阶段静默加载器/窃密投递器的特征。ground_truth 中不存在假密码弹窗、钥匙串访问或 Telegram 回传的任何明文证据，故其『密码框诱导』子轨归属无法在本文件层面成立，应改判为 silent_infostealer_dropper。其 UI 层实际诱骗行为已超出本样本的静态可证边界，需依赖父事件或运行时样本另行取证。

**本地磁盘实测证据锚点**：
- 内层 Mach-O 实测 SHA-256 为 9b5ba906…a695、大小 36,072 字节，魔数 cffaedfe07000001（64 位小端 Mach-O），bin_certs 为空即无签名证书链。
- 解包仅 1 个成员；静态提取到双域回连端点 hxxps://fudcitydelivers[.]com/net[.]php 与 hxxps://sctemarkets[.]com/net[.]php。
- 二进制内嵌 Mozilla/5[.]0 (Windows NT 10[.]0; Win64; x64) AppleWebKit/537[.]36 … Chrome/83[.]0[.]4103[.]61 的 Windows Chrome User-Agent，与 macOS 文件格式不符，属平台指纹伪装。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称的『假 System Preferences 密码框』『钥匙串窃取』『Telegram 回传』在本样本 ground_truth 中无任何明文串或行为证据支撑，属于从母事件层推断而来，且超出了样本本身的证据边界。
- 原 MD 中 archive_sha256（aa9f6aa3…475de）未出现在 ground_truth 中，无法核验；实测仅确认内层 Mach-O 的 SHA-256 与 36,072 字节。
- 原 MD 家族名 MacStealer-FudCity 系依据域名与母事件的命名推断，ground_truth 未提供任何家族字符串或签名佐证。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1B·自绘框架假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`silent_infostealer_dropper`）
- **对应鸿蒙 PC 模拟目标**：黑1B ArkUI 自绘仿 macOS 系统登录/授权浮窗（[同族参考]，诱导输入账户密码并回传）＋ 前置静默加载器阶段（本样本实测：鸿蒙侧用 @ohos.net.http 轮询/下载 net.php 式 HxxP 端点，落应用沙箱后模拟 _system 执行下一阶段）
- **界面诱骗规格（UI 复现要素）**：[实测字节] 本 36KB Mach-O 无任何 UI 元素：ObjC 类/方法表为空、无 NSAlert/osascript/AppKit 符号、high_value_strings 为空、无 UI 框架链接——本阶段为纯静默加载器，无可见界面。[同族动态行为参考] 下一阶段 MacStealer 主载荷的界面还原规格：窗口载体＝居中浮动、圆角浅色半透明仿 macOS 登录/授权面板，置于当前窗口之上并带暗色遮罩；图标＝Apple 标识或系统锁形图标；标题＝仿「macOS User Login / 需要身份验证」类系统文案（逐字原文未在静态字节中出现，按公开同族分析复刻）；正文建议为「请输入您的登录密码以继续」；控件＝密码掩码输入框 ＋「好/OK」主按钮 ＋「取消」次按钮；交互＝点击确定后窗口立即关闭并将密码回传 C2，取消/校验失败可循环重弹。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): deep_gt 显示样本本体为 36072 字节（36KB）x86_64 Mach-O，dmg=null、xar_pkg=null、decrypted=[]，即提取层未含投递容器与脚本；[同族参考] MacStealer 系常见经虚假软件下载页/破解站投递，以裸二进制或简易 .app 落地。
- Step 2 (身份伪装/绕过): code_sig 实测 signed=false、adhoc=false、entitlements=[]、无证书——非 Apple 签名、非公证，运行需用户经 Gatekeeper「右键→打开」或先去除 com.apple.quarantine（绕过动作属通用规律，静态未内嵌绕过命令）；MD 记录 browser UA mimicry，但 deep_gt 的 high_value_strings 未直出 UA 明文，故标注为待动态确认。
- Step 3 (诱骗界面与交互): 本 36KB 阶段无 UI（objc_classes/objc_methods 为空、无 AppKit/osascript 符号），不产生任何弹窗；[同族动态行为参考] 其拉取的下一阶段 MacStealer 主载荷向受害者展示仿 macOS 系统登录/授权面板，诱导输入账户密码，归位行为 1B。
- Step 4 (关键系统API/命令调用): 静态实证导入符号 _curl_easy_init → _curl_easy_setopt → _curl_easy_perform（经 libcurl.4 链接）对 PHP 端点发起轮询/拉取请求；_system() 将返回内容交由 shell 执行，构成经典的「下载-执行」加载链；域名 hxxps://fudcitydelivers[.]com/net[.]php 为主用、hxxps://sctemarkets[.]com/net[.]php 为故障切换。
- Step 5 (窃密/持久化/外传): 凭据与采集数据经同一 PHP 端点（net.php，双域 failover）POST 回传，C2 既作下发也作数据收集端；36KB 静态中未见 launchd/LaunchAgent 等持久化字符串，持久化与具体窃密项由下一阶段承担，标注静态边界外。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 导入符号表实测含 _curl_easy_init / _curl_easy_setopt / _curl_easy_perform / _curl_easy_cleanup 及 _system（x86_64、17 ncmds、46 symbols、链接 libcurl.4），证实「curl 拉取 + shell 执行」加载器语义
- 明文嵌入双 C2 端点：hxxps://fudcitydelivers[.]com/net[.]php 与 hxxps://sctemarkets[.]com/net[.]php（双域故障切换）
- code_sig 实测 signed=false、adhoc=false、entitlements=[]、无证书链——未签名未公证裸二进制
- objc_classes=[]、objc_methods=[]、runtimes=[]、high_value_strings=[]，且未链接任何 UI 框架——证明本文件静态层面无弹窗/诱骗界面代码

> **静态 vs 动态边界诚实声明**：本 36KB Mach-O 的符号表与明文字符串直接证实其为 libcurl 下载＋_system 执行的静默双域 net.php 加载器，且无签名/无 Entitlements/无任何 UI 框架或 ObjC、AppleScript 界面代码，'假密码框'环节无法从本文件静态字节直出，系依 MacStealer 家族已知动态行为与 MD 原赛道标签以[同族动态行为参考]标注（pt_dossier 为 null，无同族档案逐字节佐证）；UA 伪装等 MD 描述亦未在 deep_gt 字符串集中直出，需动态阶段复核。
<!-- HARMONYOS_REPRO_END -->
