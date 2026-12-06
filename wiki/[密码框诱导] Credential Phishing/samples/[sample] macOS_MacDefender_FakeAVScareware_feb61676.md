---
title: "[sample] macOS_MacDefender_FakeAVScareware_feb61676（OSX.MacDefender/MacSecurity经典假杀毒恐吓软体：LSUIElement隐身+弹色情页恐吓套取信用卡）"
category: 密码框诱导
platform: macOS
family: OSX.MacDefender
sha256: feb61676d645b4a419f0e80d5313911e58362332a2f787937b8ff80300053992
archive_sha256: 44efe0a8da89ddd59653e40fec6694cbc3eb6e24489f470ef8121059879c22d6
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\feb61676d645b4a4\MacSecurity"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MacDefender (MacProtector, MacSecurity).zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_fake_antivirus_credit_card_phish
  - macos_scareware_browser_hijack
coercion_mechanisms:
  - auto_opened_adult_sites_virus_infection_scare
  - fake_av_registration_credit_card_form
evasion_techniques:
  - lsuielement_true_hidden_app_bundle
  - seo_poisoning_auto_download_pkg
solvable_layers:
  - page-tagger
  - 3B-Agent
  - SG
  - HSDR
parent_event: "[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
---

# [sample] macOS_MacDefender_FakeAVScareware_feb61676（OSX.MacDefender/MacSecurity经典假杀毒恐吓软体：LSUIElement隐身+弹色情页恐吓套取信用卡）

> **一句话画像**：迫使苹果紧急更新 XProtect 的里程碑式 macOS 假杀毒恐吓样本 `MacDefender / MacSecurity.app`（`com.alppe.it`，`LSUIElement=True`，311 KB）：安装后故意在浏览器自动弹出色情网站制造“已中毒”恐慌，随即诱导用户在假杀毒注册页填入信用卡号与安全码。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `feb61676d645b4a419f0e80d5313911e58362332a2f787937b8ff80300053992` |
| 归档包 SHA-256 | `44efe0a8da89ddd59653e40fec6694cbc3eb6e24489f470ef8121059879c22d6` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `OSX.MacDefender` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `MacDefender (MacProtector, MacSecurity)/MacSecurity.app/Contents/MacOS/MacSecurity` / `311,588` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `无签名` (`id=N/A`) |
| Bundle ID / 名称 / 隐身标记 | `com.alppe.it` / `MacSecurity` / `LSUIElement=True` |
| 静态高敏行为命中 | `wallet_browser` |
| 本地解包实体路径 | [MacSecurity](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/feb61676d645b4a4/MacSecurity) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\feb61676d645b4a4\MacSecurity`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [MacDefender (MacProtector, MacSecurity).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/MacDefender%20(MacProtector,%20MacSecurity).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MacDefender (MacProtector, MacSecurity).zip`) |
| 挂载主事件档案 | [[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]] |

## 2. 实际攻击手法与静态逆向实证

- **人为制造恐慌场景 + 假注册绑卡实证**：二进制内置多条用于故意触发恐慌的成人域列表与隐藏 Dock 标识（`LSUIElement=True`），与当今全屏假 Apple Support 弹窗诈骗一脉相承。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_antivirus_credit_card_phish, macos_scareware_browser_hijack`
  - 诱导/胁迫机制：`auto_opened_adult_sites_virus_infection_scare, fake_av_registration_credit_card_form`
  - 规避与对抗特征：`lsuielement_true_hidden_app_bundle, seo_poisoning_auto_download_pkg`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `3B-Agent` + `SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。
