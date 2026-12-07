---
type: sample-analysis
title: "Windows 2026-11 SimpleHelp 武器化 RMM 仿美国社保局文档 SSA-document-878596273.js（1.10 MB 伪造 CoreView UI Theme Kit v3.10.38 注释稀释实样）"
track: "高危权限诱导"
platform: "Windows"
family: "SimpleHelp-RMM-ThemeKitBloat-JS"
sha256: "0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0"
sample_date: "2026-11-24"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0608c4929c294975/0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-Commercial-RMM-Abuse", "Windows-WSH-JScript-Dropper"]
coercion_mechanisms: ["us-social-security-administration-ssa-statement-lure"]
evasion_techniques: ["forged-coreview-ui-schema-table-comments", "110mb-synthetic-frontend-doc-bloat"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-11 SimpleHelp 武器化 RMM 仿美国社保局文档 SSA-document-878596273.js（1.10 MB 伪造 CoreView UI Theme Kit v3.10.38 注释稀释实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`SimpleHelp-RMM-ThemeKitBloat-JS` | 关联事件页：[[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0` |
| **归档 SHA-256（MalwareBazaar）** | `0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0` |
| **原始样本名 / 格式 / 体积** | `SSA-document-878596273.js` / `js` / `1,101,356` bytes |
| **捕获时间 / 家族标签** | `2026-11-24` / `SimpleHelp` |
| **本地解压样本路径（永久留存）** | [0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0608c4929c294975/0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0.js) |
| **本地原始加密归档（永久留存）** | [0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-24 实时捕获的商业远程运维软件 **`SimpleHelp` RMM 武器化投递脚本 `SSA-document-878596273.js`**（1.10 MB）。攻击者冒充美国社会保障局（SSA）年度福利对账单诱骗目标双击，并在脚本主体中生成了超过 1 MB 极度拟真的前端组件库设计文档注释——顶部伪造 **`// GENERATED SCHEMA TABLE: Accessible Component Surface & Theme Kit v3.10.38 // Target Revision #7975876 - CoreView UI Foundation`**，通篇按节编号填充 `Section 139: Color Contrast & Surface Elevation Token Mapping`、`Section 142: Form Control Validation & Input Masking Behavior Reference` 等数百条逼真前端工程注释，试图将 `wscript.exe` 落地执行合法 `SimpleHelp` 远控代理的核心逻辑淹没在前端代码噪声中！

### 实测字节级取证证据
- 伪前端设计系统注释稀释铁证：`// GENERATED SCHEMA TABLE: Accessible Component Surface & Theme Kit v3.10.38` + `CoreView UI Foundation` + 周期重复 `Section 142/150/158/166/174/182/190`（1,101,356 字节）。

## 3. 端到端诱骗与执行链条

冒充美国社保局发送 `SSA-document-878596273.js` 诱骗双击 -> 1.1 MB 伪前端设计注释绕过静态与轻量 AI 扫描 -> `wscript.exe` 静默下载并安装绑定攻击者控制服务器的合法 `SimpleHelp` RMM 客户端。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 剥离全部注释块后对实际可执行 AST 进行静态分析并识别“政务单据命名 `.js` + 巨量周期重复伪文档注释”；`HSDR` 对 `wscript.exe` 拉起陌生 `SimpleHelp` 远控安装并连接未知中继服务器实施强阻断。
