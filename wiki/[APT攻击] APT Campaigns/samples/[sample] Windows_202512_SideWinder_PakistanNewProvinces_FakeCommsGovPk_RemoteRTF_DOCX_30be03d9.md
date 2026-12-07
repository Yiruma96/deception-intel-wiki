---
type: sample-analysis
title: "Windows 2025-12 南亚 SideWinder 冒充巴基斯坦联邦通信部新省划设简报 Brief National Initiative for New Provinces.docx（伪域 www-communications-gov-pk[.]fetchdrive[.]org 远程注入实样）"
track: "APT攻击"
platform: "Windows"
family: "SideWinder-RemoteTemplate-DOCX"
sha256: "30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b"
sample_date: "2025-12-11"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/30be03d9709a15d6/30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b.doc"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b.zip"
parent_page: "[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链.md"
attack_surface: ["Windows-OOXML-RemoteTemplate-Injection", "APT-Government-Policy-Spearphishing"]
coercion_mechanisms: ["pakistan-federal-ministry-policy-brief-lure"]
evasion_techniques: ["zero-macro-docx-external-rtf-template-fetch", "forged-pakistan-ministry-subdomain-fetchdrive"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2025-12 南亚 SideWinder 冒充巴基斯坦联邦通信部新省划设简报 Brief National Initiative for New Provinces.docx（伪域 www-communications-gov-pk[.]fetchdrive[.]org 远程注入实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`SideWinder-RemoteTemplate-DOCX` | 关联事件页：[[[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b` |
| **归档 SHA-256（MalwareBazaar）** | `30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b` |
| **原始样本名 / 格式 / 体积** | `Brief National Initiative for New Provinces.docx` / `doc` / `15,933` bytes |
| **捕获时间 / 家族标签** | `2025-12-11` / `SideWinder` |
| **本地解压样本路径（永久留存）** | [30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/30be03d9709a15d6/30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b.doc) |
| **本地原始加密归档（永久留存）** | [30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-12-11 捕获的 **南亚活跃组织 `SideWinder` 精准针对巴基斯坦中央部委的政策简报诱饵 `Brief National Initiative for New Provinces.docx`**（15.9 KB，与第 49 波 2026-11 伊朗旅行通告 `07213fea` 形成跨年度持续武器化对照）。文档正文极为考究，冒充“巴基斯坦联邦通信部长办公室（`Office of the Federal Minister for Communications, Government of Pakistan`）”起草的新省行政区划改革政策简报，完全不含任何 VBA 宏，却在 `word/_rels/document.xml.rels` 中隐藏了指向 **`hxxps://www-communications-gov-pk[.]fetchdrive[.]org/17726/1/2573/2/32/0/0/m/files-f1f41bb3/Fontlayer[.]rtf`** 的外部模板注入链接（子域完美仿冒巴通信部官网 `www.communications.gov.pk`），打开瞬间静默拉取 `Fontlayer.rtf` 触发漏洞链！

### 实测字节级取证证据
- 巴基斯坦部委政策诱饵与远程模板铁证：`word/document.xml` 载有 `Proposed Formation of New Provinces — Office of the Federal Minister for Communications Government of Pakistan`，`document.xml.rels` 指向 `hxxps://www-communications-gov-pk[.]fetchdrive[.]org/17726/1/2573/2/32/0/0/m/files-f1f41bb3/Fontlayer[.]rtf`。

## 3. 端到端诱骗与执行链条

向巴基斯坦政界与公务员定向投递零宏政策简报 `.docx` -> 绕过宏禁用策略 -> Word 自动请求伪巴通信部域名拉取远程 `Fontlayer.rtf` -> 静默执行 `SideWinder` 窃密载荷。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 校验 `.docx` 全部 `.rels` 中的外部模板 URI，凡含多段短横线仿冒 `.gov` 子域且拉取 `.rtf` 100% 静态判黑；`HSDR` 阻断 `WINWORD.EXE` 自动拉取并执行陌生域名远程 RTF。
