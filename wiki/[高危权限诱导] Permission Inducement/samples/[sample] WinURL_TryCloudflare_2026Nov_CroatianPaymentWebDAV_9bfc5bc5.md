---
title: "[sample] WinURL_TryCloudflare_2026Nov_CroatianPaymentWebDAV_9bfc5bc5（2026-11-30 克罗地亚语付款通知双扩展名Obavijest_o_placanju.pdf.url：滥用TryCloudflare云隧道WebDAV远程执行document.vbs）"
category: 高危权限诱导
platform: Windows/URL
family: TryCloudflare-WebDAV-URL
sha256: 9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62
archive_sha256: 611c6c93775ca24343f78fceab6011295ed4fc9692128b4f95eee948ef115f53
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9bfc5bc539ab0b9a\9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.url"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_url_internet_shortcut_webdav
  - trycloudflare_quick_tunnel_abuse
coercion_mechanisms:
  - croatian_payment_notification_double_ext_pdf_url
  - windows_hidden_url_extension_deception
evasion_techniques:
  - file_proto_ssl_davwwwroot_remote_vbs
  - ephemeral_trycloudflare_domain_rotation
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
---

# [sample] WinURL_TryCloudflare_2026Nov_CroatianPaymentWebDAV_9bfc5bc5（2026-11-30 克罗地亚语付款通知双扩展名Obavijest_o_placanju.pdf.url：滥用TryCloudflare云隧道WebDAV远程执行document.vbs）

> **一句话画像**：**2026-11-30** 最新捕获的 Windows `.url` 快捷方式实样 `Obavijest_o_placanju.pdf.url`（克罗地亚语“付款通知”，242 字节）：利用 Windows 默认隐藏 `.url` 后缀呈现“PDF 付款回单”假象，双击后通过 `file://` 协议自动挂载临时 Cloudflare 隧道 WebDAV 目录（`treasurer-dietary-designed-conversation[.]trycloudflare[.]com@SSL/DavWWWRoot/document[.]vbs`）直接拉起远程 VBS 脚本。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/URL` / `TryCloudflare-WebDAV-URL` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Obavijest_o_placanju.pdf.url` / `2026-11-30` / `242` 字节 |
| 文件形态 / 静态特征标记 | `url` / `url` |
| 本地解包实体路径 | [9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.url](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9bfc5bc539ab0b9a/9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.url) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9bfc5bc539ab0b9a\9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.url`) |
| 本地加密归档包（密码 `infected`） | [9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.zip`) |
| 挂载主事件档案 | [[[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控]] |

## 2. 实际攻击手法与静态逆向实证

- **零本地载荷落地规避网关查杀**：附件主体仅 242 字节纯文本 `[InternetShortcut]`，不含任何恶意二进制或脚本内容，规避传统邮件内容查杀。
- **`@SSL/DavWWWRoot` WebDAV 透明远程执行**：利用 Windows WebClient 服务自动将 `trycloudflare[.]com@SSL/DavWWWRoot` 映射为类本地 UNC 路径并调用 `wscript.exe` 执行远端 `document.vbs`，且免费临时域名随用随弃。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_url_internet_shortcut_webdav, trycloudflare_quick_tunnel_abuse`
  - 诱导/胁迫机制：`croatian_payment_notification_double_ext_pdf_url, windows_hidden_url_extension_deception`
  - 规避与对抗特征：`file_proto_ssl_davwwwroot_remote_vbs, ephemeral_trycloudflare_domain_rotation`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：极简确定性静态规则即可 100% 检出 `.url` 文件中 `URL=file://` 或 UNC 路径指向 `trycloudflare.com` / `@SSL/DavWWWRoot` 且以 `.vbs/.js/.wsh/.lnk` 结尾的高危模式。
  - **HSDR（高敏行为识别）**：拦截由 Explorer 通过 WebClient（`DavWWWRoot`）挂载外部未知公网主机并拉起脚本解释器的行为链。
  - **3B-Agent**：结合“付款通知 `.pdf.url`”双扩展名诱饵语义向用户提示远程 WebDAV 执行风险。
