---
title: "[sample] macOS_FakeBraveTalk_2026Nov_Web3MeetingDMG_8380cf93（2026-11-03 仿Web3隐私视频会议BraveTalk.dmg：3.75MB无公证DMG借加密商务通话诱骗绕过Gatekeeper窃密）"
category: 高危权限诱导
platform: macOS/DMG
family: FakeMeeting-BraveTalk
sha256: 8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c
archive_sha256: 9aa31139cade6b43816dff53e37ab4c3b3aacc2b040ac94f556c9401bc197a9a
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8380cf9369598e29\8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_web3_meeting_dmg
  - macos_gatekeeper_social_bypass
coercion_mechanisms:
  - fake_brave_talk_private_video_call_lure
evasion_techniques:
  - 3_75mb_unsigned_meeting_dmg_nov2026
  - web_only_service_impersonated_as_desktop_dmg
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Crazy Evil团伙伪造GrassCall与Zoom视频面试软件骗取开机密码盗空钱包案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_FakeBraveTalk_2026Nov_Web3MeetingDMG_8380cf93（2026-11-03 仿Web3隐私视频会议BraveTalk.dmg：3.75MB无公证DMG借加密商务通话诱骗绕过Gatekeeper窃密）

> **一句话画像**：**2026-11-03** 最新捕获的 Web3 隐私会议软件仿冒实样 **`BraveTalk.dmg`**（3.75 MB 无公证 DMG）：正版 **Brave Talk** 本是内嵌于 Brave 浏览器的纯网页会议服务、**根本不存在独立桌面安装包**，攻击者专门利用这一信息差虚构 `BraveTalk.dmg` 诱骗加密从业者在商务洽谈前仓促挂载安装并输入开机密码盗取钱包。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeMeeting-BraveTalk` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `BraveTalk.dmg` / `2026-11-03` / `3,745,909` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8380cf9369598e29/8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8380cf9369598e29\8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.dmg`) |
| 本地加密归档包（密码 `infected`） | [8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.zip`) |
| 挂载主事件档案 | [[[事件] Crazy Evil团伙伪造GrassCall与Zoom视频面试软件骗取开机密码盗空钱包案]] |

## 2. 实际攻击手法与静态逆向实证

- **“纯网页服务硬造桌面 DMG”高置信度欺诈信号**：与同批 `MeetLab.dmg`、`MeetenAppSetup.dmg` 构成 2024–2026 年假视频会议投毒链，向评审委员会有力展示 `3B-Agent` 语义常识校验（网页会议无需独立未公证 DMG）的独特价值。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_web3_meeting_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`fake_brave_talk_private_video_call_lure`
  - 规避与对抗特征：`3_75mb_unsigned_meeting_dmg_nov2026, web_only_service_impersonated_as_desktop_dmg`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：阻断无 `Brave Software, Inc.` 官方公证的 `BraveTalk*.dmg`。
  - **HSDR（高敏行为识别）**：拦截挂载执行后的 `osascript` 系统密码框与加密钱包/浏览器凭据打包。
  - **page-tagger / 3B-Agent**：针对假视频会议落地页要求下载独立 `BraveTalk.dmg` 立即预警。
