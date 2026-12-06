---
title: "[sample] macOS_FakeMeetenApp_2024Nov_MeetingTrapDMG_2f516082（2024-11-21 虚构视频面试软件MeetenAppSetup.dmg：6.52MB无公证DMG关联134.209.242.56诱骗高管与Web3人员安装窃密）"
category: 高危权限诱导
platform: macOS/DMG
family: FakeMeeting-Meeten
sha256: 2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb
archive_sha256: a8f210aea3d16f9dc726fee4eed4381c67a09449b4fec47c4c7aaf56e9dc3802
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2f516082a8b5cdc3\2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fictitious_meeting_app_dmg
  - macos_password_and_wallet_theft
coercion_mechanisms:
  - fictitious_meeten_video_interview_lure
evasion_techniques:
  - 6_52mb_unsigned_meeting_dmg
  - brand_new_fictitious_meeting_brand_meeten
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Crazy Evil团伙伪造GrassCall与Zoom视频面试软件骗取开机密码盗空钱包案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_FakeMeetenApp_2024Nov_MeetingTrapDMG_2f516082（2024-11-21 虚构视频面试软件MeetenAppSetup.dmg：6.52MB无公证DMG关联134.209.242.56诱骗高管与Web3人员安装窃密）

> **一句话画像**：**2024-11-21** 捕获的虚构视频会议品牌实样 **`MeetenAppSetup.dmg`**（6.52 MB 无公证 DMG，关联基础设施 `134[.]209[.]242[.]56`）：典型复制 `Crazy Evil` / `GrassCall` 剧本，通过虚构专业视频会议品牌 `Meeten` 避开主流软件签名检测，在假投资/招聘面试开始前以“需装会议客户端”紧迫话术施压目标手动放行窃密。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeMeeting-Meeten` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `MeetenAppSetup.dmg` / `2024-11-21` / `6,519,616` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `134-209-242-56, dmg` |
| 本地解包实体路径 | [2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2f516082a8b5cdc3/2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2f516082a8b5cdc3\2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.dmg`) |
| 本地加密归档包（密码 `infected`） | [2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.zip`) |
| 挂载主事件档案 | [[[事件] Crazy Evil团伙伪造GrassCall与Zoom视频面试软件骗取开机密码盗空钱包案]] |

## 2. 实际攻击手法与静态逆向实证

- **6.5 MB 逼真体量 + 虚构会议品牌矩阵**：连同 `MeetLab.dmg`（`23008119`）与 `BraveTalk.dmg`（`8380cf93`）完整勾勒“假视频会议软件”从 2024 到 2026 年末的跨年持续高发态势。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fictitious_meeting_app_dmg, macos_password_and_wallet_theft`
  - 诱导/胁迫机制：`fictitious_meeten_video_interview_lure`
  - 规避与对抗特征：`6_52mb_unsigned_meeting_dmg, brand_new_fictitious_meeting_brand_meeten`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对全新零信誉、无 Apple Developer ID 公证的陌生视频会议安装包 DMG 施加高危隔离。
  - **HSDR（高敏行为识别）**：拦截运行期弹出密码框、申请录屏/麦克风越权或遍历加密钱包目录。
  - **3B-Agent**：在社交/邮件约会或面试临时要求改用陌生无公证 `.dmg` 视频软件时触发反诈告警。
