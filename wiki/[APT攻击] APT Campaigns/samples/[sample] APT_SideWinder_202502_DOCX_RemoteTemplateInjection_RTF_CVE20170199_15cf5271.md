---
title: "南亚 SideWinder APT 2025-02 DOCX 远程模板注入实样（document.xml.rels 外链 gso2[.]mail163[.]info/Profile.rtf）"
type: sample_analysis
track: "APT攻击"
platform: "Windows"
family: "SideWinder (Rattlesnake)"
sha256: "15cf5271c7b9b8ad22c4c96bc8674d9835e8d419fc1a6077f3b59fbd7e59d112"
first_seen: "2025-02-05"
source_pool: "live_malwarebazaar"
parent_event: "[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\15cf5271c7b9b8ad\15cf5271c7b9b8ad22c4c96bc8674d9835e8d419fc1a6077f3b59fbd7e59d112.docx"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\15cf5271c7b9b8ad22c4c96bc8674d9835e8d419fc1a6077f3b59fbd7e59d112.zip"
attack_surface: ["Windows-DOCX-Remote-Template-Injection", "APT-SouthAsia-Gov-SpearPhishing"]
coercion_mechanisms: ["new-appointment-official-notice-docx"]
evasion_techniques: ["zero-macro-clean-docx-container", "ooxml-rels-external-rtf-template-fetch", "cve-2017-0199-remote-stage", "mail163-lookalike-c2-domain"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# 南亚 SideWinder APT 2025-02 DOCX 远程模板注入实样（document.xml.rels 外链 gso2[.]mail163[.]info/Profile.rtf）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `15cf5271c7b9b8ad22c4c96bc8674d9835e8d419fc1a6077f3b59fbd7e59d112` |
| **原始交付文件名 / 归档** | `15cf5271c7b9b8ad22c4c96bc8674d9835e8d419fc1a6077f3b59fbd7e59d112.docx` |
| **归属家族 / 赛道** | `SideWinder (Rattlesnake)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2025-02-05`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,965,243` 字节 |
| **本地落盘路径（永久留存）** | [15cf5271c7b9b8ad22c4c96bc8674d9835e8d419fc1a6077f3b59fbd7e59d112.docx](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/15cf5271c7b9b8ad/15cf5271c7b9b8ad22c4c96bc8674d9835e8d419fc1a6077f3b59fbd7e59d112.docx) |
| **本地归档路径** | [15cf5271c7b9b8ad22c4c96bc8674d9835e8d419fc1a6077f3b59fbd7e59d112.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/15cf5271c7b9b8ad22c4c96bc8674d9835e8d419fc1a6077f3b59fbd7e59d112.zip) |
| **父级事件档案** | [[[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链]] |

## 2. 核心发现摘要

2025-02-05 捕获的南亚印度关联国家级 APT **`SideWinder`** **全库首例 `.docx` OOXML 远程模板注入（Remote Template Injection）实样**（1.92 MB，`15cf5271`）。文档本身为完全不含 VBA 宏的无害 `.docx` 外衣，仅在 `word/_rels/document.xml.rels` 中将外部模板指向仿冒网易邮箱的 C2 域名 **`hxxps://gso2[.]mail163[.]info/23308998/NewAppointment/Profile[.]rtf`**（含 8 位目标专属编号 `23308998` 与人事任命诱饵路径 `NewAppointment`）；受害者一打开文档，Word 即自动联网拉取远端恶意 `Profile.rtf` 触发 `CVE-2017-0199` / HTA 执行链。

## 3. 逆向与静态结构实证

- 零宏 OOXML 远程模板注入铁证：`word/_rels/document.xml.rels` 直接提取 `Target="hxxps://gso2[.]mail163[.]info/23308998/NewAppointment/Profile[.]rtf"`，使 1.92 MB `.docx` 自身呈现零宏、零漏洞载荷的绝对洁净外观。
- 精准模仿中文/区域邮箱域：`mail163[.]info` 高仿国内网易 `mail.163.com`，配合 `NewAppointment` 政务人事任命路径定向渗透巴基斯坦/中国/南亚外交及海事目标。

## 4. 完整诱导与攻击链还原

发送看似无害且不含宏的 1.92 MB `.docx` 人事任命公文 -> 目标用 Word 打开瞬间自动静默请求 `gso2[.]mail163[.]info/23308998/NewAppointment/Profile.rtf` -> 按目标指纹下发恶意 RTF/HTA 二阶段植入 `SideWinder` `StealerBot` 间谍框架。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-DOCX-Remote-Template-Injection`, `APT-SouthAsia-Gov-SpearPhishing`
- **诱导心理机制**：`new-appointment-official-notice-docx`
- **对抗逃逸特征**：`zero-macro-clean-docx-container`, `ooxml-rels-external-rtf-template-fetch`, `cve-2017-0199-remote-stage`, `mail163-lookalike-c2-domain`
- **分层落地判定**：`SG` 针对任何 `.docx` 的 `_rels/*.rels` 指向非企业内网外部 HTTP/HTTPS 域名拉取 `.rtf`/`.dotm` 远程模板直接 100% 静态拦截；`HSDR` 阻断 `WINWORD.EXE` 打开文档即静默拉取远程 `.rtf` 并派生 `mshta.exe`。
