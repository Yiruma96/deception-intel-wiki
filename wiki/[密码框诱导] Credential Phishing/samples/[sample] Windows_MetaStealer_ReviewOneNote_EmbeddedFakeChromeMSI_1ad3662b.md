---
title: "Windows MetaStealer OneNote 陷阱 review.one（3.28MB 笔记内直接封装伪造 Google Chrome 112 MSI 安装器实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Windows"
family: "MetaStealer"
sha256: "1ad3662bd1d6f59db2c6875873efb388980359e1af16c355bc5eee190704456c"
first_seen: "2023-05-04"
source_pool: "live_malwarebazaar"
parent_event: "[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1ad3662bd1d6f59d\1ad3662bd1d6f59db2c6875873efb388980359e1af16c355bc5eee190704456c.one"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\1ad3662bd1d6f59db2c6875873efb388980359e1af16c355bc5eee190704456c.zip"
attack_surface: ["Windows-OneNote-Embedded-MSI", "Windows-Browser-Installer-Masquerade"]
coercion_mechanisms: ["document-review-onenote-lure", "fake-google-chrome-msi-masquerade"]
evasion_techniques: ["onenote-embedded-3.28mb-msi-container", "spoofed-google-chrome-112-metadata", "wix-wrapped-arguments"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# Windows MetaStealer OneNote 陷阱 review.one（3.28MB 笔记内直接封装伪造 Google Chrome 112 MSI 安装器实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `1ad3662bd1d6f59db2c6875873efb388980359e1af16c355bc5eee190704456c` |
| **原始交付文件名 / 归档** | `review.one` |
| **归属家族 / 赛道** | `MetaStealer` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2023-05-04`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `3,361,760` 字节 |
| **本地落盘路径（永久留存）** | [1ad3662bd1d6f59db2c6875873efb388980359e1af16c355bc5eee190704456c.one](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1ad3662bd1d6f59d/1ad3662bd1d6f59db2c6875873efb388980359e1af16c355bc5eee190704456c.one) |
| **本地归档路径** | [1ad3662bd1d6f59db2c6875873efb388980359e1af16c355bc5eee190704456c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/1ad3662bd1d6f59db2c6875873efb388980359e1af16c355bc5eee190704456c.zip) |
| **父级事件档案** | [[[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2]] |

## 2. 核心发现摘要

3.28 MB **`MetaStealer`** OneNote 嵌套攻击实样 `review.one`（`1ad3662b`，MalwareBazaar 标签 `embedded_MSI`）。区别于 `IcedID` 在 OneNote 内嵌轻量 VBS，本样本直接在 `.one` 笔记中封装了一整份伪冒正版浏览器的 **WiX MSI 安装包**——内部元数据高仿 **`ProductName = Google Chrome`、`Google Chrome 112.0.5615.138`、`Google LLC`**，利用 `WRAPPED_ARGUMENTS` 隐藏执行参数，在受害者双击笔记内伪装按钮后借 Chrome 假身份麻痹 UAC/安装感知并静默释放 `MetaStealer` 窃取凭据。

## 3. 逆向与静态结构实证

- 笔记内嵌假 Chrome MSI 铁证：在 OneNote `e4525c7b` 容器内直接检出 `PE_MZ` 与完整 WiX MSI 元数据串 `ProductNameGoogle Chrome`、`Google Chrome 112[.]0[.]5615[.]138`、`Google LLC`、`WRAPPED_ARGUMENTS`、`{68AACFDD-4C27-4450-9C2C-22E0600C0F4E}`。
- OneNote 多载荷形态补全：连同 `IcedID`（内嵌 VBS `4cdab057`）与 `AZORult`（内嵌 PE `1dfc5e26`），完整覆盖 `.one` 内嵌脚本、MSI 与原生 PE 三大变体。

## 4. 完整诱导与攻击链还原

以文件审阅通知发送 `review.one` -> 诱导双击笔记内嵌伪装附件 -> 拉起内嵌假 `Google Chrome 112` MSI 安装器 -> 静默落地 `MetaStealer` 窃取真实 Chrome/Edge 密码库、Cookie 与加密钱包。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-OneNote-Embedded-MSI`, `Windows-Browser-Installer-Masquerade`
- **诱导心理机制**：`document-review-onenote-lure`, `fake-google-chrome-msi-masquerade`
- **对抗逃逸特征**：`onenote-embedded-3.28mb-msi-container`, `spoofed-google-chrome-112-metadata`, `wix-wrapped-arguments`
- **分层落地判定**：`SG` 递归检测 `.one` 内嵌 OLE2/MSI 并在无 Google 有效签名却冒充 `Google Chrome / Google LLC` 时直接判黑；`HSDR` 阻断 `ONENOTE.EXE` 直接拉起内嵌 `msiexec.exe` 安装未知载荷；`3B-Agent` 结合审阅诱饵拦截。
