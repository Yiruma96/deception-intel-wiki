---
type: sample-analysis
title: "Windows 2026-12 AgentTesla 冒充马士基海运提单 Maersk BL-37289758.vbs（350 KB 伪造企业报告变量 FinalReport/DefaultPreview 稀释混淆实样）"
track: "密码框诱导"
platform: "Windows"
family: "AgentTesla-MaerskBL-VBS"
sha256: "0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4"
sample_date: "2026-12-04"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0ca1ec7b51855dd9/0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.vbs"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-WSH-VBScript-Dropper", "Windows-Credential-Stealer"]
coercion_mechanisms: ["maersk-hapaglloyd-shipping-bill-of-lading-lure"]
evasion_techniques: ["synthetic-enterprise-report-variable-camouflage", "350kb-vbs-dead-const-dilution"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-12 AgentTesla 冒充马士基海运提单 Maersk BL-37289758.vbs（350 KB 伪造企业报告变量 FinalReport/DefaultPreview 稀释混淆实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`AgentTesla-MaerskBL-VBS` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4` |
| **归档 SHA-256（MalwareBazaar）** | `0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4` |
| **原始样本名 / 格式 / 体积** | `Maersk BL-37289758-HLCUSEL2609BDGY5-PDF.vbs` / `vbs` / `349,800` bytes |
| **捕获时间 / 家族标签** | `2026-12-04` / `AgentTesla` |
| **本地解压样本路径（永久留存）** | [0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0ca1ec7b51855dd9/0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.vbs) |
| **本地原始加密归档（永久留存）** | [0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-04 实时捕获的针对国际海运货代与外贸单证员的 **`AgentTesla` 伪马士基/赫伯罗特提单诱饵 `Maersk BL-37289758-HLCUSEL2609BD.vbs`**（349.8 KB）。样本采用 2026 年流行的“伪企业报表语义变量混淆”，全篇以看似正常的商业软件常量命名（`FinalReport1349 = "emea-4291"`、`Const DefaultPreview8340 = 31`、`Const FlatNode1206 = 50221`）藏匿真正载荷解码逻辑，避开随机乱码变量启发式规则，诱骗单证员双击后静默植入 `AgentTesla` 窃取企业邮箱以发起后续 BEC 账款诈骗。

### 实测字节级取证证据
- 海运提单编号诱饵 + 伪企业语义变量实证：`Maersk BL-37289758-HLCUSEL2609BD`、`Dim FinalReport1349 : FinalReport1349 = 'emea-4291'`、`Const DefaultPreview8340 = 31`（349,800 字节）。

## 3. 端到端诱骗与执行链条

以真实格式海运提单号投递 `.vbs` -> `wscript.exe` 跳过海量伪企业常量解码启动隐藏 PowerShell -> 注入 `AgentTesla` 窃取外贸邮箱与浏览器登录凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对海运提单命名 `.vbs` 含数百条未使用伪业务常量 + 动态执行调用 100% 静态判黑；`HSDR` 阻断 `wscript.exe` 派生 PowerShell 或注入 .NET 进程读取邮箱/浏览器凭据。
