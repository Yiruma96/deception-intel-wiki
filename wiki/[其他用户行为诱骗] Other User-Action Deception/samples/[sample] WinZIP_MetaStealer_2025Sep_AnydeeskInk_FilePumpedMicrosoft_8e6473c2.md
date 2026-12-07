---
title: "[sample] WinZIP_MetaStealer_2025Sep_AnydeeskInk_FilePumpedMicrosoft_8e6473c2（2025-09-12 MetaStealer仿微软microsoft.zip实样：经双e拼写仿冒域anydeesk[.]ink投递+文件膨胀file-pumped对抗杀软）"
category: 密码框诱导
platform: Windows
family: MetaStealer
sha256: 8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448
archive_sha256: a518206153ad691abc3bf667f2fe9790675e2c8bca869bdc65a0abdce8bfec2a
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8e6473c26b957b17\\8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["single_exe_zip_delivery", "microsoft_brand_masquerade"]
coercion_mechanisms: ["trusted_brand_impersonation"]
evasion_techniques: ["trusted_brand_filename_masquerade", "archive_payload_concealment"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WinZIP_MetaStealer_2025Sep_AnydeeskInk_FilePumpedMicrosoft_8e6473c2（2025-09-12 MetaStealer仿微软microsoft.zip实样：经双e拼写仿冒域anydeesk[.]ink投递+文件膨胀file-pumped对抗杀软）

> **一句话画像**：**2025-09-12** 捕获的 **`MetaStealer`** 压缩包实样 **`microsoft.zip`**（5.46 MB，标签 `anydeesk-ink`、`file-pumped`）：先借单字母重复拼写仿冒域 **`anydeesk[.]ink`**（仿冒远程协作软件 AnyDesk）引流下载伪装成微软组件的 `microsoft.zip`，再对内部可执行载荷实施 `file-pumped` 体积膨胀规避云查杀，运行后全面窃取企业终端浏览器、邮件客户端与加密钱包凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/Archive` / `MetaStealer` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `microsoft.zip` / `2025-09-12` / `5,458,624` 字节 |
| 形态 / 签名链 / CodeSign ID | `Script/Archive` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `anydeesk-ink, file-pumped, MetaStealer, zip` |
| 本地解包实体路径 | [8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8e6473c26b957b17/8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8e6473c26b957b17\8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip`) |
| 本地加密归档包（密码 `infected`） | [8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip`) |
| 挂载主事件档案 | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实际攻击手法与静态逆向实证

- **拼写仿冒热门远控域（`anydeesk[.]ink`）+ 品牌错配载荷（`microsoft.zip`）+ 体积膨胀三重叠甲**：连同 Wave 34 的 `Video_0045.mp4.zip`（750 MB 膨胀）完整刻画 `MetaStealer` 团伙的工程化免杀打法。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`typosquat_rmm_domain_stealer_delivery, file_pumped_archive_av_evasion`
  - 诱导/胁迫机制：`typosquatted_anydeesk_ink_plus_microsoft_zip_lure`
  - 规避与对抗特征：`double_e_typosquat_anydeesk_ink, file_pumped_5_46mb_compressed_zip`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：URL 模糊匹配拦截 `anydeesk[.]ink` 类头部远控仿冒域，并由 ZIP 目录头压缩比检测识别 `file-pumped` 膨胀体。
  - **HSDR（高敏行为识别）**：拦截解压出的未签名 `microsoft.*` 载荷读取 Chrome/Edge/Outlook 凭据库。
  - **3B-Agent**：针对仿冒 AnyDesk 站点却推下载 `microsoft.zip` 的严重品牌背离即刻预警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 内层 microsoft.exe 未解包出明文行为字节，仅有 ZIP 容器元数据，无法支撑 SG 静态判定，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8e6473c26b957b17/8e6473c26b957b17e1510152359218990d00dfeaa166488df384e790078b6448.zip)

**实证复核摘要**：本地取证仅能确认该样本为 5,458,624 字节的 ZIP 容器，且 SHA-256 与磁盘文件一致；解包仅见单一成员 microsoft.exe，top_payloads 为空，内层 PE 未提供任何字节、哈希或字符串。原报告中的 anydeesk[.]ink 双 e 仿冒域、file-pumped 膨胀规避、MetaStealer 家族归属与 2025-09-12 捕获时间均无 ground_truth 支撑，只能视为外部情报标签；其“未公证镜像”等 macOS 话术与 Windows 可执行载荷自相矛盾。静态可判定事实只到“以微软品牌命名的单文件压缩投递包”，无假密码弹窗、网页登录框或银行覆盖层的任何 UI 证据，故不满足 SG 静态层前提，分析边界止于容器元数据与未验证的行为假设。

**本地磁盘实测证据锚点**：
- 磁盘实样 SHA-256 为 8e6473c2…b6448，大小 5,458,624 字节，魔数 504b0304，确认为 ZIP 容器。
- 解包记录 total_members=1，唯一成员为 microsoft.exe，top_payloads 为空，未产出内层 PE 的任何字节、哈希或字符串。
- ground_truth 无 URL/域名/签名/家族字段，anydeesk[.]ink 等 IOC 与 MetaStealer 归属均不可由本地字节验证。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 把 anydeesk[.]ink 双 e 仿冒域、file-pumped、MetaStealer 家族与 2025-09-12 捕获时间写成实测结论，但 ground_truth 只有 ZIP 容器元数据，没有任何域名、家族或行为字符串记录。
- MD 另列 archive_sha256 a518…ec2a，与磁盘实样 8e6473…b6448 不一致且无 ground_truth 佐证；“已永久解包落盘、已交叉核验”与 top_payloads 为空及自动化标记 E2-UNEXTRACTED-ZIP 直接矛盾。
- MD 的“无代码签名 / 未公证镜像”属 macOS 镜像话术，与成员 microsoft.exe 及 Windows/Archive 平台自相矛盾；样本又挂靠 MalwareBazaar_MacLocal 池与 macOS XLoader 父事件，平台溯源混乱。
- “5.46 MB file-pumped”实为外层 ZIP 体积，ground_truth 未提供内层 exe 大小，文件膨胀规避无法证明。
<!-- CLAUDE_AUDIT_END -->
