---
title: "APT 2023-09 拉美 TA558（首次入库组织）473 KB UTF-16LE 葡语变量混淆加载器 ta558.js（投放 QuasarRAT 实样）"
type: sample-analysis
track: APT攻击
platform: Windows
family: "TA558-LATAM-JS"
sha256: bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630
first_seen: "2023-09-25"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\bb543077d79873ae\\bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案.md"
attack_surface: ["Windows WSH/JScript loader", "hospitality-targeted espionage"]
coercion_mechanisms: ["attachment double-click execution"]
evasion_techniques: ["UTF-16LE wide-char script encoding", "large 473KB string-table obfuscation"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# APT 2023-09 拉美 TA558（首次入库组织）473 KB UTF-16LE 葡语变量混淆加载器 ta558.js（投放 QuasarRAT 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630` |
| **归档 SHA-256（MalwareBazaar）** | `bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630` |
| **原始文件名 / 类型** | `ta558.js` / `js`（`473,646` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `TA558-LATAM-JS` |
| **首次捕获日期 / 情报标签** | `2023-09-25` / `js, QuasarRAT, TA558` |
| **本地解包实样路径** | [bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/bb543077d79873ae/bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bb543077d79873ae\bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630.js`) |
| **本地原始加密归档路径** | [bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630.zip`) |
| **挂载父页面** | [[[APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案]] |

## 2. 实样深度逆向摘要

2023-09-25 捕获的 **全库首例专注攻击拉美酒店、旅游与政企目标的 `TA558` 威胁组织实样 `ta558.js`**（473,646 字节，部署 `QuasarRAT`）。该脚本特意采用 **UTF-16LE 宽字符编码** 规避只扫描 ASCII 字节流的传统规则引擎，并使用极具巴西葡萄牙语地域特征的俚语拼接标识符（`merdacarneirovolei`、`merdavacabarquete`）调用 `new Date().toLocaleString(...)` 包裹长达 473 KB 的加密载荷串，在内存中释放并加载 `QuasarRAT` 窃取酒店预订系统支付卡与企业凭据。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `473,646` 字节
- **文件头魔数**：`0xfffe2000`
- UTF-16LE 宽字符 + 巴西葡语地域变量铁证：473 KB 全宽字符脚本，以 `new Date().toLocaleString('pHTGnIbGGH...')` 藏匿巨型解码串，与 `TA558` 长期主攻巴西及拉美酒店业高度吻合。

## 4. 真实诱导与攻击链还原

以酒店预订/团购询价邮件附件投递 `.js` -> 借 UTF-16LE 宽字符编码绕过部分 ASCII 规则引擎 -> `wscript.exe` 解码 473 KB 载荷植入 `QuasarRAT` 窃取住客信用卡与后台账号。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 对脚本预处理强制统一 UTF-8/UTF-16 编码归一化后静态命中超大单行混淆载荷；`HSDR` 阻断 `wscript.exe` 注入或落地远控二进制。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 脚本以 UTF-16LE 存储且静态未提取到任何明文诱导串，SG 文本门控缺乏可判定输入。
- **落盘二进制精确校验**：`SHA-256 = bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bb543077d79873ae/bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630.js)

**实证复核摘要**：473 KB 级 UTF-16LE JScript 加载器形态样本，编码特征与宽字符混淆一致，但静态提取未取得 URL 或家族标识，只能按元数据+行为边界定性，MD 的 QuasarRAT 投放链需在解码/动态层补充佐证。

**本地磁盘实测证据锚点**：
- magic_hex=FFFE… 证实 UTF-16LE（BOM）宽字符脚本，size=473,646 字节
- printable_ratio=0.487 与全 ASCII 宽字符编码倍率吻合，urls 与 interesting_strings 均为空，未获明文载荷证据

**自查纠偏记录（较旧版报告修正项）**：
- MD 称该脚本投放 QuasarRAT 并含葡语变量混淆，但 ground_truth 的 urls=[]、interesting_strings=[]，投放链无字节级 C2/家族线索
<!-- CLAUDE_AUDIT_END -->
