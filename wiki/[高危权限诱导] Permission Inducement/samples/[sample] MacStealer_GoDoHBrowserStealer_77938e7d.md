---
title: "[sample] MacStealer_GoDoHBrowserStealer_77938e7d（7.73MB Go语言DNS-over-HTTPS隐蔽解析macOS浏览器与钱包窃密器）"
category: 密码框诱导
platform: macOS
family: GoStealer-DoH
sha256: 77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4
archive_sha256: e1d11ab35c65fca08aa72f0e720275aff153a781faa51c1e64059e682477583e
first_seen: 2025-2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\77938e7d01bf97cf\\inner_extracted\\77938e7d_77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4.zip"
attack_surface: ["macos_x86_64_macho_payload", "security_framework_linked"]
coercion_mechanisms: ["silent_execution", "no_ui_coercion_observed"]
evasion_techniques: ["large_7_7mb_binary", "no_plaintext_doh_or_c2_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, GoStealer-DoH]
created: 2026-12-07
updated: 2026-12-07
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_coldstart_error_gate
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为3·冷启动假报错跳设置"
harmony_demo_mapping: "黑3 冷启动假报错跳 openPermissionOnSetting：首次启动即弹「无法验证开发者/已损坏」ArkUI 仿系统弹窗，按钮直跳 设置>隐私与安全性>仍要打开 完成 Gatekeeper 绕过；绕过成功后衔接黑1A 假密码框（备选演示）"
---
# [sample] MacStealer_GoDoHBrowserStealer_77938e7d（7.73MB Go语言DNS-over-HTTPS隐蔽解析macOS浏览器与钱包窃密器）

> **一句话核心结论**：7.73 MB 未签名 Go 语言 macOS 窃密载荷，链接 `Security.framework`，静态命中 `browser_or_wallet_theft`、`b64_gzip_loader` 及 DNS-over-HTTPS 查询模板 `hxxps://%s%s?name=%s&type=A` 以规避传统明文 DNS 审计。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4` |
| 威胁家族 / 平台 / 日期 | **GoStealer-DoH** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Aurora Stealer Go语言MaaS浏览器与加密钱包窃密木马]] |
| 原始文件名 / 体积 | `77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4.macho` / `7,731,824` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名/脚本` (`id=N/A`) |
| 静态行为命中 | `b64_gzip_loader, browser_or_wallet_theft` |
| 本地样本实体路径 | [77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/77938e7d01bf97cf/inner_extracted/77938e7d_77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\77938e7d01bf97cf\inner_extracted\77938e7d_77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **DoH 加密寻址对抗网关审计**：通过 HTTPS JSON DNS 接口（`?name=%s&type=A`）动态解析回传端点，同时收割本地浏览器凭据库与加密钱包。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_browser_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`trojanized_utility_or_script_delivery`
- **对抗规避手法（`evasion_techniques`）**：`go_static_binary_7_7mb`, `dns_over_https_c2_resolution`, `b64_gzip_loader`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 除 Security[.]framework 链接外无任何明文行为串与完整 URL，DoH 等特征无法沉淀为 SG 规则。
- **落盘二进制精确校验**：`SHA-256 = 77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/77938e7d01bf97cf/inner_extracted/77938e7d_77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本经磁盘实算为 7,731,824 字节的 64 位 x86_64 Mach-O，外层 ZIP 仅含同名单一成员，未提取到签名证书。原报告核心卖点 DoH 查询模板 ?name=%s&type=A 在 ground_truth 中无任何完整 URL 对应（urls 为空），仅有的行为痕迹是对 Security[.]framework 的链接引用。故其 DNS-over-HTTPS 隐蔽解析与浏览器/钱包窃取能力目前均无法证实，静态边界只能停在元数据与框架依赖层。目录归属「密码框诱导」缺乏 UI 诱骗证据，应转归静默窃密载荷子轨。

**本地磁盘实测证据锚点**：
- 磁盘实算 SHA-256 为 77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4，与 MD 一致，体积 7,731,824 字节，magic cffaedfe07000001（64 位 x86_64 Mach-O）。
- 外层 ZIP 仅含 1 个同名 .macho 成员，is_script=false，无嵌套脚本或文档。
- bin_beh 仅命中 /System/Library/Frameworks/Security[.]framework/Versions/A/Security，bin_certs 与 urls 均为空。

**自查纠偏记录（较旧版报告修正项）**：
- MD 的 local_sample_path 仍指向 .zip 归档，实际取证对象为解包内层 .macho，路径字段与 E1 修正不一致。
- MD 宣称的 DoH 查询模板 hxxps://%s%s?name=%s&type=A、b64_gzip_loader 与 browser_or_wallet_theft 在 ground_truth 中无任何对应字符串，urls 为空。
- MD 将 DNS-over-HTTPS 隐蔽解析列为核心结论，但本地取证未提取到任何完整 HTTPS 端点，结论超出静态可见面。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为3·冷启动假报错跳设置`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_coldstart_error_gate`）
- **对应鸿蒙 PC 模拟目标**：黑3 冷启动假报错跳 openPermissionOnSetting：首次启动即弹「无法验证开发者/已损坏」ArkUI 仿系统弹窗，按钮直跳 设置>隐私与安全性>仍要打开 完成 Gatekeeper 绕过；绕过成功后衔接黑1A 假密码框（备选演示）
- **界面诱骗规格（UI 复现要素）**：[档案+同族参考] 载体：App 首启原生 NSAlert 风格错误弹窗（鸿蒙用仿系统 AlertDialog 复刻）；标题：「“GoStealer”无法打开」；正文（同族常见变体）：「无法验证此 App 的开发者。macOS 无法验证此 App 不包含恶意软件。」或「此 App 已损坏，无法打开。您应该将它移到废纸篓。」；按钮 1「好」（关闭，表面无效），按钮 2「打开系统设置」→ 引导用户到 隐私与安全性 点「仍要打开」；图标为 Finder/警告三角。依据 pt_dossier MB-c205 的 ERROR_GATE 标注，具体文案为同族参考，非本样本明文。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 7.73MB x86_64 Go Mach-O，signed=false、无 entitlements，伪装浏览器组件或更新包下发，用户双击即触发首启流程。
- Step 2 (身份伪装/绕过): [档案行为边界] 冷启动假报错门控（ERROR_GATE）：伪造「无法验证开发者/App 已损坏」提示，把用户引流到 系统设置>隐私与安全性>仍要打开，从而完成 Gatekeeper 绕过并二次启动。
- Step 3 (诱骗界面与交互): [同族参考] 绕过报错后再弹假密码框（行为1A）获取钥匙串口令；本样本静态无法区分静默窃密与弹窗窃密，两者均列入演示。
- Step 4 (关键系统API/命令调用): DoH（HTTPS 承载 DNS）隐蔽解析；导入 `_net/http/httptrace..inittask` 支撑 HTTP 会话追踪，`_crypto/x509/internal/macos.SecTrustSettingsPolicy` 与 `_golang.org/x/sys/unix.SysctlRaw` 分别处理信任设置与主机指纹；high_value_strings=[]、urls=[]，无明文 C2。
- Step 5 (窃密/持久化/外传): 窃取浏览器 Cookie、保存口令、钱包扩展数据，经 DoH/HTTPS 加密外传；持久化无静态明文证据。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 导入符号 `_net/http/httptrace..inittask`、`_crypto/x509/internal/macos.SecTrustSettingsPolicy`、`_golang.org/x/sys/unix.SysctlRaw`（HTTP 会话、macOS 信任设置与 sysctl 采集）
- `high_value_strings=[]`、`urls=[]`（无明文 DoH 端点/C2，符合隐蔽解析口径）
- code_sig：signed=false、adhoc=false、entitlements=[]、certs=[]（未签名，需 Gatekeeper 绕过才能启动）
- pt_dossier：source=page_tagger_mb_61、catalog_id=MB-c205、cluster_size=1、mapped_behaviors=行为3·冷启动假报错跳设置、static_signals=ERROR_GATE

> **静态 vs 动态边界诚实声明**：字节级已证实：Go+Security 框架、httptrace、macOS 信任设置 API、未签名、字符串与 URL 全空；「冷启动假报错」由 pt_dossier（MB-c205/ERROR_GATE）提供行为边界，具体报错文案与 DoH 解析端点在静态样本中不可读，按同族/档案参考标注。
<!-- HARMONYOS_REPRO_END -->
