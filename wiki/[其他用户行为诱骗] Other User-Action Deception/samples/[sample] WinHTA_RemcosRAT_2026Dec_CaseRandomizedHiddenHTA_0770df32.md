---
title: "[sample] WinHTA_RemcosRAT_2026Dec_CaseRandomizedHiddenHTA_0770df32（2026-12-05 RemcosRAT 492KB大小写随机混淆隐身HTA实样：<Hta:APplicaTiON ShOWinTaSkbaR="NO">绕过大小写敏感规则）"
category: 高危权限诱导
platform: Windows
family: RemcosRAT
sha256: 0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170
archive_sha256: 7aa2d04e9fbd959709b21b02e6db2cd4ca14ac9ae00e86e76dc873df5eef1225
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\0770df32caaebb9d\\0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.hta"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_mshta_execution", "hidden_window_hta_loader", "obfuscated_js_payload"]
coercion_mechanisms: ["hidden_window_no_visible_prompt"]
evasion_techniques: ["case_randomized_hta_tags", "display_none_hidden_window", "492kb_encoded_payload"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WinHTA_RemcosRAT_2026Dec_CaseRandomizedHiddenHTA_0770df32（2026-12-05 RemcosRAT 492KB大小写随机混淆隐身HTA实样：<Hta:APplicaTiON ShOWinTaSkbaR="NO">绕过大小写敏感规则）

> **一句话画像**：**2026-12-05** 捕获的 **492.0 KB 大小写随机混淆 `RemcosRAT` HTA 实样**（`0770df32caae`，同期姐妹变体 `givingmebest.hta` `b58a364b` 475 KB 高度同源）：利用 HTML/HTA 解析器不区分大小写的特性将隐身标签彻底随机化为 **`<Hta:APplicaTiON ShOWinTaSkbaR="NO" bORDer="None" cAptioN="no" sCrOlL="nO" iD="MThx" />`**，专用于绕过区分大小写的低级 YARA/网关规则并在无任务栏隐身窗内展开 492 KB 混淆脚本释放远控。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/HTA` / `RemcosRAT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `0770df32caaebb9d.hta` / `2026-12-05` / `491,968` 字节 |
| 文件形态 / 静态特征命中 | `hta` / `hta_hidden_window, script_obfuscation, doc_or_finance_lure` |
| 本地解包实体路径 | [0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.hta](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0770df32caaebb9d/0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.hta) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0770df32caaebb9d\0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.hta`) |
| 本地加密归档包（密码 `infected`） | [0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.zip`) |
| 挂载主事件档案 | [[[事件] Remcos RAT 假发票tar.lz与DBatLoader绕过UAC关闭Defender远控案]] |

## 2. 实际攻击手法与静态逆向实证

- **同日双变体（`0770df32` vs `Cleanest.hta` `738c0c31`）精准对照**：证明 2026-12 `RemcosRAT` 同时活跃着“7.6 KB 规范大写 `System Uptime` 隐身 HTA”与“492 KB 大小写随机化混淆 HTA”两套生成器。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_mshta_application_execution, windows_rat_deployment`
  - 诱导/胁迫机制：`b2b_invoice_or_doc_hta_attachment_lure`
  - 规避与对抗特征：`case_randomized_hta_application_tag_shOwiNTaSkbAr, 492kb_obfuscated_jscript_hta_payload`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对 HTA 标签强制执行大小写无关正则匹配，直接命中 `border=none + caption=no + showintaskbar=no` 隐身三联属性 + 492 KB 强混淆脚本。
  - **HSDR（高敏行为识别）**：拦截 `mshta.exe` 无窗运行并落地/注入 `RemcosRAT`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — HTA 头部的 <Hta:APlicaTiON> 隐身属性、大小写随机化标签、html,body{display:none} 样式与 resizeTo/moveTo 均为明文可检字符串，SG 静态规则有明确命中面，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0770df32caaebb9d/0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.hta)

**实证复核摘要**：该 491,968 字节 HTA 经字节核验为大小写随机化的 <Hta:APlicaTiON> 隐身加载器：ShowInTaskbar="NO"、Border="None"、Caption="no"、Scroll="no" 全开，并以 html,body{display:none} 与 resizeTo(0,0)/负坐标 moveTo 实现 mshta 宿主完全无窗口化；脚本主体为约 492KB 高熵编码载荷，静态层面无任何家族字符串、C2 或 URL 可证，原报告 RemcosRAT 归属与远控释放行为处于“仅结构可验、载荷不可读”的边界。样本中不存在假密码弹窗、网页登录框或银行覆盖层，本质为无 UI 欺骗的静默 RAT 加载/投递器，其“权限诱导”归类缺乏字节支撑。

**本地磁盘实测证据锚点**：
- 实测 491,968 字节 HTA（SHA-256 与落盘一致），text_head 含 <Hta:APlicaTiON ShOWinTaSkbaR="NO" bORDer="None" cAptioN="no" sCrOlL="nO" iD="MThx" />，大小写随机化隐身属性与报告一致。
- 同一脚本段执行 window[.]resizeTo((6129-6129),(-1550+1550)) 与 window[.]moveTo((-35768+3768),(-30428-1572))，并以 <sTyle>html,body{display:none}</sTyle> 将界面完全隐藏。
- text_tail 为高熵不可读乱码字节，urls 数组为空、has_pwd_input=false，未发现任何明文域名/URL 或密码输入框。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 判定家族为 RemcosRAT 并称在隐身窗内释放远控，但 ground_truth 仅提供大小写随机化 HTA 结构与高熵乱码尾部，无任何 Remcos 家族字符串、C2 或 URL 可佐证，家族归属与远控行为不可验证。
- 原 MD 引用的 'doc_or_finance_lure' 与 b2b 发票诱饵静态特征在实测字节中无对应文本（body 被 display:none 隐藏、urls 为空），诱饵机制系沿用父事件叙事而非本样本字节事实。
<!-- CLAUDE_AUDIT_END -->
