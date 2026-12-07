---
type: sample-analysis
title: "Windows 2025-10 南亚 SideWinder 冒充巴基斯坦总理办公室 Digital Pakistan vision.docx（伪造 pmo-gov-pk[.]snagdrive[.]com 远程加载 Font_Updates.rtf 实样）"
track: "APT攻击"
platform: "Windows"
family: "SideWinder-PMO-RemoteTemplate-DOCX"
sha256: "99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0"
sample_date: "2025-10-27"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/99ed9f44a02a3549/99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0.doc"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0.zip"
parent_page: "[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链.md"
attack_surface: ["Windows-OOXML-RemoteTemplate-Injection", "APT-PrimeMinisterOffice-Spearphishing"]
coercion_mechanisms: ["pakistan-pmo-digital-pakistan-national-vision-lure"]
evasion_techniques: ["zero-macro-docx-external-rtf-fetch", "forged-pmo-gov-pk-subdomain-snagdrive"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2025-10 南亚 SideWinder 冒充巴基斯坦总理办公室 Digital Pakistan vision.docx（伪造 pmo-gov-pk[.]snagdrive[.]com 远程加载 Font_Updates.rtf 实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`SideWinder-PMO-RemoteTemplate-DOCX` | 关联事件页：[[[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0` |
| **归档 SHA-256（MalwareBazaar）** | `99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0` |
| **原始样本名 / 格式 / 体积** | `Digital Pakistan vision.docx` / `doc` / `41,143` bytes |
| **捕获时间 / 家族标签** | `2025-10-27` / `SideWinder` |
| **本地解压样本路径（永久留存）** | [99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/99ed9f44a02a3549/99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0.doc) |
| **本地原始加密归档（永久留存）** | [99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-10-27 捕获的 **南亚活跃组织 `SideWinder` 冒充巴基斯坦总理办公室（Prime Minister's Office, `pmo.gov.pk`）国家战略文件诱饵 `Digital Pakistan vision.docx`**（41.1 KB，与本库已收 2025-12 巴通信部 `30be03d9` 与 2026-11 尼泊尔外交部 `07213fea` 构成跨越整年的 SideWinder 伪政府子域远程模板注入三维序列）。文档零宏封装 EMF 图像，在 `word/_rels/document.xml.rels` 中隐藏外部链接 **`hxxps://pmo-gov-pk[.]snagdrive[.]com/17441/1/38669/2/32/0/0/m/files-8e4de920/Font_Updates[.]rtf`**，打开瞬间自动静默下载 `Font_Updates.rtf` 触发漏洞链！

### 实测字节级取证证据
- 巴总理府子域仿冒 + 远程 RTF 模板铁证：`word/_rels/document.xml.rels` 指向 `hxxps://pmo-gov-pk[.]snagdrive[.]com/17441/1/38669/2/32/0/0/m/files-8e4de920/Font_Updates[.]rtf`（41,143 字节）。

## 3. 端到端诱骗与执行链条

向巴基斯坦高端政务与通信部门发送“数字巴基斯坦愿景”文档 -> 零宏结构绕过宏管控 -> Word 打开静默请求伪总理府域名拉取 `Font_Updates.rtf` 植入 `SideWinder` 后门。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.docx` 外部模板关系指向 `<政府缩写>-gov-<国别>.*/*.rtf` 直接 100% 静态判黑；`HSDR` 阻断 `WINWORD.EXE` 静默拉取并解析陌生域名远程 RTF。
