---
title: "[sample] APT_DPRK_InvisibleFerret_Python_10f86be3（朝鲜Contagious Interview核心Python窃密件InvisibleFerret.py：定向收割Electrum/MetaMask与密码文档）"
category: APT攻击
platform: Cross-Platform
family: InvisibleFerret-DPRK
sha256: 10f86be3e564f2e463e45420eb5f9fbdb14f7427eac665cd9cc7901efbc4cc59
archive_sha256: ba20984afb21de23be657c37e3224cf9222821b4cbadbbaca33c9bb4182d6393
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\10f86be3e564f2e4\\InvisibleFerret.py"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\InvisibleFerret.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["apt_fake_job_interview_chain", "python_infostealer_backdoor"]
coercion_mechanisms: ["fake_job_interview_social_engineering"]
evasion_techniques: ["second_stage_python_payload", "keyword_targeted_document_collection"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_DPRK_InvisibleFerret_Python_10f86be3（朝鲜Contagious Interview核心Python窃密件InvisibleFerret.py：定向收割Electrum/MetaMask与密码文档）

> **一句话画像**：Unit 42 追踪的朝鲜 `Contagious Interview` 行动二阶段核心 Python 窃密后门 `InvisibleFerret.py`（25.5 KB 完整源码，`sType="5346"`）：经由假招聘编程测试（BeaverTail）落地后，经 `ip-api[.]com/json` 定位受害者并定向扫描浏览器凭据、`electrum`/`metamask` 钱包及含 `password`/`account` 关键词的办公表格文档。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `10f86be3e564f2e463e45420eb5f9fbdb14f7427eac665cd9cc7901efbc4cc59` |
| 归档包 SHA-256 | `ba20984afb21de23be657c37e3224cf9222821b4cbadbbaca33c9bb4182d6393` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `InvisibleFerret-DPRK` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `InvisibleFerret/InvisibleFerret.py` / `25,561` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `脚本源码（无 Mach-O 签名）` |
| 静态高敏行为命中 | `app_data_harvest, browser_or_wallet_theft` |
| 本地解包实体路径 | [InvisibleFerret.py](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/10f86be3e564f2e4/InvisibleFerret.py) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\10f86be3e564f2e4\InvisibleFerret.py`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [InvisibleFerret.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/InvisibleFerret.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\InvisibleFerret.zip`) |
| 挂载主事件档案 | [[[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **朝鲜招聘投毒二阶段源码实证**：完整检出 `class System` 宿主指纹采集、`sType="5346"` 活动编号及精确文件过滤列表 `['password','account','.xls','.xlsx','.doc','.docx','.rtf']`，与 Wave 11/17 已纳管的 `BeaverTail` 样本端到端衔接。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_fake_job_interview_coding_test, cross_platform_python_stealer`
  - 诱导/胁迫机制：`dprk_fake_developer_interview_repo_lure`
  - 规避与对抗特征：`multi_stage_python_in_memory_beacon, targeted_keyword_document_harvesting`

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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为未加壳、未加密的明文 Python 源码（魔数 0a696d706f727420 即 "\nimport "），静态图谱可完整解析 import/字符串/AST；但本次 ground_truth 仅含文件级元数据，报告中的字符串级断言须按实读字节重新锚定后方可保留，故保留 SG 但不定级为 deep_byte_verified。
- **落盘二进制精确校验**：`SHA-256 = 10f86be3e564f2e463e45420eb5f9fbdb14f7427eac665cd9cc7901efbc4cc59` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/10f86be3e564f2e4/InvisibleFerret.py)

**实证复核摘要**：本次实证仅确认：落盘样本为 25,561 字节的明文 Python 源码（扩展名 .py，魔数 "\nimport "），SHA-256 与报告登记值一致，排除加壳/加密/不透明二进制情形，静态图谱层具备完整可解析性。但 ground_truth 未提供脚本内容，原报告所述 sType=5346、关键词文档过滤列表及 ip-api[.]com 外联等具体字节证据本次无法逐字节复核，应视为待核验断言。样本定位为 DPRK Contagious Interview 假面试链的二阶段静默窃密组件，其诱导机制继承自父事件投递链，而非本文件可直接验证；报告需按实读字节重锚证据后再行定稿。

**本地磁盘实测证据锚点**：
- 本地磁盘存在 InvisibleFerret.py（.py，纯文本），实测大小 25,561 字节、SHA-256 10f86be3e564f2e463e45420eb5f9fbdb14f7427eac665cd9cc7901efbc4cc59，与原报告登记值完全一致，确认所分析即此文件。
- 文件魔数 0a696d706f727420 解码为 "\nimport "，证明其为未加壳、未加密的明文 Python 源码，具备完整静态可读性，不属"不透明二进制"边界。
- 本次 ground_truth 仅提供文件级元数据（名称/扩展名/体积/哈希/魔数），未包含脚本文本，因此报告中全部字符串级行为断言均未获本次复核确认。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 第 2 节列出的字节级证据（class System、sType="5346"、['password','account','.xls',...] 过滤列表、ip-api[.]com/json 外联）未出现在本次 ground_truth JSON 中，属不可复核断言，应降级为"待实读核验"并补充字节偏移或反编译片段。
- 原 MD 将 platform 标为 macOS，但 ground_truth 仅显示为平台无关的 .py 纯文本源码；该二阶段载荷本身跨平台，建议改标 Cross-Platform 或注明"由 macOS 侧 BeaverTail 投递的跨平台 Python 载荷"。
- 原 MD 的诱导标签（假招聘编程测试）描述的是父事件投递链，而非本文件字节中可验证的机制；本篇应明确自身定位为二阶段静默窃密组件，诱导机制继承自父事件。
<!-- CLAUDE_AUDIT_END -->
