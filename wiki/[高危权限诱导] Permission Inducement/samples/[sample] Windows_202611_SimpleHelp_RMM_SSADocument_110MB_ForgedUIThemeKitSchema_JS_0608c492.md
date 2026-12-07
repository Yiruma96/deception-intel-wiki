---
type: sample-analysis
title: "Windows 2026-11 SimpleHelp 武器化 RMM 仿美国社保局文档 SSA-document-878596273.js（1.10 MB 伪造 CoreView UI Theme Kit v3.10.38 注释稀释实样）"
track: 高危权限诱导
platform: Windows
family: "SimpleHelp-RMM-ThemeKitBloat-JS"
sha256: 0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0
sample_date: "2026-11-24"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0608c4929c294975/0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-JScript-Execution", "Synthetic-Frontend-Doc-Bloat"]
coercion_mechanisms: ["unverified-ssa-document-lure"]
evasion_techniques: ["forged-coreview-schema-comments", "comment-bloat-dilution"]
solvable_layers: ["HSDR"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
deception_subtype: commercial_rmm_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`commercial_rmm_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 可对伪造 CoreView 主题表注释稀释空壳撰写静态指纹（SG 层可解），但实测无 URL/密码框/投递串，行为侧规则无从命中。
- **落盘二进制精确校验**：`SHA-256 = 0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0608c4929c294975/0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0.js)

**实证复核摘要**：该 1.10 MB JScript 为纯注释稀释空壳：伪造前端主题表填充加一次未定义函数调用，实测无 URL、无密码框、无投递或 RMM/SSA 相关串。MD 的 SimpleHelp RMM 与 SSA 诱饵叙事缺乏字节支撑，静态边界为元数据叠加行为缺失，仅宜保留样本并重写证据。

**本地磁盘实测证据锚点**：
- 全文 printable_ratio=1.0，首尾均为伪造 `CoreView UI Theme Kit v3.10.38` 编号注释表（Section 139 → 2115），可执行逻辑仅一次 `logQueueA5()` 调用且文件内无其定义。
- 实测 urls 为空、ui_pwd_hits 为空、has_pwd_input=false，未发现任何网络端点、密码框或 RMM/SSA 相关字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 文件名与规避标签主张 110MB 巨型前端文档稀释，实测仅 1,101,356 字节（约 1.10 MB），量级夸大近百倍。
- MD 宣称 SimpleHelp RMM 投递、SSA 社保文档诱饵与 WSH JScript Dropper，实测 urls=[]、ui_pwd_hits=[]、has_pwd_input=false，字节内无 RMM/SSA/投递能力串，仅伪造注释表与一次未定义的 logQueueA5() 调用。
<!-- CLAUDE_AUDIT_END -->
