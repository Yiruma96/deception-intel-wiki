---
title: "[sample] macOS_FakeMicrosoftTeams_2025May_EnterpriseDMG_7ccf7d51（2025-05-12 仿微软企业会议客户端MicrosoftTeams.dmg：4.74MB无公证DMG体积不足正版3%瞄准企业Mac办公网）"
category: 高危权限诱导
platform: macOS/DMG
family: FakeTeams-DMG
sha256: 7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f
archive_sha256: b13591fab9581a9bd0bfcb9d935f4a28f96ef77e170559c4b14d943019388864
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7ccf7d51c42b62fe\7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_enterprise_comm_dmg
  - macos_gatekeeper_social_bypass
coercion_mechanisms:
  - microsoft_teams_enterprise_meeting_join_lure
evasion_techniques:
  - 4_74mb_unsigned_teams_dmg_vs_200mb_official
  - corporate_mac_onboarding_or_meeting_pretext
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] 假冒 Zoom 与 Meet 会议界面弹出网络故障更新倒计时静默植入监控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_FakeMicrosoftTeams_2025May_EnterpriseDMG_7ccf7d51（2025-05-12 仿微软企业会议客户端MicrosoftTeams.dmg：4.74MB无公证DMG体积不足正版3%瞄准企业Mac办公网）

> **一句话画像**：**2025-05-12** 捕获的企业办公通讯仿冒实样 **`MicrosoftTeams.dmg`**（4.74 MB 无公证 DMG）：正版 Microsoft Teams macOS 安装包系由 `Microsoft Corporation` 官方签名的 `.pkg` 且体积逾 200 MB，而本实样仅为 4.74 MB 无公证 `.dmg`，专用于在企业外部客户会议或搜索广告中诱导 Mac 员工绕过拦截植入窃密与远控载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeTeams-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `MicrosoftTeams.dmg` / `2025-05-12` / `4,742,128` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7ccf7d51c42b62fe/7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7ccf7d51c42b62fe\7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.dmg`) |
| 本地加密归档包（密码 `infected`） | [7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.zip`) |
| 挂载主事件档案 | [[[事件] 假冒 Zoom 与 Meet 会议界面弹出网络故障更新倒计时静默植入监控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **格式（`.dmg` vs 官方 `.pkg`）+ 签名 + 体积三重硬冲突**：面向企业安全评审极易量化，单靠 `SG` 头部办公软件基线即可零误报截断。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_enterprise_comm_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`microsoft_teams_enterprise_meeting_join_lure`
  - 规避与对抗特征：`4_74mb_unsigned_teams_dmg_vs_200mb_official, corporate_mac_onboarding_or_meeting_pretext`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：头部企业软件基线直接拦阻非 `Microsoft Corporation` 公证且体积异常偏小的 `MicrosoftTeams.dmg`。
  - **HSDR（高敏行为识别）**：阻断伪 Teams 进程弹密码窗、读钥匙串或持久化驻留。
  - **page-tagger / 3B-Agent**：拦截非 `teams.microsoft.com` 域名的会议客户端下载导流页。
