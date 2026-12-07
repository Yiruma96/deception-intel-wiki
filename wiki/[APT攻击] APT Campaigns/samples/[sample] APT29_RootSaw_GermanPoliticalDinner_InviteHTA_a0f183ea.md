---
title: "俄 SVR APT29 RootSaw 德国政党晚宴定向鱼叉 invite.hta（德语晚宴着装要求诱饵 + 混淆解包实样）"
type: sample_analysis
track: APT攻击
platform: Windows
family: "APT29 (RootSaw / WINELOADER)"
sha256: a0f183ea54cb25dd8bdba586935a258f0ecd3cba0d94657985bb1ea02af8d42c
first_seen: "2024-03-22"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT29 Cozy Bear假冒外交品酒会与政党晚宴PDF诱饵投放WINELOADER后门.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a0f183ea54cb25dd\\a0f183ea54cb25dd8bdba586935a258f0ecd3cba0d94657985bb1ea02af8d42c.hta"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a0f183ea54cb25dd8bdba586935a258f0ecd3cba0d94657985bb1ea02af8d42c.zip"
attack_surface: ["Windows-HTA-spearphishing", "obfuscated-JS-tar-loader"]
coercion_mechanisms: ["german-cdu-dinner-invitation-lure", "business-smart-dress-code-plausibility"]
evasion_techniques: ["hex-escaped-string-array", "ie11-hta-obfuscation", "sql-named-staging-path"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT29 Cozy Bear假冒外交品酒会与政党晚宴PDF诱饵投放WINELOADER后门.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# 俄 SVR APT29 RootSaw 德国政党晚宴定向鱼叉 invite.hta（德语晚宴着装要求诱饵 + 混淆解包实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `a0f183ea54cb25dd8bdba586935a258f0ecd3cba0d94657985bb1ea02af8d42c` |
| **原始交付文件名 / 归档** | `invite.hta` |
| **归属家族 / 赛道** | `APT29 (RootSaw / WINELOADER)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2024-03-22`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `36,642` 字节 |
| **本地落盘路径（永久留存）** | [a0f183ea54cb25dd8bdba586935a258f0ecd3cba0d94657985bb1ea02af8d42c.hta](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a0f183ea54cb25dd/a0f183ea54cb25dd8bdba586935a258f0ecd3cba0d94657985bb1ea02af8d42c.hta) |
| **本地归档路径** | [a0f183ea54cb25dd8bdba586935a258f0ecd3cba0d94657985bb1ea02af8d42c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a0f183ea54cb25dd8bdba586935a258f0ecd3cba0d94657985bb1ea02af8d42c.zip) |
| **父级事件档案** | [[[APT] APT29 Cozy Bear假冒外交品酒会与政党晚宴PDF诱饵投放WINELOADER后门]] |

## 2. 核心发现摘要

2024-03-22 捕获的 **`APT29` `RootSaw`** 针对德国政党（CDU）高层的著名晚宴定向攻击实样 **`invite.hta`**（36.6 KB，`<HTA:APPLICATION ID="INVITE" APPLICATIONNAME="Data">`）。正文以考究德语展示晚宴时间与着装要求（**`Veranstaltungstermin: Freitag, 1. März, 18:30 Uhr | Kleiderordnung: Business-Smart`**），头部混淆字符串数组实测直接解码出 `\x20\x2d\x64\x65`（` -de`）、`\x5c\x53\x71\x6c`（`\Sql` 伪装目录）与 `\x2d\x78\x66\x20`（`-xf ` 即原生 `tar -xf` 解压指令！），精准还原 `RootSaw` 解包部署 `WINELOADER` 的底层细节。

## 3. 逆向与静态结构实证

- 德语政党晚宴原样证据：尾部 HTML 保留完整德语通知 `Veranstaltungstermin: Freitag, 1. März, 18:30 Uhr` 与 `Kleiderordnung: Business-Smart`，直接对应曼迪昂特披露的 APT29 冒充德国基民盟（CDU）晚宴行动。
- 十六进制转义命令行还原：头部 `_0x166b8d` 数组中 `'\x20\x2d\x64\x65'`、` '\x5c\x53\x71\x6c'`、` '\x2d\x78\x66\x20'` 清晰暴露其以 `tar -xf` 向 `\Sql*` 伪装目录解包二阶段载荷。

## 4. 完整诱导与攻击链还原

向德国政界人士投递假晚宴邀请 `invite.hta` -> `mshta.exe` 渲染德语晚宴时间与商务休闲着装提示 -> 后台借 `RootSaw` 脚本调用 `ActiveXObject`/`XMLHTTP` 与 `tar -xf` 在 `\Sql*` 路径部署 `WINELOADER`。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-HTA-RootSaw-Loader`, `APT-PoliticalParty-SpearPhishing`
- **诱导心理机制**：`german-cdu-political-dinner-invitation-lure`
- **对抗逃逸特征**：`hex-escaped-tar-xf-sql-path-strings`, `ie11-hta-rootsaw-obfuscation`, `german-event-html-decoy`
- **分层落地判定**：`SG` 针对 `.hta` 含 `IE=11` + 十六进制转义 `-xf` + `ActiveXObject`/`XMLHTTP` 建立 APT29 RootSaw 专属规则；`HSDR` 阻断 `mshta.exe` 派生 `tar.exe` 或向用户目录写出伪装 `Sql*` 载荷。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为可读明文 HTA，具备稳定静态锚点（`<!DOCTYP` 魔数、`<HTA:APPLICATION>` 标签、十六进制转义字符串数组与德语诱饵文本），故 SG 静态层可诚实纳入；但解包后的二阶段载荷本体不在 SG 可解边界内。
- **落盘二进制精确校验**：`SHA-256 = a0f183ea54cb25dd8bdba586935a258f0ecd3cba0d94657985bb1ea02af8d42c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a0f183ea54cb25dd/a0f183ea54cb25dd8bdba586935a258f0ecd3cba0d94657985bb1ea02af8d42c.hta)

**实证复核摘要**：该样本为 36,642 字节的明文 HTA，头部为十六进制转义的 JavaScript 字符串数组，字节级可解出 `tar `、`-xf `、`\Sql`、` C:\` 等关键片段，显示其意图借原生 tar 向伪装目录解包二阶段载荷。尾部保留完整德语政党晚宴邀请 HTML（时间与 Business-Smart 着装要求），构成针对德语区政界人士的定向鱼叉诱饵。ground_truth 未提供任何明文 URL、密码输入框或二阶段载荷字节，因此 `WINELOADER` 家族归属与 `ActiveXObject`/`XMLHTTP` 调用只能作为父级事件情报推断，不能视为本样本的实测结论。静态可解层限于明文 HTA、可读脚本字符串与页面文本；解包后载荷的真实行为须交由主机侧行为层验证。

**本地磁盘实测证据锚点**：
- 实测文件以 `<!DOCTYP` 开头（魔数 `3c21444f43545950`），内嵌 `<HTA:APPLICATION ID="INVITE" APPLICATIONNAME="Data">`，大小 36,642 字节且实际 SHA-256 与文件名一致。
- 头部 `_0x166b8d` 十六进制转义数组实测可解出 `tar `（`\x74\x61\x72\x20`）、`-xf `（`\x2d\x78\x66\x20`）、`\Sql`（`\x5c\x53\x71\x6c`）、` C:\`（`\x20\x43\x3a\x5c`）及 `Run`、`File` 片段，与借原生 tar 向伪装目录解包载荷的意图一致。
- 尾部为完整德语晚宴诱饵 HTML，实测含 `Veranstaltungstermin: Freitag, 1[.] März, 18:30 Uhr` 与 `Kleiderordnung: Business-Smart`；`urls` 为空数组、`has_pwd_input` 为 false，未检出明文外联与密码输入框。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将 `ActiveXObject`/`XMLHTTP` 调用、`WINELOADER` 二阶段落地与 `mshta.exe` 执行链表述为实测事实，但 ground_truth 仅含脚本头尾片段（`urls` 为空数组、无二阶段载荷字节），这些应降级为父级事件情报推断而非本样本字节证据。
- 家族归属 `APT29 (RootSaw / WINELOADER)` 与首次捕获日期 `2024-03-22` 来自外部事件关联，样本自身字节仅能证实“混淆 HTA + 德语晚宴诱饵”，无法自证家族与时间线。
<!-- CLAUDE_AUDIT_END -->
