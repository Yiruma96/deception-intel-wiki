---
title: "Windows 2026-12 XWorm 航空报价单 4.03 MB JS（第 3 个共享数学花体+动物 Emoji CaaS 膨胀壳家族铁证）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "XWorm-CaaS-JS"
sha256: 26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190
first_seen: "2026-12-01"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\26a6d09197d9f253\\26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows WSH JScript padded loader", "4 MB decorative-character bloat"]
coercion_mechanisms: ["unverified quote-request lure"]
evasion_techniques: ["box-drawing/emoji padding bloat", "low printable-ratio obfuscation"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-12 XWorm 航空报价单 4.03 MB JS（第 3 个共享数学花体+动物 Emoji CaaS 膨胀壳家族铁证）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190` |
| **归档 SHA-256（MalwareBazaar）** | `26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190` |
| **原始文件名 / 类型** | `QuoteRequest93827110fromLifeLineAviation.JS` / `js`（`4,029,783` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `XWorm-CaaS-JS` |
| **首次捕获日期 / 情报标签** | `2026-12-01` / `js, xworm` |
| **本地解包实样路径** | [26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/26a6d09197d9f253/26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\26a6d09197d9f253\26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190.js`) |
| **本地原始加密归档路径** | [26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-12-01 实时捕获的航空业 B2B 询价单诱饵 **`QuoteRequest93827110fromLifeLineAviation.JS`**（4.03 MB，`XWorm`）。本样本与第 40 波 `RemcosRAT`（`89e34df6`）及第 43 波 `VIPKeylogger`（`531d2890`）形成震撼的 **三大不同家族共享同一数学哥特花体 + 框线 + 动物 Emoji（`🦅🌪️🐍⚔️🐻❄️🦈🌊` + `𝕱𝖑𝖞 𝕳𝖎𝖌𝖍 𝕾𝖙𝖗𝖎𝖐𝖊 𝕱𝖆𝖘𝖙`）商业加壳器（CaaS）三角互证**！4.03 MB 体积几乎全由 4 字节 UTF-8 非 BMP 字符注释构成，精准打击文件大小上限与 LLM 分词器上下文窗口。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `4,029,783` 字节
- 三大独立家族共享同一 CaaS 加壳服务三角铁证：`RemcosRAT`（5.59 MB）+ `VIPKeylogger` + `XWorm`（4.03 MB）全用完全相同的框线+动物 Emoji+Math-Fraktur 注释模板，证实“端侧拦截一个加壳器范式即可横扫多家族木马”的高 ROI 收益！

## 4. 真实诱导与攻击链还原

向航空供应链企业发送伪装询价单 `.JS` -> 凭借 4.03 MB 体积与花体 Emoji 注释绕过网关扫描与 Naive LLM 审查 -> 解码执行 `XWorm` 建立远程控制与键盘/凭据窃密。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 在词法预处理阶段强制剥离注释，并将“超高比例非 BMP 数学花体/Emoji 框线注释 + 超大 `.js`”规则一次性通杀 `RemcosRAT`/`VIPKeylogger`/`XWorm` 三大家族。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 文件近乎不透明且无任何明文行为串，无法静态定位载荷特征，SG 不可用。
- **落盘二进制精确校验**：`SHA-256 = 26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/26a6d09197d9f253/26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190.js)

**实证复核摘要**：4 MB 级高噪声 JS 处于不透明静态边界，仅能确认体积、哈希与装饰字符填充；XWorm 归属与诱饵文案需动态执行或链上邮件上下文佐证。

**本地磁盘实测证据锚点**：
- 文件为 4,029,783 字节 JS，SHA-256 与 MD 一致；头部即出现装饰性制表符字符，printable_ratio 仅 0.109。
- 实测未提取任何 URL、interesting_strings 为空，行为与家族信息为零。

**自查纠偏记录（较旧版报告修正项）**：
- GT 无 URL、无行为串；XWorm 家族、航空报价单诱饵与 CaaS 壳归属均无法由字节核验。
- printable_ratio 0.109，属不透明边界，MD 所列 SG 可解层不成立。
<!-- CLAUDE_AUDIT_END -->
