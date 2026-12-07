---
title: "[sample] AMOS_ComAppleHelper_78642c46（2026-12-06 6.83MB伪造com.apple.helper标识+大块Base64密文段Universal Fat）"
category: 密码框诱导
platform: macOS
family: AMOS
sha256: 78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d
first_seen: 2026-12-06
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\78642c461ed5447a\\78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.zip"
attack_surface: ["macos_native_binary", "fat_macho_payload"]
coercion_mechanisms: ["apple_namespace_masquerade"]
evasion_techniques: ["unsigned_or_ad_hoc_signing", "universal_fat_bloat"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, AMOS]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 假系统密码框，窗口身份直接冒充 Apple 系统助手（com.apple.helper）；可结合黑5 系统马甲技巧，在弹窗左上角使用 Apple 官方风格的系统图标与“系统助手”称谓"
---
# [sample] AMOS_ComAppleHelper_78642c46（2026-12-06 6.83MB伪造com.apple.helper标识+大块Base64密文段Universal Fat）

> **一句话核心结论**：2026-12-06 最新 AMOS 原生二进制（6.83 MB Universal Fat），在 Ad-Hoc 临时签名中直接伪造苹果官方命名空间标识 `com.apple.helper`，主体内嵌大段高熵 Base64 加密载荷块规避静态明文规则。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d` |
| 威胁家族 / 平台 | **AMOS** / macOS |
| 捕获日期（MalwareBazaar） | `2026-12-06` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |
| 原始样本名 / 体积 | `macho_78642c461ed5.bin` / `6,825,904` 字节 |
| 文件类型 / 签名状态 | `Mach-O Universal Fat` / `adhoc=True`, `id=com.apple.helper` |
| 本地样本实体路径 | [78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/78642c461ed5447a/78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\78642c461ed5447a\78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.macho`) |
| 本地加密归档包（密码 `infected`） | [78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **苹果系统标识强伪冒**：CodeDirectory 标识符填报 `com.apple.helper` 却为 Ad-Hoc 临时签名（`adhoc=True`, `certs=[]`），链接 `CoreServices` 与 `libc++`。
- **大块 Base64 加密段对抗静态特征**：6.83 MB 载荷内密集分布大量高熵 Base64 密文块，将假密码弹窗脚本与外传配置推迟至运行期内存中解密执行。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `com.apple.*` 保留命名空间与 Ad-Hoc 零证书状态绝对矛盾 + 高熵密文块膨胀 | **直接命中** |
| `HSDR` | 运行期解密触发假系统密码弹窗及钥匙串/钱包遍历时实时阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`apple_system_helper_id_masquerade`
- **对抗规避手法（`evasion_techniques`）**：`spoofed_com_apple_helper_adhoc_id`, `large_base64_encrypted_payload_sections`, `universal_fat_6mb_padding`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实样同为 `cafebabe` 通用 Fat Mach-O，bin_certs 与 bin_beh 均为空，无签名证书与行为字符串，属编译期不透明二进制，SG 静态层不可解，原 MD 的 SG 声称不成立（E7 命中）。
- **落盘二进制精确校验**：`SHA-256 = 78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/78642c461ed5447a/78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.macho)

**实证复核摘要**：本地实样为 6.83 MB 的 Mach-O Universal Fat，哈希与体积同 MD 相符，但取证结果仅含文件头 magic，没有任何证书或行为字符串。原 MD 所述伪造 `com.apple.helper` 苹果命名空间标识及大块 Base64 密文段均无法由 ground_truth 佐证，属超出静态边界的推断；其 AMOS 家族与假密码框行为归属依赖语料与母事件，须明确标注为未字节验证。据此剔除 SG 静态层，诚实保留 HSDR 与 3B-Agent，并将分析深度标为不透明二进制行为边界。

**本地磁盘实测证据锚点**：
- 实样 `78642c46…af9d.macho` 为 6,825,904 字节，magic `cafebabe00000002`，确认为 Mach-O Universal Fat，SHA-256 与 MD 一致。
- ground_truth 的 bin_certs 与 bin_beh 均为空数组：无证书链、无行为字符串，静态分析只能停留在格式与体积层面。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称 Ad-Hoc 标识为 `com.apple.helper`，但 ground_truth 的 bin_certs 为空，本地字节无法核验该标识或任何签名状态。
- 原 MD 标题所称『大块 Base64 密文段』在 ground_truth 中无段级/熵值证据支撑，仅可确认 fat 头与 6.83 MB 体积。
- 原 MD solvable_layers 含 SG，与不透明 Fat Mach-O 的实际可解边界不符；E8 提示 source_pool/parent 字段缺失，需回填元数据。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码框，窗口身份直接冒充 Apple 系统助手（com.apple.helper）；可结合黑5 系统马甲技巧，在弹窗左上角使用 Apple 官方风格的系统图标与“系统助手”称谓
- **界面诱骗规格（UI 复现要素）**：窗口载体：AMOS 家族惯用 osascript display dialog/原生 NSAlert 弹假系统密码框[同族参考]；二进制 UPX 加壳，逐字文案无静态实证[静态边界]；标题建议拟为“系统助手（System Helper）需要验证您的身份”，图标用系统偏好设置/钥匙串样式，文案参考家族惯用“请输入您的 macOS 密码以允许此操作”，单行密码框+“好”/“取消”按钮；关键还原点：冒充 com.apple.helper 标识让用户误以为是 Apple 官方组件，弹窗连续出现两次以提高“真实性”[同族参考]

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 经 AMOS 分发链（ClickFix/假软件页面/恶意广告）投递，用户解包运行 6.8MB 通用胖二进制[parent_event 行为记录]
- Step 2 (身份伪装/绕过): ad-hoc 签名且 signing_id 伪造为 com.apple.helper，直接冒用 Apple 官方命名空间；仅链接 CoreServices 框架减少特征暴露[实测]
- Step 3 (诱骗界面与交互): 弹假系统密码框索取登录口令，输入后假装“验证中”再重弹一次以强化真实性[同族参考]
- Step 4 (关键系统API/命令调用): 处于 UPX 加密边界，api_symbols 为空无法静态列出；同族已知经 osascript/shell 调用访问钥匙串与浏览器数据库[同族参考]
- Step 5 (窃密/持久化/外传): 窃取钥匙串、浏览器 Cookie/密码、加密货币钱包与文件，加密压缩后回传 C2，并可通过 LaunchAgent 持久化[同族参考]

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- code_sig.signing_id = com.apple.helper（adhoc=true）——直接冒用 Apple 命名空间[实测]
- runtimes 含 UPX_PACKED，api_symbols/objc_methods/high_value_strings 全空——壳内全部符号/字符串不可读[实测]
- frameworks 仅 CoreServices、archs=x86_64+arm64、size=6825904[实测]

> **静态 vs 动态边界诚实声明**：“com.apple.helper”伪签名、仅链接 CoreServices 与 UPX 壳事实由静态元数据直接证实；假密码框交互与窃密链路处于 UPX 加密边界内，按 AMOS 家族已知动态行为标注 [同族参考]。
<!-- HARMONYOS_REPRO_END -->
