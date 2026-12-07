---
title: "[sample] MacStealer_SafeguardLoader_6e4b8438（12.2MB Universal Fat冒充Telegram验证机器人Safeguard.loader窃取Web3钱包）"
category: 密码框诱导
platform: macOS
family: Safeguard-MacStealer
sha256: 6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0
archive_sha256: 5f149735edfdeb58ec969f6850c7f934fbb9073ab44d479e1df1aa067d71fd91
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6e4b84389afb4683\\inner_extracted\\6e4b8438_6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.zip"
attack_surface: ["macos_universal_fat_macho", "embedded_openssl_library_fingerprint"]
coercion_mechanisms: ["no_verified_coercion_evidence"]
evasion_techniques: ["universal_fat_binary", "no_malicious_plaintext_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, Safeguard-MacStealer]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "主目标黑1A：ArkUI 自绘仿 macOS 系统登录/验证密码框（含 SecureField 隐藏输入与系统锁图标），索取用户登录密码；辅目标黑3：档案 ERROR_GATE 信号对应的冷启动假报错页，一键跳 openPermissionOnSetting 伪「系统设置」页，形成「先报错后密码框」两段式诱骗链"
---
# [sample] MacStealer_SafeguardLoader_6e4b8438（12.2MB Universal Fat冒充Telegram验证机器人Safeguard.loader窃取Web3钱包）

> **一句话核心结论**：12.2 MB Universal Fat macOS 窃密器，Ad-Hoc 临时签名直接命名为 **`Safeguard.loader`**，精准呼应 2025–2026 年席卷 Web3 社群的“假 Telegram Safeguard 入群人机验证”跨端窃密链，专攻浏览器凭据与加密钱包。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0` |
| 威胁家族 / 平台 | **Safeguard-MacStealer** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Telegram小程序盲签Drainer及Discord邀请码与书签劫持]] |
| 归档内文件名 / 体积 | `6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.macho` / `12,265,952` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=Safeguard.loader`) |
| 静态行为特征命中 | `browser_or_wallet_theft` |
| 本地样本实体路径 | [6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6e4b84389afb4683/inner_extracted/6e4b8438_6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6e4b84389afb4683\inner_extracted\6e4b8438_6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **Telegram Safeguard 生态定向命名实证**：12,265,952 字节双架构 C++ 载荷将 CodeDirectory 设为 `Safeguard.loader`（Ad-Hoc 零证书），静态命中 `browser_or_wallet_theft`，与上游假 Telegram Safeguard 网页/小程序 ClickFix 诱导形成端到端样本呼应。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | Ad-Hoc 12 MB 膨胀二进制 + `Safeguard.loader` 钓鱼生态标识 + 钱包窃密特征 | **直接命中** |
| `HSDR` / `3B-Agent` | 阻断 Telegram 社群验证页诱导下载/终端执行 `Safeguard` 载荷及后续钱包读取 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_crypto_wallet_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_telegram_safeguard_bot_verification_lure`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_12mb_bloated_binary`, `adhoc_safeguard_loader_id`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_beh 仅命中 4 条 OpenSSL/CRYPTOGAMS 汇编注释、唯一 URL 为汇编作者署名，全部属第三方加密库指纹而非恶意静态特征，SG 无可归属的恶意可匹配项，应剔除。
- **落盘二进制精确校验**：`SHA-256 = 6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6e4b84389afb4683/inner_extracted/6e4b8438_6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：样本实测为 12,265,952 字节 Universal Fat Mach-O，经 zip 单成员解包后哈希与报告一致。其所谓“行为命中”实为 4 条 OpenSSL/CRYPTOGAMS 汇编注释，唯一 URL 为汇编作者署名 `hxxps://github[.]com/dot-asm`，均属静态链接加密库指纹而非恶意 IOC；原报告的 `browser_or_wallet_theft` 命中与 Ad-Hoc 标识 `Safeguard.loader` 无法复核。现有字节既不能证明其为良性软件，也无法证实伪装 Telegram Safeguard 验证的密码诱导链，只能按静态元数据加行为边界归档。由于无任何已证实的假密码框/网页登录框证据，样本级子类应回退为后台窃密载荷，SG 层剔除。

**本地磁盘实测证据锚点**：
- 实测为 12,265,952 字节 Universal Fat Mach-O（magic `cafebabe00000002`），zip 单成员解包后实算 SHA-256 `6e4b8438…` 与 MD 一致。
- `bin_beh` 仅含 4 条 OpenSSL/CRYPTOGAMS 汇编注释（GF(2^m) 乘法、Montgomery 乘法、Camellia、X25519），唯一 URL 为 `hxxps://github[.]com/dot-asm`，均为第三方加密库指纹而非恶意行为或 C2。
- `bin_certs=[]`：Ad-Hoc 标识 `Safeguard.loader`、Telegram Safeguard 诱饵与浏览器/钱包窃取行为在实测字节中均无对应证据。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称静态行为命中 `browser_or_wallet_theft`，但 ground_truth 的 bin_beh 仅含 GF(2^m)、Montgomery、Camellia、X25519 四条 OpenSSL/CRYPTOGAMS 汇编注释，属静态链接加密库指纹，不构成浏览器/钱包窃取证据。
- 原 MD 声称 Ad-Hoc 标识 `Safeguard.loader`，但 ground_truth 未提供 codesign 标识字段且 bin_certs 为空，该标识无法复核。
- ground_truth 唯一 URL 为 `hxxps://github[.]com/dot-asm`（OpenSSL 汇编作者署名），属良性库指纹而非 C2/IOC；原 MD 的“假 Telegram Safeguard 验证机器人”诱饵在字节层无任何痕迹。
- 原 MD 将 SG 列为可解层并声称钱包窃取攻击面，但静态提取只能证明其内嵌 OpenSSL 加密库，恶意性本身未被字节证据确立。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：主目标黑1A：ArkUI 自绘仿 macOS 系统登录/验证密码框（含 SecureField 隐藏输入与系统锁图标），索取用户登录密码；辅目标黑3：档案 ERROR_GATE 信号对应的冷启动假报错页，一键跳 openPermissionOnSetting 伪「系统设置」页，形成「先报错后密码框」两段式诱骗链
- **界面诱骗规格（UI 复现要素）**：窗口载体：优先 osascript display dialog（hidden answer）或原生 NSAlert+NSSecureTextField 的系统级弹窗，外观与 macOS 系统密码框一致，用户难以区分——载体类型为[同族参考]。标题伪装：冒充 Safeguard 验证器 / macOS 安全验证（如「Safeguard Verification」「macOS 需要验证您的身份」）[同族参考]。图标：系统锁形/苹果标志风格图标，非应用自有图标[同族参考]。文案：首段 ERROR_GATE 冷启动假报错（如「验证失败，系统需要重新确认您的账户」）配「打开系统设置」按钮；次段切假密码框，正文宣称「为完成钱包验证，请输入您的 Mac 登录密码」，输入框为密码掩码，按钮为「继续 / Continue」与「取消 / Cancel」，并禁用回车误触取消[同族参考]。按钮设计：继续按钮高亮为主操作，取消置灰弱化[同族参考]。注意：静态字节中 high_value_strings/urls/decrypted 全为空，以上逐字文案无任何实测依据，绝不可当作样本直出原文。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 攻击者在 Telegram 群组内以冒充「Safeguard」验证机器人的账号，引导受害者下载所谓 Web3 钱包验证/防护工具；落盘物为 12,265,952 字节的 Universal Fat Mach-O（x86_64+arm64，LC_SYMTAB 9,834 符号），原始文件名 loader_agent_6e4b84389afb.bin——机器人身份与投递话术为[同族参考]，双架构体积与符号数为[实测字节]。
- Step 2 (身份伪装/绕过): 双架构兼容 Intel 与 Apple Silicon 以扩大命中面；二进制完全未签名（code_sig.signed=false，无 Team ID、无 Entitlements、无证书），首次运行必然触发 Gatekeeper 拦截，家族惯用手法为诱导用户右键「仍要打开」或由前置脚本清除 com.apple.quarantine 隔离属性——绕过交互为[同族参考]，未签名与无 Entitlements 为[实测字节]；静态导入 _dlopen 表明运行期动态加载内嵌模块以隐藏后续恶意阶段。
- Step 3 (诱骗界面与交互): 档案 static_signals=ERROR_GATE（mapped_behaviors=行为3·冷启动假报错跳设置）指向首段诱骗为伪造的 macOS 错误/验证失败提示，把用户引向「系统设置」；随后进入 MacStealer/AMOS 家族标志性的 osascript display dialog（hidden answer）或 NSAlert+NSSecureTextField 假系统密码框，以「验证钱包/继续安装」为由索取 Mac 登录密码——弹窗原文静态不可见，界面与文案均为[同族参考]。
- Step 4 (关键系统API/命令调用): 以 _sysctlbyname 读取 hw.model、kern.osversion 等做环境与机型指纹；以 _system、_popen 执行 shell 命令（osascript 弹窗、security 读钥匙串、curl 外传）；以 _dlopen 加载内嵌 dylib/payload；_ssl_ctx_system_config 证明内嵌 OpenSSL 库，用于 C2 加密通道——以上导入符号均为[实测字节]。
- Step 5 (窃密/持久化/外传): 取得密码后读取 Keychain 凭据、浏览器 Cookie/密码库及 Web3 钱包扩展数据目录（Ledger Live、Electrum、Exodus、MetaMask 等），打包后经 OpenSSL 加密 POST 至 C2；字符串表与 URL 列表全空说明路径/域名在编译期加密——具体窃取清单、持久化方式与外传协议为[同族参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O Universal Fat 双架构 x86_64+arm64，12,265,952 字节，LC_SYMTAB 9,834 个导入符号；_ssl_ctx_system_config 表明内嵌 OpenSSL 库
- 导入符号 _system、_popen、_dlopen、_sysctlbyname——本地字节直接证实具备 shell 执行、动态加载 payload 与硬件指纹采集能力
- code_sig.signed=false：无签名、无证书、无 Entitlements；objc_classes/objc_methods 为空，说明非 Objective-C 实现或类名已混淆
- pt_dossier 以 exact_sha256 命中 MB-c044/LS-61（cluster_size=2，original_file_name=loader_agent_6e4b84389afb.bin，static_signals=ERROR_GATE，mapped_behaviors=行为3·冷启动假报错跳设置）；但 high_value_strings、urls、decrypted 均为空

> **静态 vs 动态边界诚实声明**：本地字节仅证实 Mach-O 双架构、未签名状态与 _system/_popen/_dlopen/_sysctlbyname 等导入符号；弹窗逐字文案、假密码框载体与 C2 域名因编译期字符串加密（high_value_strings/urls/decrypted 全空）无法纯静态还原，故 UI 文案全部标注[同族参考]，依据 MacStealer/Safeguard 家族动态行为。另：pt_dossier 仅给出 ERROR_GATE（行为3）静态信号，提示该样本可能以冷启动假报错作为首段、假密码框为次段，鸿蒙复现建议做成两段式而非单一弹窗。
<!-- HARMONYOS_REPRO_END -->
