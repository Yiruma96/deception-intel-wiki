---
title: "Windows 2026-06 失陷能源企业域 saipem[.]my WebDAV 假 PDF 图标 .url（file:/// 远程执行 .pdf.vbs 实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "Windows"
family: "WebDAV-URL-PDFIcon-Abuse"
sha256: "94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559"
first_seen: "2026-06-05"
source_pool: "live_malwarebazaar"
parent_event: "[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\94bf3096bc61b186\94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559.url"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559.zip"
attack_surface: ["Windows-URL-WebDAV-Remote-Exec", "Windows-Edge-PDF-Icon-Spoof"]
coercion_mechanisms: ["procurement-required-items-lure", "edge-pdf-icon-index-11-spoofing"]
evasion_techniques: ["file-uri-unc-remote-vbs-exec", "compromised-enterprise-domain-saipem-my", "msedge-iconindex-11-pdf-masquerade"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-06 失陷能源企业域 saipem[.]my WebDAV 假 PDF 图标 .url（file:/// 远程执行 .pdf.vbs 实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559` |
| **原始交付文件名 / 归档** | `List of Required items and Services.url` |
| **归属家族 / 赛道** | `WebDAV-URL-PDFIcon-Abuse` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-06-05`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `259` 字节 |
| **本地落盘路径（永久留存）** | [94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559.url](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/94bf3096bc61b186/94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559.url) |
| **本地归档路径** | [94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559.zip) |
| **父级事件档案** | [[[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控]] |

## 2. 核心发现摘要

2026-06-05 捕获的 B2B 采购清单诱饵快捷方式 `List of Required items and Services.url`（仅 262 字节）。文件采用 2026 年迅速爆发的 **`msedge.exe` `IconIndex=11`（伪造 Edge PDF 红色文档图标）+ `URL=file:///\<远端共享>`** 攻击模式，直接滥用疑似被攻陷的马来西亚能源工程域名 **`saipem[.]my`** 挂载远程 WebDAV/SMB 路径 `file:///\\saipem[.]my\Downloads\List of Required items and Services[.]pdf[.]vbs`，受害者双击即跨网执行远端 `.pdf.vbs` 恶意脚本。

## 3. 逆向与静态结构实证

- Edge PDF 图标伪造铁证：显式配置 `IconFile=C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe` 与 `IconIndex=11`，在 Windows 资源管理器中完美伪装成与 PDF 默认关联图标一致的采购文档。
- 远端 `file:///` 共享直连执行：`URL=file:///\\saipem[.]my\Downloads\List of Required items and Services[.]pdf[.]vbs` 借企业高信誉域名绕过裸 IP 与动态 DNS 封禁，且避免邮件附件直接携带 `.vbs`。
- 2026 `.url` 趋势闭环：连同 Wave 30 四例 TryCloudflare/`@80` WebDAV `.url` 与同波 `RustyStealer` `a49e4491`，构成 2026 Windows 邮件网关绕过核心实证簇。

## 4. 完整诱导与攻击链还原

采购询价邮件附带伪装 PDF 图标的 `List of Required items and Services.url` -> 双击后 Windows 透明挂载 `saipem[.]my\Downloads` 共享并执行远程 `.pdf.vbs` -> 静默落地远控/窃密载荷。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-URL-WebDAV-Remote-Exec`, `Windows-Edge-PDF-Icon-Spoof`
- **诱导心理机制**：`procurement-required-items-lure`, `edge-pdf-icon-index-11-spoofing`
- **对抗逃逸特征**：`file-uri-unc-remote-vbs-exec`, `compromised-enterprise-domain-saipem-my`, `msedge-iconindex-11-pdf-masquerade`
- **分层落地判定**：`SG` 针对 `.url` 文件中 `URL=file://` 指向公网域名/IP UNC 路径（尤其是 `.vbs`/`.exe`/`.js`/`.wsh`）且搭配 `msedge.exe` `IconIndex=11` 直接 100% 阻断；`HSDR` 在 `explorer.exe` 通过远程 WebDAV/SMB 路径拉起 `wscript.exe` 时强制拦截；`3B-Agent` 联动标定高危。
