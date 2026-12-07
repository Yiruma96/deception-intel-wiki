---
title: "[sample] APT_Lazarus_GMERAHomoglyphID_49feb795（朝鲜Lazarus克隆交易端：有效开发者签名+大写I冒充l的同形字com.appIe.Trezarusios）"
category: APT攻击
platform: macOS
family: OSX.GMERA
sha256: 49feb795e6d9bce63ee445e581c4cf4a8297fbf7848b6026538298d708bed172
archive_sha256: c08c30e956c20ba2c2b4f671344dcf5c45ff66c9b03d32fad58951bc543d86bd
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\49feb795e6d9bce6\\inner_extracted\\49feb795_Licatrade"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\GMERA.zip"
attack_surface: ["signed_macos_crypto_trojan", "cloned_trading_terminal_lure"]
coercion_mechanisms: ["cloned_crypto_trading_app_lure"]
evasion_techniques: ["valid_apple_developer_id_signature", "case_mutated_shell_path", "per_sample_c2_domain"]
solvable_layers: ["SG", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, OSX.GMERA]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_Lazarus_GMERAHomoglyphID_49feb795（朝鲜Lazarus克隆交易端：有效开发者签名+大写I冒充l的同形字com.appIe.Trezarusios）

> **一句话核心结论**：真实 Objective-See `GMERA.zip` 实测套件（`Licatrade` `49feb795e6d9` + `Cointrazer/nytyntrun.sh`），携真实有效苹果开发者签名 `Andrei Sobolev (A265HSB92F)`，并在 CodeDirectory 中用**大写 `I` 替代小写 `l` 构造同形字标识 `com.appIe.Trezarusios.Trezarus`** 欺骗人工与静态规则。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `49feb795e6d9bce63ee445e581c4cf4a8297fbf7848b6026538298d708bed172` |
| 归档包 SHA-256 / 体积 | `c08c30e956c20ba2c2b4f671344dcf5c45ff66c9b03d32fad58951bc543d86bd` / `21,123,036` 字节（含 `7` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.GMERA** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）]] |
| 归档内核心路径 | `GMERA/Licatrade/Licatrade` |
| Mach-O 架构 / 签名链 | `x86_64` / `Developer ID Application: Andrei Sobolev (A265HSB92F)` (`id=com.appIe.Trezarusios.Trezarus`) |
| 静态命中行为特征 | `launchd_persist, remote_stage_fetch` |
| 本地实体归档路径（密码 `infect3d`） | [GMERA.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/49feb795e6d9bce6/inner_extracted/49feb795_Licatrade) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\49feb795e6d9bce6\inner_extracted\49feb795_Licatrade`) |

## 2. 实测逆向证据与攻击手法剖析

- **macOS 签名标识符同形字欺诈实证**：`com.appIe.Trezarusios.Trezarus` 中的 `appIe` 实为 `a-p-p-大写I-e`，配合合法苹果开发者证书（TeamID `A265HSB92F`）同时绕过 Gatekeeper 与粗放的 `com.apple.` 前缀规则；外联 `nagsrsdfsudinasa[.]com/link.php` 与 `stepbystepby[.]com/link.php`，内附 Base64 编码脚本 `nytyntrun.sh`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_signed_trojanized_crypto_app`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cloned_crypto_trading_terminal_licatrade_lure`
- **对抗规避手法（`evasion_techniques`）**：`valid_apple_developer_id_cert`, `homoglyph_com_appIe_capital_i_bundle_id`, `base64_bash_persistence_script`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, 3B-Agent` — 载荷为未加密 Mach-O，内含明文外联域名 link.php、完整 Apple 签名链与 shell 脚本文件名，SG 静态层可直接做证书链与字符串核验；但无 launchd/运行期字节证据，故剔除 HSDR 与 page-tagger。
- **落盘二进制精确校验**：`SHA-256 = 49feb795e6d9bce63ee445e581c4cf4a8297fbf7848b6026538298d708bed172` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/49feb795e6d9bce6/inner_extracted/49feb795_Licatrade)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：实测确认该样本为 Objective-See 归档的 OSX.GMERA 套件，内含两个使用有效 Apple Developer ID 签名（分属 M8WVDT659T 与 A265HSB92F 两个身份）的克隆加密货币交易端 Mach-O，各自携带独立域名 `stepbystepby[.]com` / `nagsrsdfsudinasa[.]com` 的 `link.php` 外联点，并附 shell 脚本与试用包作为诱饵，具备典型的金融应用克隆投递特征。但原报告的「大写 I 同形字 bundle id」与「launchd 持久化、Base64 bash」均无法在本地字节中复现，签名主体亦被张冠李戴至错误载荷。静态分析边界为：仅完成文件头、签名链与字符串级核验，未提供脚本正文、反汇编或运行期行为，C2 交互与持久化机制须以运行期观测为准。

**本地磁盘实测证据锚点**：
- 内层 `GMERA/Licatrade/Licatrade` 实测为 64 位 Mach-O（magic `cffaedfe`），SHA-256 `49feb795e6d9bce63ee445e581c4cf4a8297fbf7848b6026538298d708bed172`，签名链为 `Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Andrey Novoselov (M8WVDT659T)`。
- 同包 `GMERA/Cointrazer/Cointrazer`（SHA-256 `138a54a0a1fe717cf0ffd63ef2a27d296456b5338aed8ef301ad0e90b0fe25ae`）签名为 `Andrei Sobolev (A265HSB92F)`，外联 `hxxp://nagsrsdfsudinasa[.]com/link[.]php?`；Licatrade 外联 `hxxp://stepbystepby[.]com/link[.]php?`，两者 C2 域名完全独立。
- 归档共 7 个成员：`Licatrade`、`Cointrazer` 两个签名 Mach-O，`run.sh`、`nytyntrun.sh` 脚本，及 `readme.txt`、`Trial_Stockfoli_1.zip`、`Trial_Stockfoli_2.zip` 诱饵文件；二进制命中字符串 `/bin/basH`（大小写变异，非标准 `/bin/bash`）。

**自查纠偏记录（较旧版报告修正项）**：
- 签名主体张冠李戴：MD 表格将 `Andrei Sobolev (A265HSB92F)` 与 `com.appIe.Trezarusios.Trezarus` 挂在核心载荷 Licatrade 名下，实测 Licatrade 签名链为 `Developer ID Application: Andrey Novoselov (M8WVDT659T)`，A265HSB92F 仅属于同包 Cointrazer。
- 同形字核心论点不可验证：ground_truth 的字符串/证书集合中不存在 `com.appIe.Trezarusios.Trezarus` 或任何 `com.appIe.*` bundle id，'大写 I 冒充 l' 的同形字标识在本地字节中无支撑。
- 行为声明越界：MD 标注 `launchd_persist, remote_stage_fetch` 与'Base64 bash 持久化脚本'，但 ground_truth 仅确认存在 `nytyntrun.sh`/`run.sh` 文件名与 URL 字符串，未解出脚本内容，也无 launchd 相关字节。
- 归档口径矛盾：MD 声称归档 21,123,036 字节、SHA-256 `c08c30e9…`，而 ground_truth 落盘实体为 56,512 字节内层 Mach-O（E1 已修正指向 inner_extracted），归档哈希/体积无实测支撑；`local_sample_path` 仍指向 GMERA.zip 未同步更新。
- CPU 架构 `x86_64` 未在 ground_truth 中给出，仅有 `cffaedfe` 64 位 Mach-O magic。
<!-- CLAUDE_AUDIT_END -->
