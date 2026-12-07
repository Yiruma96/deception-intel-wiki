---
title: "[sample] macOS_Poseidon_2024Jun_SwissGovAGOVAccess_DMG_474ee78c（2024-06-28 PoseidonStealer定向瑞士联邦政务认证AGOV-Access.dmg：172KB地理围栏高仿欧洲官方电子身份客户端窃密）"
category: 密码框诱导
platform: macOS
family: Poseidon-SwissGov
sha256: 474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa
archive_sha256: 729d6daf9d85b1103d66e4e178e0fb6adf34f2d316d1e4101a2a33451af121de
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\474ee78c6636ee47\\474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_dmg_delivery", "opaque_lzfse_image"]
coercion_mechanisms: ["gov_eid_impersonation_unverified"]
evasion_techniques: ["lzfse_compression_blocks"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_Poseidon_2024Jun_SwissGovAGOVAccess_DMG_474ee78c（2024-06-28 PoseidonStealer定向瑞士联邦政务认证AGOV-Access.dmg：172KB地理围栏高仿欧洲官方电子身份客户端窃密）

> **一句话画像**：**2024-06-28** 捕获的高精准欧洲政务定向 **`PoseidonStealer`** 实样 **`AGOV-Access.dmg`**（仅 **172.0 KB** 无公证 DMG，标签 `CHE` / `geo`）：精准瞄准瑞士（`CHE`）公民与企业财务人员，仿冒瑞士联邦政府官方电子身份认证应用 **AGOV Access**（正版为移动端 App 而非 172 KB Mac DMG！），诱骗报税/政务登录用户挂载并输入系统密码窃取钥匙串、网银会话与加密钱包。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `Poseidon-SwissGov` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `AGOV-Access.dmg` / `2024-06-28` / `171,970` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `CHE, dmg, geo, macOS, PoseidonStealer` |
| 本地解包实体路径 | [474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/474ee78c6636ee47/474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\474ee78c6636ee47\474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa.dmg`) |
| 本地加密归档包（密码 `infected`） | [474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa.zip`) |
| 挂载主事件档案 | [[[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案]] |

## 2. 实际攻击手法与静态逆向实证

- **跨国“国家级电子政务认证”仿冒实证**：与本库 Android 侧泰国 `Digital Pension`、越南 `THUẾ ĐIỆN TỬ`、土耳其 `e-Devlet`、俄罗斯 `Госуслуги` / `ФНС`、瑞士 `TWINT ID` 及印度 `mParivahan` 跨平台呼应，证明全球政务/税务电子身份是诱骗类木马最高转化诱饵之一。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_gov_eid_client_dmg, geo_targeted_search_ad_phishing`
  - 诱导/胁迫机制：`swiss_federal_agov_access_eid_auth_lure`
  - 规避与对抗特征：`switzerland_che_geofenced_targeting, 172kb_minimal_unsigned_poseidon_dmg`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：精准拦截无官方政务机构公证、体积仅 172 KB 却冒充 `AGOV-Access` 国家级身份认证客户端的 DMG。
  - **HSDR（高敏行为识别）**：实时阻断挂载执行后的循环系统密码框与钥匙串/浏览器凭据外传。
  - **page-tagger / 3B-Agent**：在克隆瑞士政务登录/认证下载页拦截跨平台假客户端诱导。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — DMG 解包返回 unsupported_compression（含 LZFSE 0x80000007），fs_info 为 null，未取得任何 plist/Mach-O/脚本/证书/URL 明文，SG 静态语义判定无据可依，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/474ee78c6636ee47/474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa.dmg)

**实证复核摘要**：本地实样确为 171,970 字节 DMG（SHA-256 校验一致），但解包器对其压缩块返回 unsupported_compression（含 LZFSE 0x80000007），fs_info 为 null，未能取得任何文件系统内容、Mach-O、plist、脚本、证书或 URL。原报告所载 PoseidonStealer 家族归属、AGOV-Access 原始文件名、MalwareBazaar 标签与假密码框/钥匙串窃取行为均无 ground_truth 字节支撑，只能视为未验证情报。静态分析边界止于容器元数据层，需先解决 LZFSE 解压方可复核内部载荷。

**本地磁盘实测证据锚点**：
- 磁盘实样存在且 SHA-256 自校验一致：`474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa`，体积 171,970 字节，魔数 `6276786e00020000`。
- `unpacked_dmg.status` 为 `unsupported_compression:['0x2', '0x80000007', '0xffffffff']`，含 LZFSE 压缩块（0x80000007）且解包失败，`fs_info` 为 `null`。
- ground_truth 未记录任何 Mach-O、plist、脚本、证书、URL 或行为命中，容器内部内容完全未取得。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 载明原始文件名 `AGOV-Access.dmg`、MalwareBazaar 标签 `CHE, dmg, geo, macOS, PoseidonStealer` 与家族 `Poseidon-SwissGov`；ground_truth 仅有哈希命名文件、体积与魔数，无任何标签、原始文件名或家族字段可供核验。
- 原 MD 标注『无代码签名 / 未公证镜像』与 2024-06-28 捕获时间，但 DMG 解包状态为 unsupported_compression（含 LZFSE 0x80000007）、fs_info 为 null，镜像内部与签名链均未被提取，该结论无实测依据。
- 原 MD 的『地理围栏搜索广告投放、仿冒瑞士 AGOV 电子身份客户端、假密码框窃取钥匙串/网银/钱包』画像，在 ground_truth 中找不到任何字符串、URL 或行为命中支撑。
<!-- CLAUDE_AUDIT_END -->
