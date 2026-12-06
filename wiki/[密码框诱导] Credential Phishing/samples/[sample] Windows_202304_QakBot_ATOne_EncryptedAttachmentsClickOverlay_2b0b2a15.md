---
title: "Windows 2023-04 QakBot 视觉遮罩 OneNote 陷阱 AT.one（伪加密附件 Click on the button below 覆盖 PE 实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "QakBot-OneNote-ClickOverlay"
sha256: "2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516"
first_seen: "2023-04-19"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2b0b2a15f00c6eed\2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.one"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-OneNote-VisualOverlay-Trap", "Windows-Bank-Email-Credential-Theft"]
coercion_mechanisms: ["fake-encrypted-attachments-click-button-below-overlay"]
evasion_techniques: ["onenote-image-overlay-hiding-embedded-pe", "zero-macro-onenote-container"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2023-04 QakBot 视觉遮罩 OneNote 陷阱 AT.one（伪加密附件 Click on the button below 覆盖 PE 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516` |
| **归档 SHA-256（MalwareBazaar）** | `2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516` |
| **原始文件名 / 类型** | `AT.one` / `one`（`216,626` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `QakBot-OneNote-ClickOverlay` |
| **首次捕获日期 / 情报标签** | `2023-04-19` / `1681731194, BB24, one, Qakbot, Quakbot` |
| **本地解包实样路径** | [2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.one](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2b0b2a15f00c6eed/2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.one) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2b0b2a15f00c6eed\2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.one`) |
| **本地原始加密归档路径** | [2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.zip`) |
| **挂载父页面** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实样深度逆向摘要

2023-04-19 捕获的 216 KB 经典视觉按钮遮罩型 **`QakBot` OneNote 陷阱 `AT.one`**。样本在 OneNote 画布上高显眼度渲染提示语 **`"This Document contains encrypted Attachments, to receive them, Click on the button below."`**，并将多个隐藏内嵌载荷直接叠放在伪造的“Open/View”按钮图层之下，使受害者误以为正在解密受保护商务附件而直接触发 `ONENOTE.EXE` 执行恶意内嵌载荷。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`one` / `216,626` 字节
- 高频重复视觉诱导按钮铁证：`.one` 节点内 6 次嵌入 `This Document contains encrypted Attachments, to receive them, Click on the button below.` 文本叠加隐藏 PE，制造大面积热区点击陷阱。

## 4. 真实诱导与攻击链还原

以受保护商务文档名义投递 `AT.one` -> 受害者打开看到“本文档含加密附件，点击下方按钮解密查看” -> 双击覆盖图层触发内嵌载荷 -> 植入 `QakBot` 窃取凭据与邮件线程。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`page-tagger` 与 `SG` 针对 OneNote 出现“encrypted Attachments / Click on the button below”且页面叠加内嵌可执行体直接红牌阻断；`HSDR` 禁止 `ONENOTE.EXE` 拉起任何子可执行进程。
