---
title: "[sample] macOS_MB_FakeWSJ_WallStreetJournal_DMG_ab631968（仿华尔街日报WSJ macOS磁盘映像实样：179KB Ad-Hoc签名DMG借财经新闻品牌诱骗金融高管挂载窃密）"
category: 密码框诱导
platform: macOS
family: FakeWSJ-Stealer-DMG
sha256: ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae
archive_sha256: 58f1699e092f768b12aff277c2aaad219babedfb9802d5675a2f8981eb1e29fc
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ab6319681e94ab31\\ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_fake_brand_dmg", "unsigned_app_bundle"]
coercion_mechanisms: ["wall_street_journal_brand_impersonation"]
evasion_techniques: ["fake_brand_dmg_container", "no_scripts_urls_or_certs", "payload_hidden_in_embedded_machos"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] macOS_MB_FakeWSJ_WallStreetJournal_DMG_ab631968（仿华尔街日报WSJ macOS磁盘映像实样：179KB Ad-Hoc签名DMG借财经新闻品牌诱骗金融高管挂载窃密）

> **一句话画像**：本地 MalwareBazaar macOS 样本库捕获的财经媒体仿冒实样 **`WSJ`**（179.2 KB DMG，内部 Ad-Hoc 签名标识 **`WSJ-9bd99684c76ca7998cde26789248b95af0439591`**）：冒充知名财经媒体《华尔街日报》（Wall Street Journal）桌面客户端或付费研报阅读器，专门面向金融、投资与高管人群投放，诱导挂载并绕过拦截运行后窃取系统口令与浏览器金融会话。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `FakeWSJ-Stealer-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.dmg` / `DMG` / `179,197` 字节 |
| 代码签名链 / CodeSign ID | `Ad-Hoc 临时签名` / `WSJ-9bd99684c76ca7998cde26789248b95af0439591` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ab6319681e94ab31/ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ab6319681e94ab31\ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.dmg`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.zip`) |
| 挂载主事件档案 | [[[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案]] |

## 2. 实际攻击手法与静态逆向实证

- **“品牌短名 + 随机哈希”Ad-Hoc DMG 生成器特征**：与同库捕获的 `installer-71fa92e3...`（`013c6bba`）和 `Launcher-19a9b3b7...`（`12f1e8ea`）采用完全一致的 `<LureName>-<40位哈希>` Ad-Hoc 签名命名范式，印证黑产通过自动化构建流水线批量换皮财经/办公品牌 DMG。
- **179 KB 极小体积异常**：真实媒体客户端远大于 179 KB，极易被 `SG` 体积与公证双维度识别。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_brand_dmg_installer, macos_credential_stealer`
  - 诱导/胁迫机制：`wall_street_journal_wsj_financial_media_lure`
  - 规避与对抗特征：`179kb_adhoc_signed_wsj_hex_id_dmg, lightweight_stager_inside_dmg`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：精准拦截无 Dow Jones/WSJ 官方公证、体积 < 500 KB 且带 `<Brand>-<40hex>` Ad-Hoc 临时签名的伪造财经客户端 DMG。
  - **HSDR（高敏行为识别）**：阻断挂载执行后发起的密码窗弹窗与钥匙串/Cookie 窃取。
  - **3B-Agent**：对要求下载 `.dmg` 查看新闻或财经研报的异常导流页发出高危提示。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — DMG 虽成功解包，但只得到 bundle 元数据；内部 3 个 Mach-O 没有任何行为明文、URL、脚本或证书，SG 静态层没有可验证的恶意内容信号，故剔除 SG 静态层结论。
- **落盘二进制精确校验**：`SHA-256 = ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ab6319681e94ab31/ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.dmg)

**实证复核摘要**：本地 DMG 已成功解包，确认它是 179,197 字节的容器，内含 bundle 标识 com.utils.WSJ、名称 WSJ 的应用与 3 个 Mach-O；但解包结果中脚本、URL、证书均为空，仅有 plist 样板串。仿冒华尔街日报的品牌元数据可以验证，但原报告所补全的 ad-hoc 签名标识、系统口令与浏览器金融会话窃取能力，在 ground_truth 中没有任何行为证据。内部 Mach-O 内容不可静态展开，故无法确认假密码弹窗是否存在，只能按品牌仿冒容器归于静默窃密子赛道并声明静态边界。

**本地磁盘实测证据锚点**：
- 实样 ab631968...dmg 在本地存在，大小为 179,197 字节，解包状态为 ok，解压后 1,398,784 字节。
- 解包 plist 显示 CFBundleIdentifier com.utils.WSJ、CFBundleName WSJ、CFBundleExecutable WSJ、LSMinimumSystemVersion 10.15，内含 3 个 Mach-O。
- scripts、urls、certs 均为空，beh_hits 仅有一条 Apple plist DTD 样板串，未见假密码框、网页登录框或银行覆盖层字节证据。

**自查纠偏记录（较旧版报告修正项）**：
- 自动化初筛标记 E2-UNEXTRACTED-DMG 与 ground_truth 不符：解包状态为 ok，解压后 1,398,784 字节，已取得 plist 与 3 个 Mach-O。
- 原 MD 声称样本具有 Ad-Hoc 签名标识 WSJ-9bd99684c76ca7998cde26789248b95af0439591，但 ground_truth 的 certs 为空，签名标识无法核实。
- 原 MD 称其窃取系统口令与浏览器金融会话、面向金融高管投放，但解包结果 scripts、urls 为空且没有任何行为字符串，相关能力与投放方式均属未经证实的推断。
<!-- CLAUDE_AUDIT_END -->
