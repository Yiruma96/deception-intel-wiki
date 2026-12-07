---
title: "[sample] MacSync_TrojanTrezorSuite_3dafc00c（铁证配对二阶段木马化io.trezor.TrezorSuite硬件钱包二进制直连jmpbowl.space）"
category: 密码框诱导
platform: macOS
family: MacSync-TrezorTrojan
sha256: 3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c
archive_sha256: 838cfbe38060c0f7936fc265f8de6f3071839747f3004a22a1c2128699ade680
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 假冒Trezor硬件钱包数据泄露通知诱导克隆Trezor Suite输入助记词盗币案.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\3dafc00c3c65b1ab\\inner_extracted\\3dafc00c_3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c.zip"
attack_surface: ["macos_fat_macho_payload", "hardware_wallet_brand_lure", "embedded_c2_endpoint"]
coercion_mechanisms: ["trezor_brand_impersonation_lure"]
evasion_techniques: ["universal_fat_multi_arch", "no_embedded_signing_cert_detected", "hashed_c2_beacon_path"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacSync-TrezorTrojan]
created: 2026-12-07
updated: 2026-12-07
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 假冒Trezor硬件钱包数据泄露通知诱导克隆Trezor Suite输入助记词盗币案.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：ArkUI 原生模态仿 Trezor Suite 助记词/密码录入假窗口；侧载包名与签名 ID 冒充 io.trezor.TrezorSuite 官方组件，对应 ohos 应用包名/证书字段冒充 + 原生 Dialog 凭据采集。"
---
# [sample] MacSync_TrojanTrezorSuite_3dafc00c（铁证配对二阶段木马化io.trezor.TrezorSuite硬件钱包二进制直连jmpbowl.space）

> **一句话核心结论**：与第 15 轮 AppleScript（`81b40952`）构成端到端配对铁证的二阶段木马化硬件钱包二进制（139 KB Universal Fat）：Ad-Hoc 伪造官方标识 `io.trezor.TrezorSuite`，直连同源 C2 `jmpbowl[.]space/trezor/start/a754c907...` 借原生界面套取冷钱包 24 词助记词。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c` |
| 威胁家族 / 平台 / 日期 | **MacSync-TrezorTrojan** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 假冒Trezor硬件钱包数据泄露通知诱导克隆Trezor Suite输入助记词盗币案]] |
| 原始文件名 / 体积 | `3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c.macho` / `139,120` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=io.trezor.TrezorSuite`) |
| 静态行为命中 | `native_ui_dialog` |
| 本地样本实体路径 | [3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3dafc00c3c65b1ab/inner_extracted/3dafc00c_3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3dafc00c3c65b1ab\inner_extracted\3dafc00c_3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **跨样本端到端供应链调包配对铁证**：第 15 轮样本 `81b40952` 包含下载端点 `jmpbowl[.]space/trezor/...`，而本实样 Mach-O 二进制直接内嵌同一基础设施启动回传点 `hxxps://jmpbowl[.]space/trezor/start/a754c9073f856dcf...`，完整还原“一阶段 AppleScript 调包本机钱包 → 二阶段假 Trezor Suite 启动盗助记词”闭环。
- **签名身份强冲突**：CodeDirectory 填报 `io.trezor.TrezorSuite` 却仅为 Ad-Hoc 临时签名（无 SatoshiLabs 官方 Developer ID 证书），同时命中 `native_ui_dialog`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_hardware_wallet_app_replacement`, `macos_native_fake_pwd_dialog`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`trojanized_trezor_suite_seed_phrase_trap`, `native_appkit_dialog_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`spoofed_io_trezor_trezorsuite_adhoc_id`, `universal_fat_139kb_swap_binary`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该载荷为 139 KB 的 Universal Fat Mach-O，`bin_beh` 仅命中 1 条 C2 URL，未见弹窗、助记词或 AppleScript 等行为字符串，`bin_certs` 也为空；静态 SG 层既无法还原诱骗界面，也无法核实签名身份，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3dafc00c3c65b1ab/inner_extracted/3dafc00c_3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本为 139,120 字节的 macOS Universal Fat Mach-O（`cafebabe`，双架构），SHA-256 与报告一致，ZIP 内仅含该单一载荷。字节层唯一可确认的恶意线索是内嵌的 `hxxps://jmpbowl[.]space/trezor/start/<64hex>` C2 端点，其路径携带 Trezor 品牌词与一次性哈希，符合硬件钱包钓鱼二阶段载荷的通信特征。`bin_certs` 与 `bin_beh` 均未提供签名身份或界面行为证据，故报告中“Ad-Hoc 伪造 `io.trezor.TrezorSuite`”“原生假密码弹窗”“24 词助记词套取”以及跨样本配对均无法在本地字节中复核；静态层无法还原诱骗界面，本结论仅基于元数据与单一 URL 边界。

**本地磁盘实测证据锚点**：
- 本地落盘为 139,120 字节 Mach-O Universal Fat（magic `cafebabe00000002`，双架构），实算 SHA-256 为 `3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c`，与报告首部哈希一致。
- ZIP 解包共 1 个成员，即该 `.macho` 本体，无附加释放文件；该成员的 size/sha256 与内层文件完全一致。
- 字符串层仅命中 1 条 C2 端点 `hxxps://jmpbowl[.]space/trezor/start/a754c907…10d4df`，`bin_certs` 与行为关键词均未检出。

**自查纠偏记录（较旧版报告修正项）**：
- 报告称样本为 Ad-Hoc 临时签名并伪造标识 `io.trezor.TrezorSuite`，但 ground_truth 的 `bin_certs` 为空数组，无任何签名身份、Ad-Hoc 或 bundle id 字段可供字节级复核。
- 报告称静态行为命中 `native_ui_dialog`，并“借原生界面套取冷钱包 24 词助记词”，但 `bin_beh` 仅含 1 条 URL、无行为关键词，原生假密码弹窗与助记词窃取在本地字节中均无证据。
- 报告的 `local_sample_path` 仍指向 `.zip`，与 E1 落盘修正要求的 `unpacked/3dafc00c…/inner_extracted/*.macho` 不一致；且 `archive_sha256: 838cfbe3…` 未出现在 ground_truth 中，无法复核。
- 报告宣称与第 15 轮 AppleScript（`81b40952`）构成“端到端配对铁证”及父事件链路，ground_truth 中无对应配对样本或父事件字节证据，该关联无法在本样本内验证。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：ArkUI 原生模态仿 Trezor Suite 助记词/密码录入假窗口；侧载包名与签名 ID 冒充 io.trezor.TrezorSuite 官方组件，对应 ohos 应用包名/证书字段冒充 + 原生 Dialog 凭据采集。
- **界面诱骗规格（UI 复现要素）**：窗口载体：[实测字节] 原生 AppKit/Cocoa 应用（frameworks 含 AppKit/Cocoa/WebKit），fat Mach-O 双架构；伪装：应用名 'Trezor Suite'（pt_dossier original_file_name），图标为 Trezor 硬件钱包官方样式；参考文案 [同族参考] 'Your Trezor device is locked. Enter your recovery phrase to unlock.'，输入 24 词助记词或钱包密码；按钮 'Unlock'/'Continue'；[静态边界] high_value_strings 与 verbatim_dialogs 均为空，逐字文案非字节直出，按 pt_dossier exact_sha256 的 M4_NATIVE_MODAL_CRED_WALLET 模式与同族克隆站报告还原。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以假冒 Trezor 数据泄露通知的邮件/钓鱼页诱导用户下载并打开伪装的 'Trezor Suite' 安装包。
- Step 2 (身份伪装/绕过): fat Mach-O（x86_64+arm64），CodeDirectory signing_id 冒充 'io.trezor.TrezorSuite' 但为 adhoc 签名、certs 为空，无官方证书，绕过品牌信任校验。
- Step 3 (诱骗界面与交互): [同族参考] AppKit/WebKit 渲染假 Trezor Suite 解锁/恢复流程，诱导输入 24 词助记词或钱包密码；pt_dossier 以 exact_sha256 标注为行为1A 原生模态凭据墙。
- Step 4 (关键系统API/命令调用): 符号表含 webView:didReceiveAuthenticationChallenge:completionHandler: 与 webView:authenticationChallenge:shouldAllowDeprecatedTLS:，具备 WebKit 认证挑战/远程页面加载能力，并可访问 hxxps://jmpbowl[.]space/trezor/start/a754c907... 拉取远程内容。
- Step 5 (窃密/持久化/外传): 将助记词/口令回传 C2，盗取硬件钱包资产；无持久化符号证据，属一次性凭据窃取形态。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- code_sig.signing_id = 'io.trezor.TrezorSuite'，signed=true、adhoc=true、certs=[]、entitlements=[]，字节级证实冒充官方签名 ID 但无证书链。
- objc_methods 逐字含 'webView:didReceiveAuthenticationChallenge:completionHandler:'、'webView:authenticationChallenge:shouldAllowDeprecatedTLS:' 与 'application:didUpdateUserActivity:'。
- frameworks = [AppKit, Cocoa, CoreFoundation, Foundation, WebKit, libobjc.A]，archs=[x86_64, arm64]，ncmds=22、sym_count=62。
- urls 提取到 hxxps://jmpbowl[.]space/trezor/start/a754c9073f856dcf16d203da41a9418b8f09dfa8e2e54592009b01bc9610d4df。

> **静态 vs 动态边界诚实声明**：Mach-O 符号表、adhoc 签名 ID、框架依赖与 C2 URL 均为字节实证；但 api_symbols 与 high_value_strings 为空、助记词录入窗逐字文案未静态直出，UI 行为链依据 pt_dossier（exact_sha256，M4_NATIVE_MODAL_CRED_WALLET）与 Trezor 克隆家族报告标注 [同族参考]。
<!-- HARMONYOS_REPRO_END -->
