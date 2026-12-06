---
title: "[sample] macOS_Janicab_UnicodeRTLOSigned_962b879e（OSX.Janicab有效签名Gladys Brady+Unicode RTLO反转符伪装RecentNews.pdf录屏录音间谍件）"
category: 高危权限诱导
platform: macOS
family: OSX.Janicab
sha256: 962b879e9c5c821a0f6ca1c1a0f66912bd7e03b99da177b3c3a85de140140f02
archive_sha256: 48c7f0e3e3945ffed208276d99b6bafd57560d62c0a81289118e4c7ba7879d06
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\962b879e9c5c821a\installer"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Janicab.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_unicode_rtlo_extension_spoofing
  - macos_signed_python_spyware
coercion_mechanisms:
  - unicode_rtlo_fake_pdf_recent_news_document_lure
evasion_techniques:
  - unicode_u202e_right_to_left_override_filename
  - valid_apple_developer_id_gladys_brady
  - py2app_bundled_osascript_surveillance
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[APT] OSX.Janicab利用Unicode右至左反转符将应用包伪装成文档后缀诱导双击放行并录屏录音案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
---

# [sample] macOS_Janicab_UnicodeRTLOSigned_962b879e（OSX.Janicab有效签名Gladys Brady+Unicode RTLO反转符伪装RecentNews.pdf录屏录音间谍件）

> **一句话画像**：F-Secure 披露的 `OSX.Janicab` 经典实样（`RecentNews.‮fdp.app`，108 KB）：同时滥用 **Unicode 右至左反转控制符（`U+202E`）**将 `.app` 可执行包在 Finder 中伪装成 `RecentNews.ppa.pdf` 文档，并持有有效苹果证书 **`Developer ID Application: Gladys Brady`** 零警告穿透 Gatekeeper，随后借 Python `__boot__.py` 与 `osascript` 窃听录音与截屏。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `962b879e9c5c821a0f6ca1c1a0f66912bd7e03b99da177b3c3a85de140140f02` |
| 归档包 SHA-256 | `48c7f0e3e3945ffed208276d99b6bafd57560d62c0a81289118e4c7ba7879d06` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.Janicab` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `Janicab/RecentNews.?fdp.app/Contents/MacOS/installer` / `108,432` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Developer ID Application: Gladys Brady` (`id=org.pythonmac.unspecified.installer`) |
| Bundle ID / 名称 / 隐身标记 | `org.pythonmac.unspecified.installer` / `installer` / `LSUIElement=None` |
| 静态高敏行为命中 | `osascript` |
| 本地解包实体路径 | [installer](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/962b879e9c5c821a/installer) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\962b879e9c5c821a\installer`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [Janicab.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Janicab.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Janicab.zip`) |
| 挂载主事件档案 | [[[APT] OSX.Janicab利用Unicode右至左反转符将应用包伪装成文档后缀诱导双击放行并录屏录音案]] |

## 2. 实际攻击手法与静态逆向实证

- **Unicode RTLO + 有效开发者签名双杀实证**：与 Wave 12 纳管的 `HiddenLotus`（`.pℾf` `U+213E` 异体字扩展名）构成 macOS 跨代字符欺骗双标杆，`SG` 检出 `U+202E` 双向控制符即 100% 锁定恶意伪装。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_unicode_rtlo_extension_spoofing, macos_signed_python_spyware`
  - 诱导/胁迫机制：`unicode_rtlo_fake_pdf_recent_news_document_lure`
  - 规避与对抗特征：`unicode_u202e_right_to_left_override_filename, valid_apple_developer_id_gladys_brady, py2app_bundled_osascript_surveillance`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。
