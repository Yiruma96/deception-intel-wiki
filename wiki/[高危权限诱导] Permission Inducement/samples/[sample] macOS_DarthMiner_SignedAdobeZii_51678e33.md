---
title: "[sample] macOS_DarthMiner_SignedAdobeZii_51678e33（OSX.DarthMiner有效签名Fatih Eroglu伪装盗版激活器Adobe Zii.app：LSUIElement隐身+osascript拉载荷）"
category: 高危权限诱导
platform: macOS
family: OSX.DarthMiner
sha256: 51678e33f687bea9f4930599c5483a1b0dba74dc9511a740855a20abe07bcfdb
archive_sha256: f07c4344eb9dbec22c4ae3c571062628dec4afc45e654ca4002ac9feaa1662fd
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\51678e33f687bea9\\Application_Stub"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\DarthMiner.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["signed_automator_app_stub", "developer_id_signed_executable"]
coercion_mechanisms: ["unverified_crack_lure_context"]
evasion_techniques: ["valid_developer_id_signature", "automator_stub_no_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5 侧载包名冒充系统组件延迟突袭：侧载应用以盗版激活器名（Adobe Zii）伪装，bundle/签名标识冒充系统命名空间（macOS 侧 com.apple.automator.Adobe Zii → 鸿蒙侧仿系统组件前缀），配有效证书链通过安装校验；LSUIElement 等效无窗口后台驻留，延迟拉取二阶段载荷。"
---
# [sample] macOS_DarthMiner_SignedAdobeZii_51678e33（OSX.DarthMiner有效签名Fatih Eroglu伪装盗版激活器Adobe Zii.app：LSUIElement隐身+osascript拉载荷）

> **一句话画像**：持有有效个人苹果证书 **`Developer ID Application: Fatih Eroglu (3977268L2F)`** 的盗版设计工具投毒实样 `DarthMiner / Adobe Zii.app`（`com.apple.automator.Adobe Zii`，`LSUIElement=True`，79.8 KB）：以破解 Adobe 套件为诱饵，后台经 `osascript` 从 `ptpb[.]pw/jj9a` 动态拉取二阶段脚本植入流氓代理/根证书与挖矿模块。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `51678e33f687bea9f4930599c5483a1b0dba74dc9511a740855a20abe07bcfdb` |
| 归档包 SHA-256 | `f07c4344eb9dbec22c4ae3c571062628dec4afc45e654ca4002ac9feaa1662fd` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.DarthMiner` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `DarthMiner/Adobe Zii.app/Contents/MacOS/Application Stub` / `79,856` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Developer ID Application: Fatih Eroglu (3977268L2F)` (`id=com.apple.automator.Adobe Zii`) |
| Bundle ID / 名称 / 隐身标记 | `com.apple.automator.Adobe Zii` / `Adobe Zii` / `LSUIElement=True` |
| 静态高敏行为命中 | `osascript` |
| 本地解包实体路径 | [Application_Stub](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/51678e33f687bea9/Application_Stub) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\51678e33f687bea9\Application_Stub`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [DarthMiner.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/DarthMiner.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\DarthMiner.zip`) |
| 挂载主事件档案 | [[[事件] OSX DarthMiner伪装热门设计软件破解补丁诱导提权安装流氓根证书与挖矿模块案]] |

## 2. 实际攻击手法与静态逆向实证

- **盗版激活器 + 有效签名 + 剪贴板站拉取载荷**：利用设计师高频搜索的 `Adobe Zii` 诱骗放行，`HSDR` 监控 Automator 进程拉取外网文本管道执行即可一举截断。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_pirated_adobe_zii_trojan, macos_signed_automator_dropper`
  - 诱导/胁迫机制：`pirated_adobe_zii_crack_patcher_lure`
  - 规避与对抗特征：`valid_apple_developer_id_fatih_eroglu, lsuielement_true_com_apple_automator_wrapper, pastebin_ptpb_pw_remote_stage`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该 79,856 字节 Mach-O 实为 Automator 应用桩程序，bin_beh 仅命中 Apple 证书链/CRL/OCSP 与 plist DTD 等 URL，无恶意行为明文，SG 静态层无判定依据，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 51678e33f687bea9f4930599c5483a1b0dba74dc9511a740855a20abe07bcfdb` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/51678e33f687bea9/Application_Stub)

**实证复核摘要**：本地落盘为 79,856 字节 x86_64 Mach-O（magic cffaedfe…），SHA-256 与主载荷一致；签名链经 Apple CA 逐级验证至 Developer ID Application: Fatih Eroglu (3977268L2F)，属真实第三方开发者签名。但 bin_beh 仅命中 Apple CRL/OCSP 与 plist DTD 等证书链 URL，未出现 osascript、ptpb[.]pw、Pastebin 等 MD 所述恶意行为字符串；Automator 应用的恶意逻辑应位于本二进制之外的 workflow 资源，本次字节取证无法触达。故静态可证边界仅止于「有效签名的 Automator 桩程序」，SG 静态层不成立，须按不透明封装重写证据。

**本地磁盘实测证据锚点**：
- 实际落盘为 79,856 字节 Mach-O（magic cffaedfe07000001），SHA-256 51678e33f687bea9f4930599c5483a1b0dba74dc9511a740855a20abe07bcfdb 与主载荷一致。
- 签名链实测为 Apple Certification Authority → Developer ID Certification Authority → Developer ID Application: Fatih Eroglu (3977268L2F)。
- bin_beh 仅命中 hxxp://crl[.]apple[.]com/root[.]crl、hxxp://ocsp[.]apple[.]com/ocsp-devid01、hxxp://www[.]apple[.]com/appleca 等证书链 URL 及 plist DTD，未见 osascript、ptpb[.]pw 或 Pastebin 字符串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称静态命中 osascript 并经 ptpb[.]pw/jj9a 拉取二阶段，但 ground_truth 的 bin_beh 中不存在这些字符串，无法复核。
- MD 所列 Bundle ID com.apple.automator.Adobe Zii、LSUIElement=True 及包内路径 Adobe Zii.app 均未出现在 ground_truth 中。
- MD 将 SG 列入 solvable_layers，但该二进制仅含 Apple 证书链 URL、无恶意行为明文，SG 层不成立。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5 侧载包名冒充系统组件延迟突袭：侧载应用以盗版激活器名（Adobe Zii）伪装，bundle/签名标识冒充系统命名空间（macOS 侧 com.apple.automator.Adobe Zii → 鸿蒙侧仿系统组件前缀），配有效证书链通过安装校验；LSUIElement 等效无窗口后台驻留，延迟拉取二阶段载荷。
- **界面诱骗规格（UI 复现要素）**：【实测字节】应用名『Adobe Zii』（盗版 Adobe 激活器诱饵）；签名标识 signing_id=com.apple.automator.Adobe Zii 冒充 Apple Automator 命名空间；证书 Developer ID Application: Fatih Eroglu (3977268L2F) 为有效开发者签名。【档案/同族参考】pt_dossier 记录 has_lsuielement=true、MASQ_HIDDEN——运行后无 Dock 图标与主窗口，至多弹出 Automator 错误对话框（alertWithError/runModal 链）作障眼；界面伪装性主要来自签名与命名而非自绘窗口。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 盗版 Adobe 激活器（Adobe Zii crack）经社群/网盘分发，压缩包内 Application_Stub 即 Automator 应用主体。
- Step 2 (身份伪装/绕过): 有效 Developer ID 证书（Fatih Eroglu, 3977268L2F）签名 + 签名标识 com.apple.automator.Adobe Zii 冒充 Apple 命名空间，顺利通过 Gatekeeper 与用户信任；pt_dossier 命中 MASQ_HIDDEN（archive_name_match）。
- Step 3 (诱骗界面与交互): 【同族参考】LSUIElement 隐身无窗口后台运行；Automator 错误弹窗（NSAlert alertWithError/runModal）可作障眼，用户误以为激活器异常。
- Step 4 (关键系统API/命令调用): 静态实证 Automator 工作流执行链 runWorkflowAtPath:withInput:error:、runWorkflowWithInput:error:、launchApplicationAtURL:options:configuration:error:（NSWorkspace 启动器）；【同族参考】workflow 内嵌 osascript/shell 下载二阶段。
- Step 5 (窃密/持久化/外传): 【同族参考·Malwarebytes 家族分析】下载 Empyre Python 后门 + XMRig 挖矿模块，经 LaunchAgent 持久化并延迟激活。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- code_sig.signing_id = com.apple.automator.Adobe Zii（冒充 Apple 命名空间），certs = Developer ID Application: Fatih Eroglu (3977268L2F)，signed=true
- api_symbols: _OBJC_CLASS_$_NSAlert、_OBJC_CLASS_$_NSWorkspace；objc_methods 含 runWorkflowAtPath:withInput:error:、runWorkflowWithInput:error:、loadWorkflowAtPath:error:
- pt_dossier(OS-032, archive_name_match): has_lsuielement=true、has_system_masquerade=true、detected_static_signals=[MASQ_HIDDEN]

> **静态 vs 动态边界诚实声明**：有效 Developer ID 签名、冒充 Apple 的签名标识与 Automator 方法链为字节级实证；载荷下载地址、osascript 命令与挖矿模块因 Application Stub 无明文行为字符串（high_value_strings/urls 均为空），以 [同族参考] DarthMiner 公开分析补齐。
<!-- HARMONYOS_REPRO_END -->
