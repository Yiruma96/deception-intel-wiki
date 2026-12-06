---
title: "[sample] WebSmuggle_OLE2Base64JS_5c2a5a4f（4.58MB JS载荷内嵌Base64完整OLE2复合文档头0M8R4KGxGuE走私投放）"
category: 密码框诱导
platform: Web/JS
family: OLE2-Base64SmuggleJS
sha256: 5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a
archive_sha256: 035ba87466b849a5f3d5fff27af2a3edaa77166dc7c803bde6ac185b2e9b5f13
first_seen: 2025-2026
parent_event: "[[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.zip"
attack_surface: ["browser_js_document_smuggling"]
coercion_mechanisms: ["embedded_ole2_office_doc_smuggling"]
evasion_techniques: ["4_58mb_base64_ole2_compound_doc_in_js", "zero_external_network_urls"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, Web/JS, 密码框诱导, OLE2-Base64SmuggleJS]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] WebSmuggle_OLE2Base64JS_5c2a5a4f（4.58MB JS载荷内嵌Base64完整OLE2复合文档头0M8R4KGxGuE走私投放）

> **一句话核心结论**：4.58 MB 巨型 JavaScript 走私样本，将完整 Microsoft OLE2 复合办公文档（Base64 标志头 `0M8R4KGxGuE...` 对应魔数 `D0 CF 11 E0 A1 B1 1A E1`）整体内联于 `var b=...` 字符串中，在客户端离线还原投放规避网关附件查杀。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a` |
| 威胁家族 / 平台 / 日期 | **OLE2-Base64SmuggleJS** / Web/JS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |
| 原始文件名 / 体积 | `5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.js` / `4,581,010` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `无签名/脚本` (`id=N/A`) |
| 本地样本实体路径 | [5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **OLE2 复合文档整包 Base64 走私**：文件头直接出现 `0M8R4KGxGuEAAAAAAAAAAAAAAAAAAAAAPgAEAP7/DAAG...`（标准 MS Office/MSI 复合文档头），与同池 `31ef50ba`（5.92 MB `var eqa=...`）证实批量生成化离线文档走私工具链。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`browser_js_document_smuggling`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`embedded_ole2_office_doc_smuggling`
- **对抗规避手法（`evasion_techniques`）**：`4_58mb_base64_ole2_compound_doc_in_js`, `zero_external_network_urls`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
