---
title: "[sample] WebPhish_ReplyChainSpedition_42381393（2026-11 劫持德国物流公司真实发票会话导向被黑WordPress钓鱼落地页）"
category: 密码框诱导
platform: Web/HTML
family: ReplyChain-InvoicePhish
sha256: 42381393330a1f7ea15e92940367f0889a6f151c9cfea1a6bca084a4565d6910
first_seen: 2026-11-09
parent_event: "[[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\42381393330a1f7e\42381393330a1f7ea15e92940367f0889a6f151c9cfea1a6bca084a4565d6910.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\42381393330a1f7ea15e92940367f0889a6f151c9cfea1a6bca084a4565d6910.zip"
attack_surface: ["web_email_thread_hijack_phish"]
coercion_mechanisms: ["stolen_logistics_invoice_deadline_lure"]
evasion_techniques: ["compromised_wordpress_redirector", "microsoft_office_omml_html_wrapper"]
solvable_layers: ["page-tagger", "3B-Agent", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, Web/HTML, 密码框诱导, ReplyChain-InvoicePhish]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] WebPhish_ReplyChainSpedition_42381393（2026-11 劫持德国物流公司真实发票会话导向被黑WordPress钓鱼落地页）

> **一句话核心结论**：2026-11-09 同期德国物流公司财务会话劫持 HTML `Rechnung 32179.html`（含真实公司地址与电话签名及付款截止催促 `"Bitte bis 15.06 26 bez."`），滥用被入侵的合法 WordPress 站点 `beccamayfield[.]com/wordpress/?u=...` 跳板引流至凭据窃取页。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `42381393330a1f7ea15e92940367f0889a6f151c9cfea1a6bca084a4565d6910` |
| 威胁家族 / 平台 / 日期 | **ReplyChain-InvoicePhish** / Web/HTML / `2026-11-09` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |
| 原始文件名 / 体积 | `Rechnung 32179.html` / `14,759` 字节 |
| 本地样本实体路径 | [42381393330a1f7ea15e92940367f0889a6f151c9cfea1a6bca084a4565d6910.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/42381393330a1f7e/42381393330a1f7ea15e92940367f0889a6f151c9cfea1a6bca084a4565d6910.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\42381393330a1f7e\42381393330a1f7ea15e92940367f0889a6f151c9cfea1a6bca084a4565d6910.html`) |
| 本地加密归档包（密码 `infected`） | [42381393330a1f7ea15e92940367f0889a6f151c9cfea1a6bca084a4565d6910.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/42381393330a1f7ea15e92940367f0889a6f151c9cfea1a6bca084a4565d6910.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\42381393330a1f7ea15e92940367f0889a6f151c9cfea1a6bca084a4565d6910.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **同模板跨企业批量会话劫持**：与 `8c4ce7b0` 共享完全一致的 OMML HTML 包装与 `?u=<23位追踪码>` 重定向结构，实证 2026 Q4 欧洲德语区高发“失陷邮箱回复链 + 被黑 WordPress 跳板”财务钓鱼波次。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | 辅助 |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`web_email_thread_hijack_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`stolen_logistics_invoice_deadline_lure`
- **对抗规避手法（`evasion_techniques`）**：`compromised_wordpress_redirector`, `microsoft_office_omml_html_wrapper`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `3B-Agent`, `HSDR`
