---
title: "Windows 2026-11 MeshAgent 条款协议诱饵 terms_and_conditions.pdf.lnk（8080 端口 WebDAV UNC 远程直启 EXE 实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "MeshAgent-WebDAV-LNK"
sha256: "5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06"
first_seen: "2026-11-04"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5cc241140c015634\5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06.zip"
parent_page: "[APT] Blind Eagle滥用Windows库配置文件挂载远程WebDAV目录诱导资源管理器双击木马案.md"
attack_surface: ["Windows-LNK-WebDAV-Port8080-Exec", "Windows-OpenSource-RMM-Abuse"]
coercion_mechanisms: ["terms-and-conditions-pdf-double-ext-pretext", "msedge-pdf-icon-masquerade"]
evasion_techniques: ["non-standard-port8080-webdav-unc-execution", "zero-local-binary-remote-share-launch"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-11 MeshAgent 条款协议诱饵 terms_and_conditions.pdf.lnk（8080 端口 WebDAV UNC 远程直启 EXE 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06` |
| **归档 SHA-256（MalwareBazaar）** | `5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06` |
| **原始文件名 / 类型** | `terms_and_conditions.pdf.lnk` / `lnk`（`1,615` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `MeshAgent-WebDAV-LNK` |
| **首次捕获日期 / 情报标签** | `2026-11-04` / `MeshAgent` |
| **本地解包实样路径** | [5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/5cc241140c015634/5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5cc241140c015634\5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06.lnk`) |
| **本地原始加密归档路径** | [5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\5cc241140c015634805a51d62ac1afe626c741a6a6cb181c6952723e73889a06.zip`) |
| **挂载父页面** | [[[APT] Blind Eagle滥用Windows库配置文件挂载远程WebDAV目录诱导资源管理器双击木马案]] |

## 2. 实样深度逆向摘要

2026-11-04 实时捕获的 **`MeshAgent` 商业/开源 RMM 远程共享直启型 LNK `terms_and_conditions.pdf.lnk`**（1,615 字节，伪装为 `msedge.exe` PDF 图标）。样本在 `.lnk` 目标路径中直接指向非标准端口 WebDAV 远程共享 **`\\thermesconditiona[.]icu@8080\file\terms_and_conditions[.]exe`**（与同日西语死循环 UAC `MeshAgent` `.bat` `07e26317` 形成多载体协同），用户双击瞬间即通过 Windows WebClient 服务从 8080 端口远程加载执行 `MeshAgent` 远控代理，实现零本地 EXE 落地投毒。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`lnk` / `1,615` 字节
- **文件头魔数**：`0x4c000000`
- 非标端口 `@8080` WebDAV 远程直启铁证：LNK UTF-16LE 与 ASCII 段同时指向 `\\thermesconditiona[.]icu@8080\file\terms_and_conditions[.]exe`，配 `msedge[.]exe` 图标。

## 4. 真实诱导与攻击链还原

以商务“服务条款与协议”附件发送 `terms_and_conditions.pdf.lnk` -> 受害者双击触发 Windows WebClient 访问 `@8080` 远程 WebDAV -> 直接远程拉起预配置 `MeshAgent` 接管整机。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.lnk` 指向含 `@<port>` WebDAV UNC 远程 `.exe` 路径 100% 静态判黑；`HSDR` 阻断从非内网 WebDAV 共享路径直接创建进程。
