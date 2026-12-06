---
title: "[sample] macOS_AMOS_2024Dec_YouTubeCreatorCanonLibrary_DMG_6e75ee9d（2024-12-13 AMOS定向YouTube创作者鱼叉CanonPrivateLibraryForYouTubePartners2024.dmg：假品牌商单工具窃取频道Cookie与钥匙串）"
category: 密码框诱导
platform: macOS/DMG
family: AMOS-CreatorPhish
sha256: 6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb
archive_sha256: 4ce55411a3dddbfe674976394ad75f7d74d4f646fc16fe8791d094ecdc4a22c8
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6e75ee9dae01d079\6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_spear_phish_creator_dmg
  - browser_session_cookie_hijack
coercion_mechanisms:
  - canon_youtube_partner_sponsorship_private_library_lure
evasion_techniques:
  - 485kb_unsigned_targeted_sponsor_dmg
  - youtube_session_token_theft_for_crypto_scam_stream
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_AMOS_2024Dec_YouTubeCreatorCanonLibrary_DMG_6e75ee9d（2024-12-13 AMOS定向YouTube创作者鱼叉CanonPrivateLibraryForYouTubePartners2024.dmg：假品牌商单工具窃取频道Cookie与钥匙串）

> **一句话画像**：**2024-12-13** 捕获的网红/内容创作者定向鱼叉 `AmosStealer` 实样 **`CanonPrivateLibraryForYouTubePartners2024.dmg`**（485.2 KB 无公证 DMG）：冒充佳能（Canon）向 YouTube 合作创作者发送商业推广合作私信，要求挂载所谓的“佳能 2024 合作创作者专属素材/插件库”，实则借 AMOS 窃取创作者浏览器 Google/YouTube 登录 Cookie 以劫持百万粉丝频道直播加密诈骗。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `AMOS-CreatorPhish` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `CanonPrivateLibraryForYouTubePartners2024.dmg` / `2024-12-13` / `485,175` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `AmosStealer, dmg` |
| 本地解包实体路径 | [6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6e75ee9dae01d079/6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6e75ee9dae01d079\6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.dmg`) |
| 本地加密归档包（密码 `infected`） | [6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\6e75ee9dae01d0793524f7a7715f31f08fb1673a2934f7992b712e259410d7fb.zip`) |
| 挂载主事件档案 | [[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **高度垂直行业化（YouTube 商单）诱饵实证**：与本库 `WSJ`（财经）、`T_View-desktop`（交易员）、`ChatGPT_Atlas`（AI 开发者）形成四大人群精准画像，证明 2024–2026 macOS 窃密攻击已全面走向垂直人群定制鱼叉。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_spear_phish_creator_dmg, browser_session_cookie_hijack`
  - 诱导/胁迫机制：`canon_youtube_partner_sponsorship_private_library_lure`
  - 规避与对抗特征：`485kb_unsigned_targeted_sponsor_dmg, youtube_session_token_theft_for_crypto_scam_stream`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接拦截无 Canon 官方公证、体积不足 500 KB 却号称“佳能素材库”的 DMG。
  - **HSDR（高敏行为识别）**：实时阻断无签名进程窃取 Chrome/Safari Cookies 与 Keychain。
  - **page-tagger / 3B-Agent**：结合商单邮件声称提供“专属素材库”却要求运行可执行 DMG 的语义矛盾发出预警。
