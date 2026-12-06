---
title: "Windows 2026-12 LxBaseRAT（首次入库家族）销售协议诱饵 Sales Agreement.vbs（合成企业遥测变量名 + 尾部高熵加密串实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "LxBaseRAT-VBS"
sha256: "649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0"
first_seen: "2026-12-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\649f6208250f218d\649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0.vbs"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-WSH-VBScript-RAT", "Windows-B2B-Contract-Lure"]
coercion_mechanisms: ["year-end-sales-agreement-dec28-pretext"]
evasion_techniques: ["synthetic-corporate-telemetry-variable-chaff", "ascii-high-entropy-comment-payload-tail"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-12 LxBaseRAT（首次入库家族）销售协议诱饵 Sales Agreement.vbs（合成企业遥测变量名 + 尾部高熵加密串实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0` |
| **归档 SHA-256（MalwareBazaar）** | `649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0` |
| **原始文件名 / 类型** | `Sales Agreement CXVT_EP 28 DEC.2026.vbs` / `vbs`（`327,065` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `LxBaseRAT-VBS` |
| **首次捕获日期 / 情报标签** | `2026-12-03` / `LxBaseRAT, vbs` |
| **本地解包实样路径** | [649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/649f6208250f218d/649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\649f6208250f218d\649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0.vbs`) |
| **本地原始加密归档路径** | [649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-12-03 实时捕获的 **全库首例 `LxBaseRAT` 商贸销售协议诱饵 `Sales Agreement CXVT_EP 28 DEC.2.vbs`**。样本刻意摒弃乱码变量名，改用大批逼真的企业软件配置变量名（`FastIndex5969 = "emea-7661"`、`SecondaryCatalog7252`、`FinalConfig6479`、`LocalReport1030`、`FullSession2958`）填充前半段逻辑，尾部则以单引号注释夹带高熵符号编码载荷，掩护 `wscript.exe` 内存解码部署 `LxBaseRAT`。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`vbs` / `327,065` 字节
- 合成企业配置词表反特征检测：成片出现 `FastIndex`/`SecondaryCatalog`/`FullSession`/`InnerQueue` + 4 位数字后缀的拟态企业代码变量，配合尾部高熵加密注释块。

## 4. 真实诱导与攻击链还原

以年底 B2B 销售协议 `Sales Agreement` 附件诱骗商务人员双击 `.vbs` -> `wscript.exe` 绕过企业词表混淆段解码尾部载荷 -> 植入 `LxBaseRAT` 实施远控与凭据窃取。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.vbs` 内大规模无引用企业词表声明 + 尾部高熵特殊符号注释块静态标黑；`HSDR` 拦截 `wscript.exe` 派生 PowerShell 或注入远控进程。
