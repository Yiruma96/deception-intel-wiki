---
type: sample-analysis
title: "Windows 2026-01 QakBot 保密协议诱饵 NDA_Agreements.url（UTF-16LE 宽字符防扫描 + 仿微软域 microsoft[.]com-app[.]cc + 倒写 .fdp.msi 实样）"
track: "高危权限诱导"
platform: "Windows"
family: "QakBot-UTF16Spaced-URL"
sha256: "ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c"
sample_date: "2026-01-20"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ecbae8b8954107b4/ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c.url"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-URL-SMB-WebDAV-Execution", "Ransomware-Initial-Access-Loader"]
coercion_mechanisms: ["corporate-nda-confidentiality-agreement-lure"]
evasion_techniques: ["utf16le-widechar-url-signature-evasion", "typosquatted-microsoft-com-app-cc-domain", "reversed-fdp-msi-extension-obfuscation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-01 QakBot 保密协议诱饵 NDA_Agreements.url（UTF-16LE 宽字符防扫描 + 仿微软域 microsoft[.]com-app[.]cc + 倒写 .fdp.msi 实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`QakBot-UTF16Spaced-URL` | 关联事件页：[[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c` |
| **归档 SHA-256（MalwareBazaar）** | `ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c` |
| **原始样本名 / 格式 / 体积** | `NDA_Agreements_2026-01-17-06-50-28.pdf.url` / `url` / `478` bytes |
| **捕获时间 / 家族标签** | `2026-01-20` / `Quakbot` |
| **本地解压样本路径（永久留存）** | [ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c.url](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ecbae8b8954107b4/ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c.url) |
| **本地原始加密归档（永久留存）** | [ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-01-20 实时捕获的 **`QakBot` 关联企业法务保密协议诱饵 `NDA_Agreements_2026-01-17-06-50-.url`**（478 字节）。相较普通 ASCII `.url`，该样本叠加了三重精细对抗：（1）全文件采用 **UTF-16LE 宽字符编码**（每字节后插 `0x00`），令仅扫描 ASCII 文本的网关规则全部漏检；（2）目标指向仿冒微软官网的视觉混淆域 **`microsoft[.]com-app[.]cc`**；（3）远端载荷刻意将 `.pdf` 倒写为 **`.fdp.msi`（`NDA_Agreements.fdp.msi`）** 配合 Edge PDF 图标，双击即通过远程共享直接触发 `msiexec` 静默安装加载器！

### 实测字节级取证证据
- UTF-16LE 宽字符 + 仿微软域名 + `.fdp.msi` 铁证：`URL=file:\\microsoft[.]com-app[.]cc\download\6f14\NDA_Agreements[.]fdp[.]msi`（478 字节 UTF-16LE，配 `msedge.exe` `IconIndex=11`）。

## 3. 端到端诱骗与执行链条

邮件投递日期化保密协议 `NDA_Agreements...url` -> UTF-16LE 绕过 ASCII 网关检测 -> 双击挂载伪微软域共享直接执行 `.fdp.msi` 植入初始访问后门。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 对 `.url` 自动进行 UTF-16LE/ASCII 双编码归一化解析，凡 `file:\\` 指向外网域名 `.msi`/`.exe` 直接 100% 静态判黑；`HSDR` 阻断 `msiexec.exe` 直接安装外网 UNC/WebDAV 路径 MSI。
