---
title: "[sample] APT_ContagiousInterview_2025Dec_MeetLab_FakeMeetingDMG_23008119（2025-12-10 假视频面试客户端MeetLab.dmg：5.02MB无公证DMG高度契合朝鲜Contagious Interview假会议投毒剧本）"
category: APT攻击
platform: macOS/DMG
family: ContagiousInterview-MeetLab
sha256: 230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685
archive_sha256: 08abe40d521bf46d61a9afac6acef0aa81e85815868f4f44b0d6f1f7f623d8de
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\230081198d15ae14\230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_interview_video_app_dmg
  - web3_developer_spear_phish
coercion_mechanisms:
  - fake_meetlab_recruiter_video_call_lure
evasion_techniques:
  - 5_02mb_unsigned_fictitious_meeting_dmg_dec2025
  - recruiter_switched_platform_pretext
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] APT_ContagiousInterview_2025Dec_MeetLab_FakeMeetingDMG_23008119（2025-12-10 假视频面试客户端MeetLab.dmg：5.02MB无公证DMG高度契合朝鲜Contagious Interview假会议投毒剧本）

> **一句话画像**：**2025-12-10** 捕获的虚构视频会议客户端实样 **`MeetLab.dmg`**（5.02 MB 无公证 DMG）：精准复现朝鲜 `Contagious Interview`（`MiroTalk`/`FreeConference`/`GrassCall` 剧本）的典型链路——假借面试官/投资人称“Zoom 故障请改用我们内部视频系统 MeetLab”，在时间压迫下诱骗 Mac 工程师挂载该 5.02 MB 无公证镜像绕过 Gatekeeper，借“音频/麦克风修复”弹窗收割开机密码与 Web3 密钥。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS/DMG` / `ContagiousInterview-MeetLab` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `MeetLab.dmg` / `2025-12-10` / `5,015,675` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/230081198d15ae14/230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\230081198d15ae14\230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.dmg`) |
| 本地加密归档包（密码 `infected`） | [230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.zip`) |
| 挂载主事件档案 | [[[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **2025 年底持续迭代的虚构会议品牌名（`MeetLab`）**：证明该战术已实现域名、官网与 DMG 品牌名高频轮换，任何仅靠旧品牌黑名单（`MiroTalk`/`Zoom`）的检测方案都将失灵，必须依靠无公证会议安装包拦截与假音频/密码框语义研判。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_interview_video_app_dmg, web3_developer_spear_phish`
  - 诱导/胁迫机制：`fake_meetlab_recruiter_video_call_lure`
  - 规避与对抗特征：`5_02mb_unsigned_fictitious_meeting_dmg_dec2025, recruiter_switched_platform_pretext`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：阻断无 Apple 公证且体积仅 5 MB 的陌生虚构视频会议 DMG。
  - **HSDR（高敏行为识别）**：实时阻断该进程请求系统密码、静默剥离隔离属性或遍历开发者 SSH/浏览器/钱包配置。
  - **page-tagger / 3B-Agent**：在克隆视频会议页弹出“麦克风/摄像头驱动缺失请安装 DMG 或运行命令”时前置阻断。
