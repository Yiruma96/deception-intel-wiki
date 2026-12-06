---
title: "[sample] WebPhish_ReplyChainOETSV_8c4ce7b0（2026-11 劫持奥地利机构真实往来邮件会话Rechnung AR 26-6955.html定向钓鱼跳转）"
category: 密码框诱导
platform: Web/HTML
family: ReplyChain-InvoicePhish
sha256: 8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a
first_seen: 2026-11-30
parent_event: "[[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8c4ce7b0474d0fa0\8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.zip"
attack_surface: ["web_email_thread_hijack_phish"]
coercion_mechanisms: ["stolen_real_business_email_thread_context", "invoice_bank_transfer_lure"]
evasion_techniques: ["microsoft_office_omml_html_wrapper", "per_victim_tracking_token_redirect"]
solvable_layers: ["page-tagger", "3B-Agent", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, Web/HTML, 密码框诱导, ReplyChain-InvoicePhish]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] WebPhish_ReplyChainOETSV_8c4ce7b0（2026-11 劫持奥地利机构真实往来邮件会话Rechnung AR 26-6955.html定向钓鱼跳转）

> **一句话核心结论**：2026-11-30 捕获的真实往来邮件劫持（Thread Hijacking）HTML 样本 `Rechnung AR 26-6955.html`，套用 Microsoft Office OMML 格式完整内嵌奥地利协会真实转账对话上下文，借 `?u=vc5ifi44...` 唯一追踪码引流至外域 `besbolkita[.]com` 窃取财务凭据。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a` |
| 威胁家族 / 平台 / 日期 | **ReplyChain-InvoicePhish** / Web/HTML / `2026-11-30` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |
| 原始文件名 / 体积 | `Rechnung AR 26-6955.html` / `2,663` 字节 |
| 本地样本实体路径 | [8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8c4ce7b0474d0fa0/8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8c4ce7b0474d0fa0\8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.html`) |
| 本地加密归档包（密码 `infected`） | [8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **高逼真度会话劫持语境**：正文保留发件人、收件人、日期与熟人问候（`"Guten Abend Manfred, anbei die Rechnung des ÖTSV zur Überweisung."`），极大降低企业财务警惕；点击账单即导向非关联钓鱼域 `hxxps://besbolkita[.]com/?u=vc5ifi44cbeqyknuo2t7myq`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | 辅助 |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`web_email_thread_hijack_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`stolen_real_business_email_thread_context`, `invoice_bank_transfer_lure`
- **对抗规避手法（`evasion_techniques`）**：`microsoft_office_omml_html_wrapper`, `per_victim_tracking_token_redirect`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `3B-Agent`, `HSDR`
