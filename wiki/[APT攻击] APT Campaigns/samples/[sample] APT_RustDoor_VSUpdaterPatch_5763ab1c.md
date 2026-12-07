---
title: "[sample] APT_RustDoor_VSUpdaterPatch_5763ab1c（朝鲜关联RustDoor 6.96MB Universal Fat Rust后门：假Visual Studio补丁+PDF诱饵脚本+硬编码C2）"
category: APT攻击
platform: macOS
family: RustDoor
sha256: 5763ab1ccadc2724d6ec728926eb4dc574a6005a8456a65035dee5edb3cc2a0a
archive_sha256: 28f3d0e04cecd1e87f2aaa2f37e0c5ac76a32d55f6e6c2039afe64e29d433419
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\5763ab1ccadc2724\\VisualStudioUpdater_Patch"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\RustDoor.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["fake_ide_updater_filename", "hardcoded_c2_fragment", "rust_fat_macho_implant"]
coercion_mechanisms: ["fake_visual_studio_updater_patch_lure"]
evasion_techniques: ["universal_fat_rust_binary", "string_fragmentation_or_obfuscation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] RustDoor与GateDoor伪装Visual Studio更新的朝鲜关联macOS后门.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] RustDoor与GateDoor伪装Visual Studio更新的朝鲜关联macOS后门.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_RustDoor_VSUpdaterPatch_5763ab1c（朝鲜关联RustDoor 6.96MB Universal Fat Rust后门：假Visual Studio补丁+PDF诱饵脚本+硬编码C2）

> **一句话画像**：Bitdefender 披露的朝鲜关联（与 ALPHV 勒索生态交叉）`RustDoor` 实样（6.96 MB Universal Fat Rust 二进制 `VisualStudioUpdater_Patch` + 伴生 `script`）：诱饵脚本先下载并打开 `turkishfurniture[.]blog/job.pdf` 分散注意力，同步拉取无签名 Rust 后门驻留 `LaunchAgents` 并回连硬编码 C2 IP `88[.]214[.]26[.]22` 窃取文档与钱包凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `5763ab1ccadc2724d6ec728926eb4dc574a6005a8456a65035dee5edb3cc2a0a` |
| 归档包 SHA-256 | `28f3d0e04cecd1e87f2aaa2f37e0c5ac76a32d55f6e6c2039afe64e29d433419` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `RustDoor` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `RustDoor/VisualStudioUpdater_Patch` / `6,964,136` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=untitled-dd1ea4130d7fcda2`) |
| 静态高敏行为命中 | `browser_or_wallet_theft, launchd_persist, remote_stage_fetch` |
| 本地解包实体路径 | [VisualStudioUpdater_Patch](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5763ab1ccadc2724/VisualStudioUpdater_Patch) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5763ab1ccadc2724\VisualStudioUpdater_Patch`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [RustDoor.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/RustDoor.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\RustDoor.zip`) |
| 挂载主事件档案 | [[[APT] RustDoor与GateDoor伪装Visual Studio更新的朝鲜关联macOS后门]] |

## 2. 实际攻击手法与静态逆向实证

- **Rust 开发者路径与双 C2 实证**：二进制泄露编译路径 `/Users/ms57/.cargo/registry/.../reqwest-0.11.12` 及两个硬编码地址 `88[.]214[.]26[.]026`、`88[.]214[.]26[.]22`；伴生脚本 `script` 完整呈现“开真 PDF 掩护 + 后台拉取 `Previewers` 赋权运行”链条。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_ide_update_binary, macos_decoy_pdf_shell_loader`
  - 诱导/胁迫机制：`fake_visual_studio_updater_patch_lure, decoy_job_pdf_distraction`
  - 规避与对抗特征：`6_96mb_universal_fat_rust_binary, adhoc_untitled_signature, launchd_persistence`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 二进制虽为 6.96 MB 且大部分不可读，但可见硬编码 hxxp URL 片段、错误上报串与 Rust 构建路径，静态字符串层具备可判定抓手，故保留 SG；诱骗语义仍主要来自文件名而非明文 UI。
- **落盘二进制精确校验**：`SHA-256 = 5763ab1ccadc2724d6ec728926eb4dc574a6005a8456a65035dee5edb3cc2a0a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5763ab1ccadc2724/VisualStudioUpdater_Patch)

**实证复核摘要**：本地实样是 6.96 MB 的 Universal Fat Mach-O Rust 编译产物，以 Visual Studio 更新补丁命名，字符串中残留 hxxp URL 片段、错误上报串与 cargo 构建路径，静态层具备片段级可判定性。取证仅覆盖少量字符串，原报告宣称的诱饵 PDF 域名、LaunchAgents 持久化、钱包窃取与 Ad-Hoc 签名均无本地字节支撑，签名数组为空。其 C2 IP 第四段与实测拼接形态不符，应改写为片段化证据并降低行为断言强度，同时补齐 E8 缺失字段。

**本地磁盘实测证据锚点**：
- 实样 `VisualStudioUpdater_Patch` 为 6,964,136 字节，SHA-256 `5763ab1ccadc2724d6ec728926eb4dc574a6005a8456a65035dee5edb3cc2a0a`，magic `cafebabe` 表明为 Universal Fat Mach-O。
- 字符串含 `hxxp://88[.]214[.]26[.]026/os_versionsrc/main[.]rspwdidgateway/`、`reportError: failed to change dir` 等片段，并引用 `/System/Library/Frameworks/Security[.]framework/Versions/A/Security`。
- 可见 `/Users/ms57/.cargo/registry/src/index[.]crates[.]io-6f17d22bba15001f/...` 构建路径及 `hxxps://codeberg[.]org/flausch/gethostname[.]rs/issues` 链接，证明为 Rust 编译产物；未提取到任何证书。

**自查纠偏记录（较旧版报告修正项）**：
- MD 所称 C2 `88[.]214[.]26[.]22` 未获字节证实；实测仅见 `hxxp://88[.]214[.]26[.]026/os_versionsrc/main[.]rspwdidgateway/` 这一拼接形态，第四段为无效的 `026`，不能直接还原为原报告 IP。
- MD 的 `turkishfurniture[.]blog/job.pdf` 诱饵、`LaunchAgents` 持久化、`browser_or_wallet_theft / launchd_persist / remote_stage_fetch` 静态命中及 Ad-Hoc 签名 `untitled-dd1ea4130d7fcda2` 均未出现在 ground_truth，`bin_certs` 为空。
- MD 的父事件字段写成纯文件名而非 wikilink，并缺 taxonomy/source pool 字段，与 E8 初筛缺失一致；SHA-256 与 6,964,136 字节体积则与实样一致。
<!-- CLAUDE_AUDIT_END -->
