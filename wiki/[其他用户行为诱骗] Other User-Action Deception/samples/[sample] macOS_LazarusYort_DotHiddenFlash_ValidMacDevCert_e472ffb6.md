---
title: "[sample] macOS_LazarusYort_DotHiddenFlash_ValidMacDevCert_e472ffb6（朝鲜Lazarus OSX.Yort实样：持有有效Apple开发者签名Oleg Krasilnikov+点号隐藏Mach-O .Flash Player+截屏与钥匙串窃密）"
category: 高危权限诱导
platform: macOS
family: Lazarus-Yort
sha256: e472ffb6fb34a6085ae0d0e16ea82c0da3660738ebc4fec4770521d1e1f7fcc9
archive_sha256: eaceab72b708a5532c70616131f5f60158123fa51168b28fa6a6d56c1ad1e3c3
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e472ffb6fb34a608\\Flash_Player"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Yort.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["universal_fat_macho_app_payload", "security_framework_linkage"]
coercion_mechanisms: ["fake_flash_player_client_lure", "brand_impersonation_app_bundle"]
evasion_techniques: ["universal_fat_binary_bloat", "dot_prefixed_hidden_binary"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: apt_spearphish_chain
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_LazarusYort_DotHiddenFlash_ValidMacDevCert_e472ffb6（朝鲜Lazarus OSX.Yort实样：持有有效Apple开发者签名Oleg Krasilnikov+点号隐藏Mach-O .Flash Player+截屏与钥匙串窃密）

> **一句话画像**：朝鲜 **Lazarus** 关联 macOS 间谍实样 **`OSX.Yort`**（33.8 MB Universal Fat ObjC）：打包在 `Album.app/Contents/MacOS/.Flash Player`（**利用前导点号 `.` 隐藏可执行文件名**），代码签名标识符冒充 `com.macromedia.Flash Player.app` 且罕见携有真实签发的 Apple 开发者证书 **`Mac Developer: Oleg Krasilnikov (9272GLLGN6)`**，静态同时命中 `KeychainCopyDefault`、加密钱包路径与 `screen_capture` 截屏窃密原语。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `e472ffb6fb34a6085ae0d0e16ea82c0da3660738ebc4fec4770521d1e1f7fcc9` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/Mach-O` / `Lazarus-Yort` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `Yort/B/Album.app/Contents/MacOS/.Flash Player` / `Universal Fat` / `33,770,784` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `com.macromedia.Flash Player.app` |
| Bundle ID / Name | `Mac Developer: Oleg Krasilnikov (9272GLLGN6) com.macromedia.Flash Player` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `objc` / `keychain, wallet, screen_capture` |
| 本地解包实体路径 | [Flash_Player](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e472ffb6fb34a608/Flash_Player) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e472ffb6fb34a608\Flash_Player`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [Yort.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Yort.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Yort.zip`) |
| 挂载主事件档案 | [[[APT] Lazarus组织OSX.WatchCat与OSX.Yort伪装加密货币看盘与交易应用诱导安装植入WebShell远控案]] |

## 2. 实际攻击手法与静态逆向实证

- **合法 Apple 个人开发者证书 + 点号隐藏二进制双层绕过**：通过窃用/注册 `Oleg Krasilnikov (9272GLLGN6)` 合法签名降低 Gatekeeper 警觉，同时在 `Album.app` 内部以 `.Flash Player` 隐藏真实入口并夹带 Flash Player 版本 URL 伪装正常组件。
- **全栈监控能力实证**：单一 33.8 MB 二进制同时整合 `KeychainCopyDefault` 钥匙串提取、钱包窃取与屏幕截取，验证了“白签名不等于良性”的核心评审论据。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_signed_trojan_app_bundle, macos_screen_capture_and_keychain_theft`
  - 诱导/胁迫机制：`album_app_and_flash_player_double_disguise`
  - 规避与对抗特征：`valid_apple_mac_developer_cert_9272GLLGN6, dot_prefixed_hidden_executable_dot_flash_player, 33_8mb_universal_fat_bundle`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检出「`Album.app` 主二进制为前导点号隐藏文件 `.Flash Player`」+「声明 `com.macromedia.Flash Player` 却由个人开发者 `9272GLLGN6` 签发」的强矛盾特征。
  - **HSDR（高敏行为识别）**：拦截相册/播放器伪装应用静默调用 `KeychainCopyDefault` 与后台持续截屏。
  - **3B-Agent**：在加密交易员安装来源不明的第三方看盘/相册应用并触发隐私授权时联动阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 33.8MB Universal Fat Mach-O 仅提取到一条 Security[.]framework 路径字符串、证书链为空，字节层不存在可判定的诱骗 UI 或窃密语义，故剔除 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = e472ffb6fb34a6085ae0d0e16ea82c0da3660738ebc4fec4770521d1e1f7fcc9` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e472ffb6fb34a608/Flash_Player)

**实证复核摘要**：本地字节可确证的是：33,770,784 字节、2 架构 Universal Fat Mach-O，SHA-256 与 MD 一致，且唯一行为字符串为 Security[.]framework 动态库路径。原 MD 最核心的两项结论——有效 Apple 开发者签名（Oleg Krasilnikov / 9272GLLGN6）与钥匙串/钱包/截屏窃密命中——在本轮 ground_truth 中均无对应证据，证书链实测为空。该二进制体量巨大且行为字符串近乎缺失，静态只能停留在架构与框架链接层面；在重新执行 codesign 校验与字符串表、符号表深挖之前，签名与窃密行为必须降级为待验证项，不得作为已证结论继续引用。

**本地磁盘实测证据锚点**：
- 落盘实体 Flash_Player 实测 33,770,784 字节，magic `cafebabe00000002` 为 2 架构 Universal Fat 二进制，SHA-256 `e472ffb6fb34a6085ae0d0e16ea82c0da3660738ebc4fec4770521d1e1f7fcc9` 与 MD 一致。
- bin_certs 为空，本地未提取到任何 Apple 开发者证书或签名标识。
- bin_beh 仅命中 `/System/Library/Frameworks/Security[.]framework/Versions/A/Security` 一条路径引用。

**自查纠偏记录（较旧版报告修正项）**：
- MD 断言代码签名链为 'Mac Developer: Oleg Krasilnikov (9272GLLGN6)'，但 ground_truth 的 bin_certs 为空数组，本地无任何证书可复核，签名结论当前不可信。
- MD 声称静态命中 keychain / wallet / screen_capture，ground_truth 的 bin_beh 仅有一条 Security[.]framework 路径引用；该引用只是钥匙串 API 的常规链接前提，不足以支撑钥匙串窃取或加密钱包路径结论。
- magic `cafebabe00000002` 确证 2 架构 Universal Fat，与 MD 的 33.8MB 体积描述一致（实测 33,770,784 字节），此项可保留。
- MD 路径写作 `.Flash Player`（前导点号），落盘实体文件名为 `Flash_Player`，点号隐藏属性无法在本地取证实体上复核。
- 初筛标记 E8-PLATFORM-NONSTANDARD（platform 写为 macOS/Mach-O 而非规范单值）。
<!-- CLAUDE_AUDIT_END -->
