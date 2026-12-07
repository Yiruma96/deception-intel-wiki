---
title: "[sample] MacStealer_SignedUPXGoldenPDF_2bbf495c（有效Apple开发者签名+UPX加壳+假PDF标识com.golden.pdf三层规避窃密器）"
category: 密码框诱导
platform: macOS
family: SignedUPX-MacStealer
sha256: 2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893
archive_sha256: a1c0349afdfe314a21d07f116b8c05494889570ab759a8ba97c86a45623e290a
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2bbf495c59ca107e\\inner_extracted\\2bbf495c_2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.zip"
attack_surface: ["macos_packed_signed_macho", "opaque_behavior_layer"]
coercion_mechanisms: ["unverified_lure_claim"]
evasion_techniques: ["upx_macho_packing", "valid_apple_developer_id", "static_obfuscation"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, SignedUPX-MacStealer]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：ArkUI 自绘仿 macOS 系统认证密码弹窗（锁图标 + 隐藏回显密码输入框 + “好/取消”按钮），应用身份伪装为“Golden PDF”（bundleName 仿 com.golden.pdf、PDF 文稿图标、应用名 Golden PDF）；用户输入后由演示 App 收集并写入本地“凭据库”模拟外传，完整复现“有效开发者签名 + 文档诱饵 + 假系统密码框”链路。"
---
# [sample] MacStealer_SignedUPXGoldenPDF_2bbf495c（有效Apple开发者签名+UPX加壳+假PDF标识com.golden.pdf三层规避窃密器）

> **一句话核心结论**：993 KB x86_64 macOS 窃密器罕见叠加三重规避：**持有有效苹果开发者证书 `Cameron Oreglia (2WC2M4GJJ3)`**、**UPX 二进制加壳**（暴露 `upx.sf.net` 与压缩态 `/usr/lib/dy...`）以及伪装 PDF 工具的 `com.golden.pdf` 标识，内含浏览器/钱包窃取逻辑。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893` |
| 威胁家族 / 平台 | **SignedUPX-MacStealer** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |
| 归档内文件名 / 体积 | `2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.macho` / `993,120` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Developer ID Application: Cameron Oreglia (2WC2M4GJJ3)` (`id=com.golden.pdf`) |
| 静态行为特征命中 | `browser_or_wallet_theft` |
| 本地样本实体路径 | [2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2bbf495c59ca107e/inner_extracted/2bbf495c_2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2bbf495c59ca107e\inner_extracted\2bbf495c_2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **“有效签名 + UPX 加壳”罕见组合**：代码签名段携带真实 `Developer ID Application: Cameron Oreglia (2WC2M4GJJ3)`，标识符 `com.golden.pdf`；但二进制主体经 UPX 压缩加壳（`hxxp://upx[.]sf[.]net` 且动态加载器路径串被压缩变形），正规苹果公证商业软件几乎从不使用 UPX 加壳，形成极高静态异常度。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 苹果开发者签名 Mach-O 却采用 UPX 加壳 + 浏览器/钱包窃取特征（高置信度异常组合） | **直接命中** |
| `HSDR` | 监测加壳自解压进程访问浏览器凭据与钱包文件 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_signed_packed_stealer`, `macos_browser_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_pdf_reader_bundle_id_masquerade`, `valid_developer_id_trust_exploitation`
- **对抗规避手法（`evasion_techniques`）**：`valid_apple_developer_id_cert`, `upx_macho_packing`, `spoofed_golden_pdf_bundle_id`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该二进制被 UPX 加壳，ground_truth 只显示壳标记与签名链等元数据，行为字符串无法从字节层还原，因此 SG 静态层没有可判定的行为特征，予以剔除。
- **落盘二进制精确校验**：`SHA-256 = 2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2bbf495c59ca107e/inner_extracted/2bbf495c_2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本是 993,120 字节的 x86_64 Mach-O。字节层可以确认的事实只有两项：它携带完整的 Apple 证书链与 `Developer ID Application: Cameron Oreglia (2WC2M4GJJ3)` 签名，并且被 UPX 壳包裹（可见 `hxxp://upx[.]sf[.]net` 标记）。加壳阻断了符号层与字符串层的还原，因此 ground_truth 中没有任何窃密、密码框或 `com.golden.pdf` 标识的字节证据，静态分析只能止步于签名身份与壳形态。其恶意性质须依赖脱壳后的行为分析或动态沙箱才能定性。

**本地磁盘实测证据锚点**：
- 落盘实体为 993,120 字节 Mach-O（magic `cffaedfe`，x86_64 小端），SHA-256 `2bbf495c...d85893` 与归档内唯一成员一致。
- 证书链为 `Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Cameron Oreglia (2WC2M4GJJ3)`。
- 二进制含 UPX 壳标记 `$Info: This file is packed with the UPX executable packer hxxp://upx[.]sf[.]net $`，真实行为串无法直接读取。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题与正文声称伪装 PDF 的 Bundle ID `com.golden.pdf`，但 ground_truth 的全部字段均无该字符串或 Info.plist 证据，属于不可验证断言。
- MD 声称静态命中 `browser_or_wallet_theft`，而 ground_truth 的 beh_hits 仅见 Go 运行时符号 `sync/atomic.(*Value).Loa`，没有任何窃密行为串。
- ground_truth 中 `upx[.]sf[.]net`、`apple[.]com`、`crl/ocsp` 等均为 UPX 壳与签名链固有元数据，并非 C2；MD 未对其性质加以区分。
- UPX 加壳使行为层不可解，MD『内含浏览器/钱包窃取逻辑』超出静态可证范围。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：ArkUI 自绘仿 macOS 系统认证密码弹窗（锁图标 + 隐藏回显密码输入框 + “好/取消”按钮），应用身份伪装为“Golden PDF”（bundleName 仿 com.golden.pdf、PDF 文稿图标、应用名 Golden PDF）；用户输入后由演示 App 收集并写入本地“凭据库”模拟外传，完整复现“有效开发者签名 + 文档诱饵 + 假系统密码框”链路。
- **界面诱骗规格（UI 复现要素）**：【身份伪装·实测字节】应用代码签名标识 signing_id=com.golden.pdf，对外以“Golden PDF”文档/阅读器身份出现（Developer ID Application: Cameron Oreglia (2WC2M4GJJ3) 有效签名，adhoc=false），用户与 Gatekeeper 均易放行。【弹窗还原·同族参考，非本样本静态字节直出】窗口载体：系统模态 NSAlert（或经 osascript display dialog 桥接），居中悬浮、仿系统不可拖动样式；图标：借用 macOS 系统“锁/系统偏好设置”符号或 PDF 文稿图标；标题拟为“Golden PDF 需要验证”/“系统需要您的密码才能打开此文稿”；正文逐字文案（同族参考）：“请输入您的登录密码以打开 Golden PDF 文稿。此操作由系统安全服务验证。”；输入框为隐藏回显（hidden answer / NSSecureTextField），下方“好 / 取消”双按钮，用户取消后循环重弹直至输入或多次放弃；整体无第三方品牌元素，全仿 macOS 系统认证观感。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 样本以“Golden PDF”文档为诱饵投递；Mach-O 以 signing_id=com.golden.pdf [实测字节] 与有效 Apple Developer ID 证书（Developer ID Application: Cameron Oreglia (2WC2M4GJJ3)，adhoc=false）[实测字节] 签名，首次运行可顺利通过 Gatekeeper 签名校验，用户看到“有签名的 PDF 应用”而降低戒心。
- Step 2 (身份伪装/绕过): 二进制为 x86_64 UPX 加壳（runtime=UPX_PACKED，ncmds=7，sym_count=0）[实测字节]，导入表、ObjC 类/方法名与明文字符串在静态层面全部不可见；entitlements 含 com.apple.security.cs.allow-unsigned-executable-memory 与 com.apple.security.cs.disable-library-validation [实测字节]，为壳在内存解压并加载未签名 payload 铺路；明文 URL 仅 hxxp://upx[.]sf[.]net（UPX 壳特征）与 Apple CA 证书链，无 C2 泄露 [实测字节]。
- Step 3 (诱骗界面与交互): [同族动态行为参考] 解壳后弹出仿 macOS 系统认证的密码框（NSAlert 或 osascript display dialog with hidden answer），以“验证以打开 Golden PDF 文稿/系统需要验证”为由索要登录密码；用户取消则循环重弹，输入后进入下一步。
- Step 4 (关键系统API/命令调用): [同族动态行为参考] 通过 osascript 的 display dialog … with hidden answer 或 NSAlert+NSSecureTextField 取得明文密码；随后调用 Keychain 相关 API/security 命令尝试解锁 login keychain，并读取浏览器凭据库与加密货币钱包目录。
- Step 5 (窃密/持久化/外传): [同族动态行为参考] 将 keychain、浏览器 Cookie/密码、钱包文件打包，经 HTTP POST 或 Telegram Bot API 外传；因 UPX 加密，本样本的具体 C2 地址与持久化项（LaunchAgent 等）无法静态确认。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O(deep_gt): arch=x86_64，ncmds=7，sym_count=0，runtime=UPX_PACKED——全量符号/导入表被 UPX 剥离，静态不可见。
- 代码签名(deep_gt): signed=true，adhoc=false，signing_id=com.golden.pdf，证书 Developer ID Application: Cameron Oreglia (2WC2M4GJJ3)——以“Golden PDF”身份+有效开发者签名通过 Gatekeeper。
- Entitlements(deep_gt): com.apple.security.cs.allow-unsigned-executable-memory + com.apple.security.cs.disable-library-validation——允许内存解壳/加载未签名代码。
- URL(deep_gt): hxxp://upx[.]sf[.]net（UPX 壳）、hxxps://www[.]apple[.]com/appleca/0（证书链）；high_value_strings/api_symbols/objc_methods 均为空，无 C2 明文。

> **静态 vs 动态边界诚实声明**：仅签名标识 com.golden.pdf、Developer ID 证书、UPX_PACKED 运行态、两项危险 entitlements 与 URL 来自本地字节实测；api_symbols/objc_classes/objc_methods/high_value_strings 全为空（UPX 压缩）且 pt_dossier 为 null，无 exact/archive/家族档案佐证，弹窗原文与 Keychain/外传链路只能按 MacStealer 同族动态行为参考标注。
<!-- HARMONYOS_REPRO_END -->
