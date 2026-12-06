---
title: "[sample] WinURL_WsgiDAV_2026Jul_TryCloudflareDokumenteIcon_d51f7074（2026-07-29 德语DOKUMENTE WsgiDAV云隧道.url：shell32.dll图标伪装+TryCloudflare远程目录挂载）"
category: 高危权限诱导
platform: Windows/URL
family: WsgiDAV-TryCloudflare
sha256: d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee
archive_sha256: b8a640f2bb93dfc6be8e1760a5b81030ea727461472bf54e6eb73a8ab152f27d
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d51f7074611b7384\d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.url"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_url_internet_shortcut_webdav
  - trycloudflare_quick_tunnel_abuse
coercion_mechanisms:
  - german_dokumente_folder_shell32_icon_spoof
evasion_techniques:
  - wsgidav_trycloudflare_davwwwroot_mount
  - shell32_dll_index1_document_icon
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
---

# [sample] WinURL_WsgiDAV_2026Jul_TryCloudflareDokumenteIcon_d51f7074（2026-07-29 德语DOKUMENTE WsgiDAV云隧道.url：shell32.dll图标伪装+TryCloudflare远程目录挂载）

> **一句话画像**：**2026-07-29** 捕获的德语主题 `WsgiDAV` `.url` 快捷方式实样（207 字节）：指定 `IconFile=shell32.dll,1` 伪装为常规文档图标，点击后借 `file://junction-equation-kodak-counseling[.]trycloudflare[.]com@SSL/DavWWWRoot/DOKUMENTE` 在资源管理器中透明打开远程伪造文档目录，诱导用户双击其中的恶意可执行或脚本文件。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/URL` / `WsgiDAV-TryCloudflare` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee` / `2026-07-29` / `207` 字节 |
| 文件形态 / 静态特征标记 | `url` / `url` |
| 本地解包实体路径 | [d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.url](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d51f7074611b7384/d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.url) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d51f7074611b7384\d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.url`) |
| 本地加密归档包（密码 `infected`） | [d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.zip`) |
| 挂载主事件档案 | [[[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控]] |

## 2. 实际攻击手法与静态逆向实证

- **模拟本地文件夹诱导二次点击**：不同于直接指向单文件 `.vbs`，该样本将目标设为远端 `DOKUMENTE` 目录，使资源管理器呈现酷似本地下载目录的视觉体验，消解受害者对远端互联网文件的戒备。
- **与同期多语种 TryCloudflare 样本同源**：共用标准 `{000214A0-0000-0000-C000-000000000046}` 属性头与 `@SSL/DavWWWRoot` WebDAV 投递框架。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_url_internet_shortcut_webdav, trycloudflare_quick_tunnel_abuse`
  - 诱导/胁迫机制：`german_dokumente_folder_shell32_icon_spoof`
  - 规避与对抗特征：`wsgidav_trycloudflare_davwwwroot_mount, shell32_dll_index1_document_icon`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中 `.url` 指向公网 `trycloudflare.com@SSL/DavWWWRoot` 且自定义 `shell32.dll` 图标的特征。
  - **HSDR（高敏行为识别）**：对非内网白名单域名的 WebClient WebDAV 挂载会话施加执行阻断与安全隔离。
