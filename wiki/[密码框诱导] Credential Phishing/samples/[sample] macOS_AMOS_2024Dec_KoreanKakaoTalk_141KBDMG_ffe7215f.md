---
title: "[sample] macOS_AMOS_2024Dec_KoreanKakaoTalk_141KBDMG_ffe7215f（2024-12-18 AMOS仿韩国国民通讯软件KakaoTalk_v.7.40.dmg：141KB极简无公证DMG定向东亚Mac用户窃密）"
category: 密码框诱导
platform: macOS/DMG
family: AMOS-KakaoTalk
sha256: ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9
archive_sha256: ea9f876d2e033a4f4a293c612f51d2b6ef098a0c855b702b96b03a68f2705039
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ffe7215f535e5be2\ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_im_client_dmg
  - east_asia_localized_brand_spoofing
coercion_mechanisms:
  - korean_kakaotalk_desktop_update_lure
evasion_techniques:
  - 141kb_minimal_unsigned_amos_dmg
  - fabricated_kakaotalk_v7_40_version
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_AMOS_2024Dec_KoreanKakaoTalk_141KBDMG_ffe7215f（2024-12-18 AMOS仿韩国国民通讯软件KakaoTalk_v.7.40.dmg：141KB极简无公证DMG定向东亚Mac用户窃密）

> **一句话画像**：**2024-12-18** 捕获的东亚国民级通讯软件仿冒 **`AmosStealer`** 实样 **`KakaoTalk_v.7.40.dmg`**（仅 **141.0 KB** 无公证 DMG）：瞄准韩国及东亚加密高活跃度 Mac 群体，冒充正版体积逾百兆的 KakaoTalk 桌面客户端，以 141 KB 极简无公证镜像引导右键打开并弹出假系统密码框窃取钥匙串、浏览器与交易所凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `AMOS-KakaoTalk` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `KakaoTalk_v.7.40.dmg` / `2024-12-18` / `140,960` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `AmosStealer, dmg` |
| 本地解包实体路径 | [ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ffe7215f535e5be2/ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ffe7215f535e5be2\ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.dmg`) |
| 本地加密归档包（密码 `infected`） | [ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实际攻击手法与静态逆向实证

- **AMOS 东亚本土化精准投毒铁证**：印证主流欧美/俄语系 macOS MaaS 窃密器已大规模向亚洲本土头部 IM（KakaoTalk/Telegram/WeChat）横向渗透。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_im_client_dmg, east_asia_localized_brand_spoofing`
  - 诱导/胁迫机制：`korean_kakaotalk_desktop_update_lure`
  - 规避与对抗特征：`141kb_minimal_unsigned_amos_dmg, fabricated_kakaotalk_v7_40_version`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：头部 IM 官方签名与体积基线（`Kakao Corp.` 公证 + >50 MB）直接 100% 拦截 141 KB 无公证 `KakaoTalk_v.7.40.dmg`。
  - **HSDR（高敏行为识别）**：拦截运行期假系统密码框与钥匙串/浏览器数据库打包。
  - **page-tagger / 3B-Agent**：识破非官方渠道的 KakaoTalk 下载导流页。
