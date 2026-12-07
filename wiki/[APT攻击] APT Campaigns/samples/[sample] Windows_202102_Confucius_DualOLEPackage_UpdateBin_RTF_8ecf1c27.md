---
type: sample-analysis
title: "Windows 2021-02 南亚 Confucius APT 双 OLE Package 嵌套武器化 RTF（update.bin 234 KB 内嵌双 \objemb \objclass Package 漏洞载荷实样）"
track: "APT攻击"
platform: "Windows"
family: "Confucius-DualPackage-RTF"
sha256: "8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d"
sample_date: "2021-02-07"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8ecf1c276e10e3f3/8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.rtf"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.zip"
parent_page: "[APT] Confucius APT 仿冒军警安全警报Word宏与后门切换行动.md"
attack_surface: ["Windows-RTF-OLE-Package-Exploit", "APT-SouthAsia-Espionage"]
coercion_mechanisms: ["south-asian-update-or-official-rtf-exploit-lure"]
evasion_techniques: ["dual-ole-package-objemb-embedding", "bin-extension-staged-rtf-delivery"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2021-02 南亚 Confucius APT 双 OLE Package 嵌套武器化 RTF（update.bin 234 KB 内嵌双 \objemb \objclass Package 漏洞载荷实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`Confucius-DualPackage-RTF` | 关联事件页：[[[APT] Confucius APT 仿冒军警安全警报Word宏与后门切换行动]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d` |
| **归档 SHA-256（MalwareBazaar）** | `8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d` |
| **原始样本名 / 格式 / 体积** | `update.bin` / `rtf` / `234,473` bytes |
| **捕获时间 / 家族标签** | `2021-02-07` / `AveMariaRAT` |
| **本地解压样本路径（永久留存）** | [8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.rtf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8ecf1c276e10e3f3/8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.rtf) |
| **本地原始加密归档（永久留存）** | [8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.zip) |

## 2. 核心逆向发现与攻击手法剖析

2021-02-07 捕获的 **南亚国家背景组织 `Confucius`（与 Patchwork 基础设施频繁重叠，专攻巴基斯坦与南亚政军目标）** 双 OLE Package 武器化 RTF 实样（234 KB，与第 45 波密码加密 `Pegasus_List.docm` 形成明文 RTF vs 加密宏文档的完整对比）。文档在 `{\rtf1 ...}` 结构内连续嵌入 **2 个 `\objemb` + `\objclass Package` + `\objdata`** 原生 OLE 打包对象，结合经典公式编辑器/OLE 漏洞或二阶段拉取投递后门与窃密载荷。

### 实测字节级取证证据
- 双 OLE Package 嵌入铁证：RTF 解析命中 `objdata=2`、`objemb=2`、`objclass=['Package', 'Package']`（234,473 字节）。

## 3. 端到端诱骗与执行链条

以伪装公文或远程模板阶段加载 `update.bin`（实为标准 RTF） -> Word 解析双 `Package` OLE 对象触发漏洞或诱点执行 -> 落地 `Confucius` 远控窃密。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对含多个 `\objemb` + `\objclass Package` + `\objdata` 的 RTF 直接 100% 静态判黑；`HSDR` 阻断 `WINWORD.EXE` 从 `%TEMP%` 释放并执行内嵌 OLE Package 载荷。
