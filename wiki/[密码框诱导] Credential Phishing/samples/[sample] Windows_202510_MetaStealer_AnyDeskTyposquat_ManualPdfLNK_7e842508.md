---
title: "Windows 2025-10 MetaStealer 仿冒 AnyDesk 拼写劫持 LNK manual.pdf.lnk（anydesck.net + 同源构建机 desktop-gm3ka0f 实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "MetaStealer-AnyDeskSpoof-LNK"
sha256: "7e842508efd53126810a97c13cc5f0eb173703c1288538bf365ef36e69e2a651"
first_seen: "2025-10-29"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7e842508efd53126\7e842508efd53126810a97c13cc5f0eb173703c1288538bf365ef36e69e2a651.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\7e842508efd53126810a97c13cc5f0eb173703c1288538bf365ef36e69e2a651.zip"
parent_page: "[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案.md"
attack_surface: ["Windows-LNK-Command-Execution", "Typosquatting-Brand-Impersonation"]
coercion_mechanisms: ["software-manual-pdf-double-ext-lure", "anydesk-typosquat-domain-trust-abuse"]
evasion_techniques: ["anydesck-typosquatting-domain", "relative-path-cmd-lnk-execution"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2025-10 MetaStealer 仿冒 AnyDesk 拼写劫持 LNK manual.pdf.lnk（anydesck.net + 同源构建机 desktop-gm3ka0f 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `7e842508efd53126810a97c13cc5f0eb173703c1288538bf365ef36e69e2a651` |
| **归档 SHA-256（MalwareBazaar）** | `7e842508efd53126810a97c13cc5f0eb173703c1288538bf365ef36e69e2a651` |
| **原始文件名 / 类型** | `manual.pdf.lnk` / `lnk`（`2,965` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `MetaStealer-AnyDeskSpoof-LNK` |
| **首次捕获日期 / 情报标签** | `2025-10-29` / `lnk, metastealer` |
| **本地解包实样路径** | [7e842508efd53126810a97c13cc5f0eb173703c1288538bf365ef36e69e2a651.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7e842508efd53126/7e842508efd53126810a97c13cc5f0eb173703c1288538bf365ef36e69e2a651.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7e842508efd53126\7e842508efd53126810a97c13cc5f0eb173703c1288538bf365ef36e69e2a651.lnk`) |
| **本地原始加密归档路径** | [7e842508efd53126810a97c13cc5f0eb173703c1288538bf365ef36e69e2a651.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/7e842508efd53126810a97c13cc5f0eb173703c1288538bf365ef36e69e2a651.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\7e842508efd53126810a97c13cc5f0eb173703c1288538bf365ef36e69e2a651.zip`) |
| **挂载父页面** | [[[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案]] |

## 2. 实样深度逆向摘要

2025-10-29 捕获的 **`MetaStealer` 品牌拼写劫持快捷方式 `manual.pdf.lnk`**（2,965 字节，伪装 Edge 图标）。样本在命令行中指向高度迷惑性的 **AnyDesk 拼写劫持域名 `hxxps://anydesck[.]net/download/setup[.]pdf`**（多加一个 `c`），并保留与 2025-12 UPS 活动（`77422ac5`）完全一致的构建机追踪指纹 `desktop-gm3ka0f`，完整展示同一商业窃密团伙如何在两个月内无缝切换“远控软件手册”与“UPS 物流通知”两套社工剧本。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`lnk` / `2,965` 字节
- **文件头魔数**：`0x4c000000`
- **提取网络指标（已去活）**：`hxxps://anydesck[.]net/download/setup[.]pdf, hxxps://anydesk[.]com`
- 拼写劫持域名 `anydesck[.]net` + 与 `upsinfo2025[.]com` 共享 LNK 主机指纹 `desktop-gm3ka0f`。

## 4. 真实诱导与攻击链还原

以“远程协助操作手册 `manual.pdf.lnk`”诱骗双击 -> 触发 `cmd.exe` 从 `anydesck[.]net` 下载掩护文档与 `MetaStealer` 载荷 -> 收割终端全部保存凭据与加密钱包。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.pdf.lnk` 双扩展名调用 `cmd.exe` 与高频品牌拼写劫持域名（`anydesck`）静态判黑；`HSDR` 拦截 `cmd.exe` 异常外联下载并启动窃密进程。
