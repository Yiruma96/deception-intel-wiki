---
title: "[sample] macOS_AMOS_2025Jul_TradingViewHomoglyph_Tradlngvlew_8bfdd239（2025-07-07 AMOS双字母同形域名tradlngvlew[.]com投毒T_View-desktop.dmg：瞄准金融加密交易员窃取钥匙串与钱包）"
category: 密码框诱导
platform: macOS/DMG
family: AMOS-TradingView
sha256: 8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f
archive_sha256: 3ea68eddf17d750345e8cb5d57f89fe1789cb0aa1b4c351ba7156f0bbd2e4e54
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8bfdd239da6948b4\8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_trading_client_dmg
  - typosquat_homoglyph_domain_delivery
coercion_mechanisms:
  - tradingview_desktop_verification_lure
  - l_for_i_double_homoglyph_tradlngvlew_domain
evasion_techniques:
  - double_l_replaces_i_domain_spoofing
  - 1_36mb_unsigned_amos_dmg
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_AMOS_2025Jul_TradingViewHomoglyph_Tradlngvlew_8bfdd239（2025-07-07 AMOS双字母同形域名tradlngvlew[.]com投毒T_View-desktop.dmg：瞄准金融加密交易员窃取钥匙串与钱包）

> **一句话画像**：**2025-07-07** 捕获的金融交易圈定向 `AmosStealer` 实样 **`T_View-desktop.dmg`**（1.36 MB 无公证 DMG）：其投递域名采用极难察觉的双字符形似伪造 **`tradlngvlew[.]com`**（用小写 `l` 同时替换 `tradingview` 中两处 `i`）叠加 `-verification-us-com` 权威后缀，专门诱骗加密与证券交易员下载假 TradingView 客户端并在输入开机密码后盗空钱包与交易所会话。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `AMOS-TradingView` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `T_View-desktop.dmg` / `2025-07-07` / `1,363,980` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `AmosStealer, dmg, tradlngvlew.com-verification-us-com` |
| 本地解包实体路径 | [8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8bfdd239da6948b4/8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8bfdd239da6948b4\8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.dmg`) |
| 本地加密归档包（密码 `infected`） | [8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\8bfdd239da6948b4903a92287cd6e15f86d96187c36ed75e796d99adcc09f66f.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实际攻击手法与静态逆向实证

- **无衬线字体下 `l` 与 `I/i` 视觉欺骗实证**：`tradlngvlew[.]com` 在浏览器地址栏与社交私信预览中极易被误读为正版 `tradingview[.]com`，配合仅 1.36 MB 无公证 `T_View-desktop.dmg` 形成高净值人群精准收割链。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_trading_client_dmg, typosquat_homoglyph_domain_delivery`
  - 诱导/胁迫机制：`tradingview_desktop_verification_lure, l_for_i_double_homoglyph_tradlngvlew_domain`
  - 规避与对抗特征：`double_l_replaces_i_domain_spoofing, 1_36mb_unsigned_amos_dmg`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：结合 URL 视觉形似检测（`tradlngvlew` -> `tradingview`）与缺失 `TradingView, Inc.` 官方公证的 1.36 MB `T_View*.dmg` 秒级阻断。
  - **HSDR（高敏行为识别）**：拦截挂载执行后的 `osascript` 循环密码框与钱包目录打包外传。
  - **page-tagger / 3B-Agent**：在克隆 TradingView 下载/验证落地页前置拦截。
