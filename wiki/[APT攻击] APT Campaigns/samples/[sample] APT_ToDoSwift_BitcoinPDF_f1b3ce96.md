---
title: "[sample] APT_ToDoSwift_BitcoinPDF_f1b3ce96（2024-07 朝鲜BlueNoroff有效香港开发者签名SwiftUI假比特币研报PDF应用）"
category: APT攻击
platform: macOS
family: ToDoSwift
sha256: f1b3ce96462027644f9caa314d3da745dab139ee1cb14fe508234e76bd686f93
archive_sha256: 4e54b17b73fba53ad6f220b0df9fda8b62a1aecf4110912cb28c1bb11663ce7d
first_seen: 2024-07-16
parent_event: "[[[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ToDoSwift.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ToDoSwift.zip"
attack_surface: ["macos_signed_trojanized_pdf_app", "macos_apt_implant"]
coercion_mechanisms: ["bitcoin_price_prediction_pdf_icon_lure", "decoy_google_drive_pdf_display"]
evasion_techniques: ["valid_apple_developer_id_cert", "swiftui_universal_fat_bundle", "google_drive_decoy_pdf_masking"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, ToDoSwift]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_ToDoSwift_BitcoinPDF_f1b3ce96（2024-07 朝鲜BlueNoroff有效香港开发者签名SwiftUI假比特币研报PDF应用）

> **一句话核心结论**：真实 Objective-See `ToDoSwift.zip`（2024-07-16）实测样本，将 SwiftUI 应用伪装成比特币行情研报 `Predicting Bitcoin and Altcoins Prices (2024-07-16).app` 并由有效香港公司苹果开发者证书 `Leap World Hongkong Limited (TL684RWA2X)` 签名，双击后一边从 Google Drive 展示真实诱饵 PDF 一边静默从 `buy2x[.]com` 拉取后门。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `f1b3ce96462027644f9caa314d3da745dab139ee1cb14fe508234e76bd686f93` |
| 归档包 SHA-256 / 体积 | `4e54b17b73fba53ad6f220b0df9fda8b62a1aecf4110912cb28c1bb11663ce7d` / `164,307` 字节（含 `11` 项） |
| 威胁家族 / 平台 / 来源池 | **ToDoSwift** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS]] |
| 归档内核心路径 | `ToDoSwift/Predicting Bitcoin and Altcoins Prices (2024-07-16).app/Contents/MacOS/TodoTasks` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Developer ID Application: Leap World Hongkong Limited (TL684RWA2X)` (`id=MasaMatsu.TodoTasks`) |
| Info.plist 关键属性 | `CFBundleIdentifier=None` / `LSUIElement=None` |
| 静态命中行为特征 | `encrypted_or_minimal_static_strings` |
| 本地实体归档路径（密码 `infect3d / infected`） | [ToDoSwift.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/ToDoSwift.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ToDoSwift.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **真实有效企业证书滥用**：Universal Fat `TodoTasks`（`f1b3ce964620`）携有效苹果签发证书 `Developer ID Application: Leap World Hongkong Limited (TL684RWA2X)`，CodeDirectory 标识 `MasaMatsu.TodoTasks`，静态链接 `SwiftUI`、`Combine`、`CoreData`，轻松绕过 Gatekeeper 拦截。
- **真假双线障眼法实证**：二进制明文同时检出合法诱饵 PDF 下载地址 `hxxps://drive[.]usercontent[.]google[.]com/download?id=1xflBpAVQrwIS3UQqynb8iEj6gaCIXczo`（向受害者打开正常研报消除疑虑）与恶意二阶段拉取点 `hxxp://buy2x[.]com/OcMySY5QNkY/...`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `.app` 捆绑包却以“日期+研报标题”伪装成 PDF 文档 + 第三方空壳企业签名 + 同时内嵌 Google Drive 诱饵与外域载荷 URL | **直接命中** |
| `HSDR` | 监测首次运行的 SwiftUI 应用在拉起 PDF 预览同时静默外联非关联域下载并执行隐藏载荷 | **直接命中** |
| `3B-Agent` | 提示并阻断“邮件/聊天下载的研报实为 `.app` 可执行包而非真实 PDF 文件”的典型文件类型伪装 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_signed_trojanized_pdf_app`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`bitcoin_price_prediction_pdf_icon_lure`, `decoy_google_drive_pdf_display`
- **对抗规避手法（`evasion_techniques`）**：`valid_apple_developer_id_cert`, `swiftui_universal_fat_bundle`, `google_drive_decoy_pdf_masking`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
