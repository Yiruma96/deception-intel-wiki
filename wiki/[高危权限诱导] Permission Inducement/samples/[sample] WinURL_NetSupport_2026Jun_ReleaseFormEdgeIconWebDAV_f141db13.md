---
title: "[sample] WinURL_NetSupport_2026Jun_ReleaseFormEdgeIconWebDAV_f141db13（2026-06-30 NetSupport远控RELEASE FORM.pdf.url：伪装Edge PDF图标+裸IP@80端口WebDAV共享投放）"
category: 高危权限诱导
platform: Windows/URL
family: NetSupport-WebDAV
sha256: f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621
archive_sha256: 78e10617962070b3a28fc401340a17a32d8d2882f49083aee90c74a196420058
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f141db13721b9f02\f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.url"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_url_internet_shortcut_webdav
  - rmm_netsupport_rat_delivery
coercion_mechanisms:
  - release_form_pdf_double_extension_lure
  - msedge_pdf_iconindex11_visual_spoof
evasion_techniques:
  - raw_ip_at_80_webdav_port_syntax
  - nonstandard_clsid_header_url
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
---

# [sample] WinURL_NetSupport_2026Jun_ReleaseFormEdgeIconWebDAV_f141db13（2026-06-30 NetSupport远控RELEASE FORM.pdf.url：伪装Edge PDF图标+裸IP@80端口WebDAV共享投放）

> **一句话画像**：**2026-06-30** 捕获的 `NetSupport` 远控投递样本 `RELEASE FORM.pdf.url`（229 字节）：精准指定 **`IconFile=...\msedge.exe` + `IconIndex=11`**（Edge 内置 PDF 图标索引）制造逼真 PDF 文件外观，并利用 **`file://\\85[.]11[.]161[.]22@80\share\Rate_RATE_AGR_...`** 裸 IP `@80` 语法强制走 HTTP 80 端口 WebDAV 绕过企业防火墙对 445/SMB 端口的封禁。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/URL` / `NetSupport-WebDAV` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `RELEASE FORM.pdf.url` / `2026-06-30` / `229` 字节 |
| 文件形态 / 静态特征标记 | `url` / `url` |
| 本地解包实体路径 | [f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.url](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f141db13721b9f02/f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.url) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f141db13721b9f02\f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.url`) |
| 本地加密归档包（密码 `infected`） | [f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.zip`) |
| 挂载主事件档案 | [[[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控]] |

## 2. 实际攻击手法与静态逆向实证

- **像素级 Edge PDF 图标欺骗**：在 Windows 10/11 默认以 Edge 打开 PDF 的环境下，`msedge.exe` 第 11 号图标叠加隐藏 `.url` 扩展名，肉眼几乎无法与真实 `RELEASE FORM.pdf` 区分。
- **裸 IP `@80` 端口 WebDAV 绕过 SMB 封锁**：通过 `\\IP@80\share\...` 语法迫使系统经 80 端口拉取远端共享并落地 `NetSupport` 商用远控组件，同时在 Wave 30 同期 `Terms_Conditions.pdf.url`（`4679ac1b`）中复现同一套生成器模板（相同非常规 GUID `{001261A0-0000-0000-A000-000000001213}`）。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_url_internet_shortcut_webdav, rmm_netsupport_rat_delivery`
  - 诱导/胁迫机制：`release_form_pdf_double_extension_lure, msedge_pdf_iconindex11_visual_spoof`
  - 规避与对抗特征：`raw_ip_at_80_webdav_port_syntax, nonstandard_clsid_header_url`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：精准拦截 `.url` 中同时出现 `msedge.exe`（`IconIndex=11`）图标伪装与裸 IP `@80`/`@SSL` UNC WebDAV 共享路径的高危组合。
  - **HSDR（高敏行为识别）**：拦截从外部公网 WebDAV 共享直接启动 `NetSupport`（`client32.exe`）或脚本解释器的执行链。
  - **3B-Agent**：针对法务/签署类 `RELEASE FORM.pdf` 双扩展名快捷方式提示真实指向为公网 IP 共享。
