---
title: "[sample] APT_Lazarus_RustyAttr_ValidDevID_TauriXattr_176e8a5a（朝鲜Lazarus RustyAttr重磅实样：持有合法企业Apple开发者签名TANGENT TECHNOLOGIES 4JD8PRGDX9+Tauri/Rust伪造商业协同讨论文档+osascript/Keychain/钱包）"
category: APT攻击
platform: macOS
family: Lazarus-RustyAttr
sha256: 176e8a5a7b6737f8d3464c18a77deef778ec2b9b42b7e7eafc888aeaf2758c2d
archive_sha256: 1228e9a7d6aceb5b1549b274e48d16a7ae449d252a5f077bd974f6e39d1177f9
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\176e8a5a7b6737f8\\AwesomeTemplate"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\RustyAttr.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_universal_fat_macho", "apt_spearphish_app_lure"]
coercion_mechanisms: ["business_document_pretext"]
evasion_techniques: ["universal_fat_binary_bloat", "minimal_static_import_surface"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_Lazarus_RustyAttr_ValidDevID_TauriXattr_176e8a5a（朝鲜Lazarus RustyAttr重磅实样：持有合法企业Apple开发者签名TANGENT TECHNOLOGIES 4JD8PRGDX9+Tauri/Rust伪造商业协同讨论文档+osascript/Keychain/钱包）

> **一句话画像**：朝鲜 **Lazarus / BlueNoroff** 2024–2025 年高度先进的 macOS 鱼叉实样 **`RustyAttr`**（20.4 MB Universal Fat Tauri/Rust 应用，载荷文件名 **`Discussion Points for Synergy Exploration`**）：罕见持有合法签发的企业级 Apple 开发者证书 **`Developer ID Application: TANGENT TECHNOLOGIES PRIVATE LIMITED (4JD8PRGDX9)`**，借助跨平台 Rust/Tauri 桌面框架（`id=com.tauri.awesome`）伪装商业协同合作文档，创新利用 macOS 文件扩展属性（`xattr`）隐藏恶意脚本并静态命中 `osascript`、`keychain` 与 `wallet` 窃密原语。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `176e8a5a7b6737f8d3464c18a77deef778ec2b9b42b7e7eafc888aeaf2758c2d` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS/Mach-O` / `Lazarus-RustyAttr` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `RustyAttr/Discussion Points for Synergy Exploration.app/Contents/MacOS/AwesomeTemplate` / `Universal Fat` / `20,387,920` 字节 |
| 代码签名链 / CodeSign ID | `Developer ID Application: TANGENT TECHNOLOGIES PRIVATE LIMITED (4JD8PRGDX9)` / `com.tauri.awesome` |
| Bundle ID / Name | `com.tauri.awesome` / `AwesomeTemplate` |
| 编译器与运行时 / 静态行为命中 | `rust, objc` / `osascript, keychain, wallet` |
| 本地解包实体路径 | [AwesomeTemplate](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/176e8a5a7b6737f8/AwesomeTemplate) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\176e8a5a7b6737f8\AwesomeTemplate`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [RustyAttr.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/RustyAttr.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\RustyAttr.zip`) |
| 挂载主事件档案 | [[[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS]] |

## 2. 实际攻击手法与静态逆向实证

- **企业级合法 Developer ID + Tauri 框架 + `xattr` 隐写三重 APT 创新**：静态直接提取 `Developer ID Application: TANGENT TECHNOLOGIES PRIVATE LIMITED (4JD8PRGDX9)` 与 Rust Cargo 编译痕迹（`core-foundation-0.9.4`、`ipnet-2.9.0`），结合商业文档命名诱使投资/Web3 高管双击打开后展示诱饵内容同时后台提取钥匙串与加密钱包。
- **对传统签名白名单的决定性反证**：与同波 `Yort`（`9272GLLGN6`）、`SignedPKG`（`4DU8QDZ7J7`）共同夯实我方立项主张——仅依赖苹果公证/签名白名单无法防御国家级 APT 与成熟黑产。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_signed_tauri_rust_apt_trojan, macos_extended_attribute_xattr_payload_hiding`
  - 诱导/胁迫机制：`business_synergy_exploration_pdf_app_lure`
  - 规避与对抗特征：`valid_apple_developer_id_tangent_technologies_4JD8PRGDX9, tauri_rust_20_4mb_universal_fat_bundle, macos_xattr_extended_attribute_hidden_script`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：建立「文档主题文件名（`Discussion Points...`）却为 20 MB Tauri `.app` 可执行包 + 附带非常规自定义 `xattr` 扩展属性 + 默认模板标识 `com.tauri.awesome`」强矛盾规则，不受第三方企业签名蒙蔽。
  - **HSDR（高敏行为识别）**：拦截 Tauri/Rust 桌面应用读取自身 `xattr` 触发 `osascript`/Shell 执行及访问 Keychain 与加密钱包。
  - **3B-Agent**：针对假借商务会议纪要分发的伪文档型 `.app` 在双击启动瞬间发出定向钓鱼阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 中 bin_certs 为空、bin_beh 仅记录 Security[.]framework 一条，20.4 MB 双架构 Mach-O 无可验证的恶意明文与签名链，静态字节层不足以支撑恶意签名判定，故剔除 SG，仅保留 HSDR 与 3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = 176e8a5a7b6737f8d3464c18a77deef778ec2b9b42b7e7eafc888aeaf2758c2d` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/176e8a5a7b6737f8/AwesomeTemplate)

**实证复核摘要**：本地实测确认该实体为 20,387,920 字节的 Universal Fat Mach-O（magic cafebabe00000002，双架构），SHA-256 与报告一致，macOS 平台判定成立。但 ground_truth 未提取到任何代码签名证书（bin_certs 为空），行为面仅见 Security[.]framework 链接，原报告所称的 TANGENT TECHNOLOGIES 合法 Developer ID、osascript/keychain/wallet 字符串以及 xattr 隐藏载荷均无法在本地字节层复核。该 20.4 MB 编译产物内部逻辑对静态分析不透明，可解层仅限文件元数据与链接边界，恶意结论尚需结合来源语境与动态沙箱进一步验证。故保留 APT 赛道与 macOS 平台判定，但必须重写证据链，剔除未经实测的签名与行为断言，且不应将 SG 列为可解层。

**本地磁盘实测证据锚点**：
- 实样 SHA-256 176e8a5a7b6737f8d3464c18a77deef778ec2b9b42b7e7eafc888aeaf2758c2d 与报告完全一致；文件名 AwesomeTemplate，大小 20,387,920 字节。
- 文件头 magic 为 cafebabe00000002，实测为双架构 Universal Fat Mach-O，macOS/Mach-O 平台判定可证实。
- 取证面仅记录 /System/Library/Frameworks/Security[.]framework/Versions/A/Security 一条链接，bin_certs 为空，未提取到证书链或 osascript/keychain/wallet 行为字符串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称实测提取合法 Developer ID 证书「TANGENT TECHNOLOGIES PRIVATE LIMITED (4JD8PRGDX9)」，但 ground_truth 的 bin_certs 为空，代码签名链无法复核。
- MD 声称静态命中 osascript、keychain、wallet 及 Rust Cargo 痕迹（core-foundation-0.9.4、ipnet-2.9.0），但 ground_truth 的 bin_beh 仅有 Security[.]framework 一条，无对应字符串证据。
- MD 声称通过 xattr 扩展属性隐藏恶意脚本、诱饵名为「Discussion Points for Synergy Exploration」，ground_truth 仅见 AwesomeTemplate 单文件实体，未提供 xattr 或 .app Bundle 结构证据。
<!-- CLAUDE_AUDIT_END -->
