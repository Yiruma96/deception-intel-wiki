---
type: sample-analysis
title: "Windows 2026-11 南亚 SideWinder APT 外交诱饵 Travel Advisory-Iran .docx（伪造尼泊尔外交部域名 mofa-gov-np[.]donwloaad-file[.]org 远程模板注入 Fontlayer.rtf 实样）"
track: "APT攻击"
platform: "Windows"
family: "SideWinder-RemoteTemplate-DOCX"
sha256: "07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12"
sample_date: "2026-11-13"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/07213fea47525bfd/07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12.doc"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12.zip"
parent_page: "[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链.md"
attack_surface: ["Windows-OOXML-RemoteTemplate-Injection", "APT-Diplomatic-Spearphishing"]
coercion_mechanisms: ["middle-east-iran-diplomatic-travel-advisory-lure"]
evasion_techniques: ["zero-macro-docx-external-rtf-template-fetch", "forged-nepal-mofa-subdomain-typosquat"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-11 南亚 SideWinder APT 外交诱饵 Travel Advisory-Iran .docx（伪造尼泊尔外交部域名 mofa-gov-np[.]donwloaad-file[.]org 远程模板注入 Fontlayer.rtf 实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`SideWinder-RemoteTemplate-DOCX` | 关联事件页：[[[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12` |
| **归档 SHA-256（MalwareBazaar）** | `07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12` |
| **原始样本名 / 格式 / 体积** | `Travel Advisory-Iran .docx` / `doc` / `16,841` bytes |
| **捕获时间 / 家族标签** | `2026-11-13` / `SideWinder` |
| **本地解压样本路径（永久留存）** | [07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/07213fea47525bfd/07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12.doc) |
| **本地原始加密归档（永久留存）** | [07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-13 实时捕获的 **南亚活跃组织 `SideWinder`（Rattlesnake / T-APT-04）最新外交议题武器化文档 `Travel Advisory-Iran .docx`**（16.8 KB，不含任何 VBA 宏，完全零宏结构）。解包 OOXML 关系文件 **`word/_rels/document.xml.rels`** 实测提取外部恶意模板链接 **`hxxps://mofa-gov-np[.]donwloaad-file[.]org/19328/1/38665/2/32/0/0/m/files-608fc3a9/Fontlayer[.]rtf`**——攻击者巧妙使用子域名冒充尼泊尔外交部官方域名 `mofa.gov.np`，主域则采用刻意双写字母的 typosquatting 域名 `donwloaad-file[.]org`，并在路径中编码受害者追踪 ID；Word 打开文档瞬间即静默拉取远程漏洞文档 `Fontlayer.rtf` 触发二阶段内存载荷。

### 实测字节级取证证据
- 零宏远程模板注入铁证：`word/_rels/document.xml.rels` 直接指向 `hxxps://mofa-gov-np[.]donwloaad-file[.]org/19328/1/38665/2/32/0/0/m/files-608fc3a9/Fontlayer[.]rtf`，且打包 `deer.jpg`/`rhino.jpg` 伪装图文内容（16,841 字节）。

## 3. 端到端诱骗与执行链条

以伊朗局势旅行安全通告 `Travel Advisory-Iran .docx` 定向投递南亚外交/政务人员 -> 零宏 DOCX 绕过宏封禁策略 -> Word 打开自动请求伪尼泊尔外交部子域下载 `Fontlayer.rtf` 漏洞文档 -> 无感植入 `SideWinder` 窃密框架。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 解析所有 `.docx` 内 `word/_rels/*.rels` 的 `TargetMode="External"` 外部链接，凡指向 `.rtf`/`.dotm`/拼写仿冒政府子域名立即 100% 静态判黑；`HSDR` 阻断 `WINWORD.EXE` 从非受信域名自动拉取并渲染远程 RTF 模板。
