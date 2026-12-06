---
title: "[sample] WinURL_TryCloudflare_2026Jun_InvoicePdfWshWebDAV_8b35a9b2（2026-06-15 财务发票Invoice.PDF.url：TryCloudflare UNC WebDAV三重伪装直指Scan_*.pdf.wsh脚本控制文件）"
category: 高危权限诱导
platform: Windows/URL
family: TryCloudflare-WSH-URL
sha256: 8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063
archive_sha256: 1a2b9ea767b4d8a28485f7e7f32b34009927f234cf99d4bbee2ad441d6b2dedb
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8b35a9b27ff43732\8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.url"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_url_internet_shortcut_webdav
  - windows_wsh_script_control_file
coercion_mechanisms:
  - invoice_pdf_finance_lure
  - triple_extension_deception_url_to_pdf_wsh
evasion_techniques:
  - unc_trycloudflare_davwwwroot_path
  - rare_dot_wsh_extension_evasion
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
---

# [sample] WinURL_TryCloudflare_2026Jun_InvoicePdfWshWebDAV_8b35a9b2（2026-06-15 财务发票Invoice.PDF.url：TryCloudflare UNC WebDAV三重伪装直指Scan_*.pdf.wsh脚本控制文件）

> **一句话画像**：**2026-06-15** 捕获的财务发票诱饵 `Invoice.PDF.url`（200 字节）：未用 `file://` 前缀而是直接使用原生 UNC 路径 `\\bath-physics-satisfaction-congress[.]trycloudflare[.]com@SSL\DavWWWRoot\\u54830564\\Scan_04803785693[.]pdf[.]wsh\`，罕见结合冷门可执行扩展名 **`.wsh`**（Windows Script Host 设置文件）绕过仅封禁 `.vbs`/`.js`/`.exe` 的静态策略。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/URL` / `TryCloudflare-WSH-URL` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Invoice.PDF.url` / `2026-06-15` / `200` 字节 |
| 文件形态 / 静态特征标记 | `url` / `url` |
| 本地解包实体路径 | [8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.url](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8b35a9b27ff43732/8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.url) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8b35a9b27ff43732\8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.url`) |
| 本地加密归档包（密码 `infected`） | [8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.zip`) |
| 挂载主事件档案 | [[[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控]] |

## 2. 实际攻击手法与静态逆向实证

- **三重扩展名 + 冷门 `.wsh` 链条**：外层以大写 `Invoice.PDF.url` 欺骗财务人员，远端目标再叠加 `Scan_04803785693.pdf.wsh` 双扩展名，利用系统默认关联 `wscript.exe` 执行 `.wsh` 指定的脚本配置。
- **双反斜杠 UNC 变体**：静态规则若仅检测 `URL=file://` 将漏报本样本，必须同时覆盖 `URL=\\...` UNC 形式与 `@SSL\DavWWWRoot` 路径特征。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_url_internet_shortcut_webdav, windows_wsh_script_control_file`
  - 诱导/胁迫机制：`invoice_pdf_finance_lure, triple_extension_deception_url_to_pdf_wsh`
  - 规避与对抗特征：`unc_trycloudflare_davwwwroot_path, rare_dot_wsh_extension_evasion`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：扩展 `.url` 解析规则同时覆盖 `URL=file://` 与 `URL=\\` 指向公网 WebDAV 及 `.wsh/.wsf/.vbs/.js/.hta` 的全部 WSH 家族扩展名。
  - **HSDR（高敏行为识别）**：阻断 `wscript.exe` 从 `DavWWWRoot` 网络路径加载 `.wsh` 控制文件。
