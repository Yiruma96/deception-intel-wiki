---
title: "[sample] WinURL_WebDAV_2026Jun_TermsConditions_EdgeIconPort80_4679ac1b（2026-06-09 法务条款Terms_Conditions.pdf.url实样：伪装Edge PDF第11号图标+裸IP@80端口WebDAV共享绕过SMB封禁）"
category: 高危权限诱导
platform: Windows/URL
family: Port80-WebDAV-URL
sha256: 4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d
archive_sha256: fe7ee99bae89378163b340223bf85d62ff8675798937918e290ae3ccf81e90a0
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4679ac1b5a2767b3\4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.url"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_url_internet_shortcut_webdav
  - port80_raw_ip_smb_bypass
coercion_mechanisms:
  - legal_terms_conditions_pdf_double_ext_lure
  - msedge_pdf_iconindex11_visual_spoof
evasion_techniques:
  - raw_ip_at_80_webdav_share_2_27_160_147
  - shared_nonstandard_clsid_001261A0_template
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] WinURL_WebDAV_2026Jun_TermsConditions_EdgeIconPort80_4679ac1b（2026-06-09 法务条款Terms_Conditions.pdf.url实样：伪装Edge PDF第11号图标+裸IP@80端口WebDAV共享绕过SMB封禁）

> **一句话画像**：**2026-06-09** 捕获的法务主题 `.pdf.url` 实样 **`Terms_Conditions.pdf.url`**（255 字节）：与 3 周后同生成器产物 `NetSupport RELEASE FORM.pdf.url`（`f141db13`）共享完全一致的非常规 CLSID **`{001261A0-0000-0000-A000-000000001213}`** 与 **`msedge.exe` `IconIndex=11`** Edge PDF 图标欺骗，指向裸 IP 80 端口 WebDAV 共享 **`file://\\2[.]27[.]160[.]147@80\share\New_Terms_Condi...`**，实证该团伙持续以法务/合同 PDF 外衣实施零本地载荷 WebDAV 投毒。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/URL` / `Port80-WebDAV-URL` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Terms_Conditions.pdf.url` / `2026-06-09` / `255` 字节 |
| 文件形态 / 静态特征命中 | `url` / `url` |
| 本地解包实体路径 | [4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.url](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4679ac1b5a2767b3/4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.url) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4679ac1b5a2767b3\4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.url`) |
| 本地加密归档包（密码 `infected`） | [4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.zip`) |
| 挂载主事件档案 | [[[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控]] |

## 2. 实际攻击手法与静态逆向实证

- **跨月同一非常规 CLSID（`001261A0-...-1213`）生成器铁证**：直接验证同一黑产工具链在 2026 年 6 月持续更换裸 IP 肉鸡服务器（`2[.]27[.]160[.]147` -> `85[.]11[.]161[.]22`）投递远控。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_url_internet_shortcut_webdav, port80_raw_ip_smb_bypass`
  - 诱导/胁迫机制：`legal_terms_conditions_pdf_double_ext_lure, msedge_pdf_iconindex11_visual_spoof`
  - 规避与对抗特征：`raw_ip_at_80_webdav_share_2_27_160_147, shared_nonstandard_clsid_001261A0_template`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：精准拦截 `.url` 中 `msedge.exe IconIndex=11` + 裸 IP `@80`/`@SSL` WebDAV 共享及异常 CLSID `{001261A0-...}`。
  - **HSDR（高敏行为识别）**：阻断 WebClient 挂载公网裸 IP 共享并执行远程文件。
  - **3B-Agent**：针对假法务条款 `.pdf.url` 双扩展名快捷方式即时拦截。
