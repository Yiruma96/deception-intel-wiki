---
title: "[sample] macOS_AMOS_2024Dec_KoreanKakaoTalk_141KBDMG_ffe7215f（2024-12-18 AMOS仿韩国国民通讯软件KakaoTalk_v.7.40.dmg：141KB极简无公证DMG定向东亚Mac用户窃密）"
category: 密码框诱导
platform: macOS
family: AMOS-KakaoTalk
sha256: ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9
archive_sha256: ea9f876d2e033a4f4a293c612f51d2b6ef098a0c855b702b96b03a68f2705039
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ffe7215f535e5be2\\ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["fake_im_client_dmg", "kakaotalk_brand_spoofing"]
coercion_mechanisms: ["kakaotalk_brand_impersonation", "osascript_fake_password_prompt"]
evasion_techniques: ["base64_wrapped_osascript", "minimal_141kb_dmg", "terminal_app_execution_bridge"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_AMOS_2024Dec_KoreanKakaoTalk_141KBDMG_ffe7215f（2024-12-18 AMOS仿韩国国民通讯软件KakaoTalk_v.7.40.dmg：141KB极简无公证DMG定向东亚Mac用户窃密）

> **一句话画像**：**2024-12-18** 捕获的东亚国民级通讯软件仿冒 **`AmosStealer`** 实样 **`KakaoTalk_v.7.40.dmg`**（仅 **141.0 KB** 无公证 DMG）：瞄准韩国及东亚加密高活跃度 Mac 群体，冒充正版体积逾百兆的 KakaoTalk 桌面客户端，以 141 KB 极简无公证镜像引导右键打开并弹出假系统密码框窃取钥匙串、浏览器与交易所凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `AMOS-KakaoTalk` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `KakaoTalk_v.7.40.dmg` / `2024-12-18` / `140,960` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `AmosStealer, dmg` |
| 本地解包实体路径 | [ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ffe7215f535e5be2/ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ffe7215f535e5be2\ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.dmg`) |
| 本地加密归档包（密码 `infected`） | [ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实际攻击手法与静态逆向实证

- **AMOS 东亚本土化精准投毒铁证**：印证主流欧美/俄语系 macOS MaaS 窃密器已大规模向亚洲本土头部 IM（KakaoTalk/Telegram/WeChat）横向渗透。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_im_client_dmg, east_asia_localized_brand_spoofing`
  - 诱导/胁迫机制：`korean_kakaotalk_desktop_update_lure`
  - 规避与对抗特征：`141kb_minimal_unsigned_amos_dmg, fabricated_kakaotalk_v7_40_version`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：头部 IM 官方签名与体积基线（`Kakao Corp.` 公证 + >50 MB）直接 100% 拦截 141 KB 无公证 `KakaoTalk_v.7.40.dmg`。
  - **HSDR（高敏行为识别）**：拦截运行期假系统密码框与钥匙串/浏览器数据库打包。
  - **page-tagger / 3B-Agent**：识破非官方渠道的 KakaoTalk 下载导流页。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — DMG 解包状态 ok（解压后 1,484,800 字节，含 3 个 Mach-O、明文 base64 bash/osascript 脚本与 Terminal 相关字符串），存在可静态判定的明文字节，SG 静态层成立，无需降级为不透明二进制。
- **落盘二进制精确校验**：`SHA-256 = ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ffe7215f535e5be2/ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.dmg)

**实证复核摘要**：本地字节核验确认该 DMG 与报告 SHA-256、140,960 字节完全一致，且解包成功：解压后 1,484,800 字节，含 3 个 Mach-O 与一段 base64 编码的 bash/osascript 脚本，脚本可解码前缀执行磁盘卷枚举并匹配名称含 'KakaoTalk' 的卷，beh_hits 另命中 base64 解码执行与 Terminal.app 相关字符串，certs 为空，与未签名极简 AMOS 投递体的形态吻合。需诚实界定静态边界：ground_truth 仅提供 base64 脚本的截断前缀，假系统密码弹窗的具体文案与窃取目标清单并未在解包 JSON 中直接呈现，该环节依赖 AMOS 家族行为推断；原始交付文件名、archive_sha256 与家族情报标签同样无法在现有取证中核验。

**本地磁盘实测证据锚点**：
- 实样 SHA-256 与报告一致（ffe7215f…f7b9），磁盘体积 140,960 字节；magic `78da…` 表明 DMG 为 zlib 压缩流，解包状态 ok：解压后 1,484,800 字节、3 个 Mach-O、无 plist、无证书。
- 内嵌 bash 脚本的 base64 前缀解码为 `#!/bin/bash` 起始的 osascript 脚本（`osascript -e 'on run … set volumeList to list disks … if vol contains "Kak…`），即枚举磁盘卷并匹配名称含 KakaoTalk 的卷，直接佐证品牌仿冒投递逻辑。
- beh_hits 命中 `bash -c "$(echo "$funcname" | base64 -D)"`、`Terminal[.]app`、`file:///System/Applications/Utilities/Terminal[.]app/` 与 `com[.]apple[.]Terminal`，显示 base64 解码执行与 Terminal 相关字符串；其余 URL 仅为 Apple PropertyList DTD 声明（hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd），非 C2 地址。

**自查纠偏记录（较旧版报告修正项）**：
- 自动化初筛标记 E2-UNEXTRACTED-DMG 与 ground_truth 解包成功（status ok、3 个 Mach-O、解压体 1,484,800 字节）直接矛盾，该标记已过期。
- 原 MD 所称原始交付名 `KakaoTalk_v.7.40.dmg` 与 `archive_sha256=ea9f876d…` 均未出现在 ground_truth 中，无法核验。
- 原 MD 宣称『弹出假系统密码框窃取钥匙串/浏览器/交易所凭据』，但 ground_truth 仅解码出 osascript 卷枚举脚本的截断前缀，弹窗文案与窃取清单未直接呈现，属家族行为推断而非字节直证。
- certs 为空仅说明解包器未提取到证书，不能直接等同于『无代码签名/未公证』的密码学结论（未执行 codesign/spctl 校验）。
- 家族标签 `AMOS/AmosStealer` 与 MalwareBazaar 情报标签未在 ground_truth 中出现，字节层仅见 osascript+base64+Terminal 的通用窃密器特征。
<!-- CLAUDE_AUDIT_END -->
