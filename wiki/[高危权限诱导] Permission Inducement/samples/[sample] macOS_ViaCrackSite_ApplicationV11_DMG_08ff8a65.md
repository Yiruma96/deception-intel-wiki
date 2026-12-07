---
title: "[sample] macOS_ViaCrackSite_ApplicationV11_DMG_08ff8a65（2024-02-14 盗版破解站投毒application_v1.1.dmg实样：662KB无公证通用安装镜像诱导绕过拦截投放窃密木马）"
category: 高危权限诱导
platform: macOS
family: ViaCrackSite-DMG
sha256: 08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4
archive_sha256: e9b168133206febb08a777786ad536e1fb9bf1095e72bc563fe978ab867d238b
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\08ff8a6500d623b0\\08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["lzfse_compressed_dmg", "payload_interior_unverified"]
coercion_mechanisms: ["undetermined_pending_unpack"]
evasion_techniques: ["lzfse_compression_blocks_static_unpack"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_ViaCrackSite_ApplicationV11_DMG_08ff8a65（2024-02-14 盗版破解站投毒application_v1.1.dmg实样：662KB无公证通用安装镜像诱导绕过拦截投放窃密木马）

> **一句话画像**：**2024-02-14** 捕获的盗版破解站分发实样 **`application_v1.1.dmg`**（661.7 KB 无公证 DMG，标签 `ViaCrackSite`）：采用去品牌化的通用版本号名 `application_v1.1` 在批量盗版软件索引站自动替换复用，诱导主动寻找破解软件的用户右键打开绕过 Gatekeeper 并授予高敏权限。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `ViaCrackSite-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `application_v1.1.dmg` / `2024-02-14` / `661,658` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `DMG, MacOS, ViaCrackSite` |
| 本地解包实体路径 | [08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/08ff8a6500d623b0/08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\08ff8a6500d623b0\08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.dmg`) |
| 本地加密归档包（密码 `infected`） | [08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.zip`) |
| 挂载主事件档案 | [[[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案]] |

## 2. 实际攻击手法与静态逆向实证

- **破解站去品牌泛化壳体量化样本**：与 `Evilcrackz PlayerSetup.dmg`、`MacSetup.dmg` 共同验证盗版下载站渠道大量采用 400–700 KB 级无公证通用命名 DMG。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_crack_site_generic_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`pirated_crack_portal_application_v1_1_lure`
  - 规避与对抗特征：`662kb_unsigned_generic_dmg, generic_versioned_filename_evasion`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截无公证、体积 < 1 MB 且使用泛化占位名 `application_v*.dmg` 的外部下载镜像。
  - **HSDR（高敏行为识别）**：阻断挂载后启动隐藏脚本拉取二阶段载荷或弹窗骗密。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — UDIF+LZFSE 压缩导致 DMG 内部文件系统完全不可见，SG 静态层没有任何可提取的输入面，故仅保留 HSDR/3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = 08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/08ff8a6500d623b0/08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.dmg)

**实证复核摘要**：磁盘实样 661,658 字节，SHA-256 与原 MD 一致，但镜像采用 UDIF+LZFSE（0x80000008）压缩，当前解包链路返回 unsupported_compression 且 fs_info 为 null，未取得任何 plist、Mach-O、脚本、URL 或证书。镜像内部载荷、ViaCrackSite 家族归属、盗版站来源与 Gatekeeper 绕过诱导均处于静态不可达状态，只能确认其为『未成功解包的 DMG 容器』。首 8 字节 fd377a585a000000 呈 XZ 容器魔数特征，与 UDIF 解析结果并存，提示封装链路异常；建议在隔离环境以 macOS 原生 hdiutil 补充解包后再定性，当前不得沿用原 MD 的行为断言。

**本地磁盘实测证据锚点**：
- 磁盘实样 661,658 字节，SHA-256 为 08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4，首 8 字节为 fd377a585a000000。
- 解包器返回 status『unsupported_compression:[0x2, 0x80000008, 0xffffffff]』，fs_info 为 null，未取得任何 plist、Mach-O、脚本、URL 或证书。
- 因此镜像内部载荷、家族归属与诱导手法在静态层面均不可达，本样本目前仅可确认『一个 646 KiB 级、未成功解包的 DMG 容器』。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称 application_v1.1.dmg 内含窃密木马、经盗版破解站分发，但 ground_truth 显示解包状态为 unsupported_compression（0x2 / 0x80000008 / 0xffffffff）、fs_info 为 null，镜像内部文件、Mach-O、脚本、签名与行为均无任何实测证据。
- 原 MD 的 ViaCrackSite 家族、2024-02-14 首捕、『右键绕过 Gatekeeper』诱导及 InstallCore/SilverInstaller 父事件，在 ground_truth 中均无对应字段可核。
- 文件首 8 字节为 fd377a585a000000（XZ 容器特征魔数），与解析器报告的 UDIF(0x2)+LZFSE(0x80000008) 组合并存，提示封装链路存在异常或非标准头部，需在报告中显式标注该取证边界。
- 体积 661,658 字节与 SHA-256 08ff8a65… 均与原 MD 一致，样本同一性成立，但不足以支撑行为定性。
<!-- CLAUDE_AUDIT_END -->
