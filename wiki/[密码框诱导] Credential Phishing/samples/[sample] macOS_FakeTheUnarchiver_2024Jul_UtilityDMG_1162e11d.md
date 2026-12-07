---
title: "[sample] macOS_FakeTheUnarchiver_2024Jul_UtilityDMG_1162e11d（2024-07-29 仿Mac装机解压神器TheUnarchiver.dmg：906KB无公证DMG借刚需工具搜索投毒窃密）"
category: 高危权限诱导
platform: macOS
family: FakeUtility-DMG
sha256: 1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b
archive_sha256: 472ef7c6529a682d867c7715e40e231a9f5a96a3b3ab82ffc51523f3a0ec6762
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1162e11df8106c6f\\1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_fake_utility_dmg", "swiftui_fake_password_prompt"]
coercion_mechanisms: ["the_unarchiver_tool_lure", "fake_password_prompt"]
evasion_techniques: ["unsigned_unnotarized_dmg", "display_name_bundle_name_mismatch", "remote_zip_payload_staging"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_FakeTheUnarchiver_2024Jul_UtilityDMG_1162e11d（2024-07-29 仿Mac装机解压神器TheUnarchiver.dmg：906KB无公证DMG借刚需工具搜索投毒窃密）

> **一句话画像**：**2024-07-29** 捕获的 Mac 装机刚需工具仿冒实样 **`TheUnarchiver.dmg`**（906.2 KB 无公证 DMG）：精准仿冒 Mac 用户解压 RAR/7z 最高频下载的经典工具 **The Unarchiver**（正版由 `MacPaw Inc.` 公证且体积逾 20 MB），借搜索引擎竞价广告或伪下载站诱导新装机用户挂载运行并授予高敏权限与开机密码。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeUtility-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `TheUnarchiver.dmg` / `2024-07-29` / `906,244` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1162e11df8106c6f/1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1162e11df8106c6f\1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.dmg`) |
| 本地加密归档包（密码 `infected`） | [1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.zip`) |
| 挂载主事件档案 | [[[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **高频装机刚需工具矩阵补齐**：与本库 `CleanMyMac.dmg`（`Cthulhu`）、`Capcut_Installer_Intel_M1.dmg`（`JaskaGO`）、`ChatGPT_Atlas.dmg`（`AMOS`）、`Google_Chrome_7.26.2.dmg` 共同完整覆盖 macOS 清理/剪辑/AI/浏览器/解压五大刚需搜索投毒场景。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_utility_dmg_installer, macos_search_ad_malvertising_drop`
  - 诱导/胁迫机制：`popular_the_unarchiver_mac_tool_lure`
  - 规避与对抗特征：`906kb_unsigned_utility_dmg, search_engine_seo_malvertising_distribution`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：热门 Mac 工具官网签名白名单库直接检出缺失 `MacPaw` 官方公证且不足 1 MB 的伪 `TheUnarchiver.dmg`。
  - **HSDR（高敏行为识别）**：拦截假解压工具弹出密码窗或跨目录扫描浏览器/钱包文件。
  - **3B-Agent**：针对搜索广告仿冒下载站与 DMG 绕过指引图及时拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 解包字节中存在明文仿冒错位（CFBundleDisplayName=The Unarchiver 而 CFBundleName=CryptoTrade）与 SwiftUI SecureField 密码控件符号，静态层有可判定的诱骗文本锚点，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1162e11df8106c6f/1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.dmg)

**实证复核摘要**：该 DMG 经字节级解包呈双身份结构：显示名与 Bundle ID 冒充 The Unarchiver，实际可执行体为 CryptoTrade，并内含 SwiftUI SecureField 密码控件与 cryptomac[.]dev 的 grabber.zip 外链，具备假密码弹窗窃密的静态特征。证书与脚本为空，与报告“无签名、未公证”相符；但密码回传与窃密链路缺乏动态或网络证据，相关结论应在行为边界内表述。

**本地磁盘实测证据锚点**：
- DMG 解包成功（解压后 1,148,416 字节，含 3 个 Mach-O）；Info.plist 显示 CFBundleIdentifier=Team-Apps.TheUnarchiver、CFBundleDisplayName=The Unarchiver，但 CFBundleName 与 CFBundleExecutable 均为 CryptoTrade（版本 1.0，最低系统 14.3）
- 解包字符串命中 SwiftUI SecureField（含 text/onCommit 构造）与 NSHostingView 符号，表明应用内含自绘密码输入控件
- 解包提取到唯一外链 hxxps://cryptomac[.]dev/download/grabber[.]zip；certs 与 scripts 均为空，与“无签名、未公证”相符

**自查纠偏记录（较旧版报告修正项）**：
- 报告未记录 CFBundleName / CFBundleExecutable 实为 CryptoTrade、与 CFBundleDisplayName=The Unarchiver 的仿冒错位这一关键破绽缺失
- 报告未提及解包字符串中的 SwiftUI SecureField / NSHostingView 符号，未将自绘密码输入界面列为核心证据
- 报告未记录唯一外链 hxxps://cryptomac[.]dev/download/grabber[.]zip（grabber.zip 二级载荷）
- 报告以 MacSync 父事件叙事，但 GT 无进程、网络或回传证据，窃密链路仍属静态推断
<!-- CLAUDE_AUDIT_END -->
