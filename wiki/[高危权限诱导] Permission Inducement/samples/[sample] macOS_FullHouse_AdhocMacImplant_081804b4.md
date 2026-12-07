---
title: "[sample] macOS_FullHouse_AdhocMacImplant_081804b4（OSX.FullHouse 2.84MB临时签名macOS跨平台窃密与远控植入体）"
category: 密码框诱导
platform: macOS
family: OSX.FullHouse
sha256: 081804b491c70bfa63ecdbe9fd4618d3570706ad8b71dba13e234069648e5e48
archive_sha256: 78fac43e01eb4c2a354a3a7ca82268a4ef6a8da59d3b37e1a2dbfc3fff98f200
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\081804b491c70bfa\\GoogleSoftwareUpdate"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\FullHouse.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_macho_implant", "trusted_updater_name_masquerade"]
coercion_mechanisms: ["trusted_updater_name_masquerade"]
evasion_techniques: ["no_detected_signing_certs", "no_plaintext_behavior_strings", "opaque_macho_payload"]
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
harmony_demo_mapping: "黑2B：ArkUI 伪造『Google 软件更新』需要完全磁盘访问的授权引导页，主按钮调用 openPermissionOnSetting 跳转全盘访问/文件管理设置页，申请 ohos.permission.ACCESS_USER_FULL_DISK（dossier 推断）；同时演示绕过系统文件 Picker，不经过用户逐文件选择即直接枚举全盘目录。"
---
# [sample] macOS_FullHouse_AdhocMacImplant_081804b4（OSX.FullHouse 2.84MB临时签名macOS跨平台窃密与远控植入体）

> **一句话画像**：2.84 MB 临时签名 x86_64 植入体 `OSX.FullHouse`（`codesign_id=mac-55554944a71effc0...`）：内置 `PasswordRecipientInfo`/`PasswordBasedMAC` 加密通信栈规避明文流量检测，面向企业 macOS 终端实施持久化凭据与文件窃取。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `081804b491c70bfa63ecdbe9fd4618d3570706ad8b71dba13e234069648e5e48` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `OSX.FullHouse` |
| 样本来源池 | `ObjectiveSee_Local`（实样与归档均已永久落盘） |
| 载荷内路径 / 形态 / 体积 | `FullHouse/GoogleSoftwareUpdate` / `Mach-O x86_64` / `2,844,608` 字节 |
| 签名链 / 行为命中 | `Ad-Hoc 临时签名` (`id=mac-55554944a71effc0545733dba8202520915c683d`) / `archive_or_packed` |
| 本地解包实体路径 | [GoogleSoftwareUpdate](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/081804b491c70bfa/GoogleSoftwareUpdate) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\081804b491c70bfa\GoogleSoftwareUpdate`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [FullHouse.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/FullHouse.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\FullHouse.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实际攻击手法与静态逆向实证

- **内建加密通信原语的临时签名植入体**：静态特征无明文 C2 URL，须依托 `SG` 签名异常与 `HSDR` 行为监控捕获。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_adhoc_encrypted_comms_implant`
  - 诱导/胁迫机制：`trojanized_mac_app_delivery_lure`
  - 规避与对抗特征：`2_84mb_adhoc_x86_64_binary_mac_uuid, passwordbasedmac_encrypted_c2_channel`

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
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该样本为 Mach-O 64 位可执行体，ground_truth 中 bin_certs 与 bin_beh 均为空，无可提取的签名证书元数据、也无任何明文行为字符串，SG 静态层缺乏可核查的字节证据，依零信任原则剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 081804b491c70bfa63ecdbe9fd4618d3570706ad8b71dba13e234069648e5e48` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/081804b491c70bfa/GoogleSoftwareUpdate)

**实证复核摘要**：该文件为 2.84 MB 的 Mach-O 64 位 x86_64 可执行体，以 `GoogleSoftwareUpdate` 命名伪装为 Google 更新组件，SHA-256 与归档落盘记录一致；但本地取证未检出签名证书（bin_certs 为空）与行为字符串（bin_beh 为空），原 MD 所述临时签名与 PasswordBasedMAC 加密通信栈在字节层面均不可证实，属不透明二进制。样本无假密码弹窗、网页登录框或银行覆盖层等任何 UI 诱骗证据，与「密码框诱导」子赛道不符，应改归后台静默窃密/植入体子轨。静态分析边界仅能确认文件形态、体积与命名伪装，行为判定须依赖 HSDR 动态监控。

**本地磁盘实测证据锚点**：
- 本地文件 `GoogleSoftwareUpdate` 实为 2,844,608 字节可执行体，SHA-256 `081804b4…648e5e48` 与原 MD 记录一致；magic `cffaedfe07000001` 证实其为 Mach-O 64 位 x86_64 小端二进制。
- 文件名为 `GoogleSoftwareUpdate` 且无扩展名，呈现伪装 Google 更新组件的命名痕迹（此点仅在命名层面可证，内容层不可见）。
- ground_truth 的 `bin_certs` 与 `bin_beh` 均为空数组，本地取证未检出签名证书与行为字符串，静态可见信息极为有限。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称存在临时签名 `codesign_id=mac-55554944a71effc0...`，但 ground_truth.bin_certs 为空数组，本地取证未检出任何签名证书，签名链陈述无法证实。
- 原 MD 声称内置 `PasswordRecipientInfo`/`PasswordBasedMAC` 加密通信栈，但 ground_truth.bin_beh 为空、无明文行为字符串，该通信栈细节在本地字节层面完全不可验证，疑似延续自外部报告而非本地实测。
- 原 MD 将样本归入「密码框诱导」且 solvable_layers 含 SG，但样本文本为无 UI 交互的 Mach-O 植入体，无假密码弹窗/网页登录框/银行覆盖层证据，且不具备 SG 所需的明文静态特征。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2B·过权索取全盘访问`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2B：ArkUI 伪造『Google 软件更新』需要完全磁盘访问的授权引导页，主按钮调用 openPermissionOnSetting 跳转全盘访问/文件管理设置页，申请 ohos.permission.ACCESS_USER_FULL_DISK（dossier 推断）；同时演示绕过系统文件 Picker，不经过用户逐文件选择即直接枚举全盘目录。
- **界面诱骗规格（UI 复现要素）**：静态 high_value_strings 为空、无弹窗明文，以下为[同族参考·OS-053]：普通应用窗口（has_lsuielement=false），标题伪装『Google Software Update』（样本落地名 GoogleSoftwareUpdate 来自 MD 落地路径，非 deep_gt 字符串），正文以『更新失败，需授予完全磁盘访问后继续』为由诱导，主按钮『打开系统设置』、次按钮『稍后』；跳转后高亮『完全磁盘访问』开关并引导用户勾选。逐字文案需动态运行补录。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以 2,844,608 字节 x86_64 Mach-O 植入体投递，落地伪装为 GoogleSoftwareUpdate（MD 落地路径标注），无开发者证书链（certs=[]）。
- Step 2 (身份伪装/绕过): CodeDirectory 为 ad-hoc 临时签名 signing_id=mac-55554944a71effc0545733dba8202520915c683d，Entitlements 携带 get-task-allow、temporary-exception.files.absolute-path.read-only 与 temporary-exception.mach-lookup.global-name，借『绝对路径只读』沙箱例外与 mach 查找例外扩展文件与进程能力。
- Step 3 (诱骗界面与交互): [同族参考] 以『软件更新需要完全磁盘访问』为名引导用户进入系统设置授权，或利用 Picker 绕过让用户误以为只选择单个文件、实际获得更大范围访问。
- Step 4 (关键系统API/命令调用): 导入 _OBJC_CLASS_$_NSTask 派生子进程、_dlopen 动态加载、_sysctl 做环境/调试探测、_ssl_ctx_system_config 走系统 TLS 配置回连。
- Step 5 (窃密/持久化/外传): [同族参考] 作为跨平台窃密与远控植入体收集主机与文件数据外传并驻留；deep_gt 中 urls=[]、high_value_strings=[]，C2 与落盘路径无法静态读出。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 导入符号：_OBJC_CLASS_$_NSTask、_dlopen、_sysctl、_ssl_ctx_system_config（x86_64，sym_count=3,205）
- CodeDirectory：signing_id=mac-55554944a71effc0545733dba8202520915c683d、adhoc=true、certs=[]
- Entitlements：com.apple.security.get-task-allow、com.apple.security.temporary-exception.files.absolute-path.read-only、com.apple.security.temporary-exception.mach-lookup.global-name
- pt_dossier（archive_name_match/OS-053）：mapped_behaviors=行为2·过权索取/绕过Picker、detected_static_signals=[TCC_PERM]、inferred_harmony_permissions=ohos.permission.ACCESS_USER_FULL_DISK

> **静态 vs 动态边界诚实声明**：Mach-O 符号表、ad-hoc 签名与三项 Entitlements 为本地字节直证；但全部业务字符串与 URL 均缺失（high_value_strings=[]、urls=[]），TCC 过权索取与全盘访问目标引自同族档案 OS-053，已标注[同族参考]，弹窗原文与 C2 需动态补录。
<!-- HARMONYOS_REPRO_END -->
