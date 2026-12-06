---
title: "[sample] APT_DPRK_InvisibleFerret_Python_10f86be3（朝鲜Contagious Interview核心Python窃密件InvisibleFerret.py：定向收割Electrum/MetaMask与密码文档）"
category: APT攻击
platform: macOS
family: InvisibleFerret-DPRK
sha256: 10f86be3e564f2e463e45420eb5f9fbdb14f7427eac665cd9cc7901efbc4cc59
archive_sha256: ba20984afb21de23be657c37e3224cf9222821b4cbadbbaca33c9bb4182d6393
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\10f86be3e564f2e4\InvisibleFerret.py"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\InvisibleFerret.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - apt_fake_job_interview_coding_test
  - cross_platform_python_stealer
coercion_mechanisms:
  - dprk_fake_developer_interview_repo_lure
evasion_techniques:
  - multi_stage_python_in_memory_beacon
  - targeted_keyword_document_harvesting
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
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
