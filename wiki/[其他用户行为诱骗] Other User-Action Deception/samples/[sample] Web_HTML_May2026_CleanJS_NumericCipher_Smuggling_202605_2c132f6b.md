---
title: "Web 2026-05 Berlin_Template_Daily_40.html（195KB 类工程命名数值解码数组 HTML Smuggling 工业化集群代表实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Web
family: "CleanJS-Numeric-HTMLSmuggling"
sha256: 2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e
first_seen: "2026-05-27"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2c132f6be7d33439\\2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e.zip"
attack_surface: ["web-html-smuggling", "obfuscated-js-numeric-decoder"]
coercion_mechanisms: ["silent-execution", "no-social-engineering-surface"]
evasion_techniques: ["per-sample-numeric-xor-string-cipher", "zero-plaintext-dom-no-body", "dynamic-window-property-injection"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Web 2026-05 Berlin_Template_Daily_40.html（195KB 类工程命名数值解码数组 HTML Smuggling 工业化集群代表实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e` |
| **原始交付文件名 / 归档** | `Berlin_Template_Daily_40.html` |
| **归属家族 / 赛道** | `CleanJS-Numeric-HTMLSmuggling` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2026-05-27`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `195,118` 字节 |
| **本地落盘路径（永久留存）** | [2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2c132f6be7d33439/2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e.html) |
| **本地归档路径** | [2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e.zip) |
| **父级事件档案** | [[[事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马]] |

## 2. 核心发现摘要

2026-05-27 捕获的 195 KB 高级 HTML Smuggling 样本 `Berlin_Template_Daily_40.html`（2026 年 5 月 MalwareBazaar 大规模工业化投递集群的典型代表——同批发现逾十种如 `Office_Data_Primary_219.html`、`Finance_Quantum_Archive_588.html` 等动态文件名变种）。整个文件**零可见 HTML 文本节点、零明文 URL**，全部逻辑用类似正常前端工程代码的可读英文标识符（`onUserExternal`、`bindChannelPending`、`decodeServiceUser`、`connectionBackup`）重写，并通过每样本随机漂移的逗号分隔数字偏移数组（如 `window[bindState("628,634,634,634,633,625")]`）在运行时还原全局属性与钓鱼/载荷页面。

## 3. 逆向与静态结构实证

- 反熵值/反混淆器命名伪装：刻意摒弃传统 `_0x4a2f` 十六进制乱码变量名，改用符合 TypeScript/前端规范的语义化驼峰标识符（`onUserExternal`、`bindChannelPending`、`streamRemote`、`onChannelCached`），大幅降低熵值与传统 JS 混淆分类器得分。
- 逐样本动态偏移密码表：对比同集群 `61a30c95`（偏移基数 `198/119`，解码码点 `96..119`）与本样本 `2c132f6b`（偏移基数 `235/120`，解码码点 `583..665`），可见生成器为每个样本重新随机化变量词表、常量偏移与逗号整数表，彻底免疫基于静态哈希与固定字节串的查杀。
- 纯空壳 DOM 动态渲染：`<head>` 内唯一 `<script>` 执行后才向 `window` 挂载属性并动态重写页面，静态扫描看不到任何 `<form>` 或 `<input type="password">`。

## 4. 完整诱导与攻击链还原

以办公模板/财务汇总命名发送 195 KB 空壳 `.html` -> 浏览器执行类工程风格解码函数还原隐藏 DOM 与二阶段钓鱼表单或 Smuggling 载荷 -> 绕过静态邮件网关在终端本地完成渲染。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-HTML-Smuggling`, `Web-Obfuscated-DOM-Injector`
- **诱导心理机制**：`corporate-template-document-lure`
- **对抗逃逸特征**：`llm-engineering-identifier-camouflage`, `per-sample-numeric-offset-string-cipher`, `zero-plaintext-dom-body`, `polymorphic-daily-filename-factory`
- **分层落地判定**：`SG` 针对“>100 KB 单 `<script>` 零 `<body>` 内容 + 高密度逗号整数字符串解码 `window[fn("...")]`”模式设立结构化异常特征（不受变量名语义化影响）；`page-tagger` 在端侧浏览器执行解码并挂载真实 DOM 后直接捕捉还原出的登录表单或 Blob 下载；`3B-Agent` 实现对 2026 新型 LLM 风格 JS 混淆的完整兜底。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 全文行为字符串均以逐样本数值异或加偏移方式封装，无任何明文 DOM 与可读行为串，静态门控层缺少可判定的明文字节靶点，故剔除 SG 静态层，仅保留行为侧可观测的 HSDR 与 3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = 2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2c132f6be7d33439/2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e.html)

**实证复核摘要**：该样本为 195KB 纯文本 HTML，首尾可见结构证实其仅在 `<head>` 内放置一段以 XOR/位移数值表还原字符串的混淆脚本，并通过 `window[...]` 动态赋值注入属性，全文不含 `<body>`、不含明文 URL，亦无密码输入框，属零界面的 HTML Smuggling 式静默投放器。原 MD 将其归于 LokiBot 凭据窃密并声称“企业模板文档诱饵”，均无法在 ground_truth 的字节事实中得到验证；目录 [密码框诱导] 与实测零 UI 形态不符，应改判为静默窃密投放子轨。由于全部行为字符串以逐样本数值密码封装，且本次仅取得首尾片段，解码后的投放地址与载荷类型仍属静态未知，故不应声称 SG 静态层已可解决。

**本地磁盘实测证据锚点**：
- 落盘文件实测 195,118 字节，SHA-256 `2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e` 与文件名一致，magic 为 `3c68746d6c3e0d0a`（`<html>\r\n`），确认为纯文本 HTML。
- 文件头部即为 `<script>` 内的 `bindState` 数值解码函数，使用 `^`、`<< 5`、`& 2047` 等 XOR/位移组合还原逗号分隔数字串（如 `"623,638,626,625,633,631,625"`），属逐样本数值字符串加密。
- 文件以 `window[bindState("...")] = ...` 形式批量动态赋值收尾，且全文无 `<body>` 标签、`urls` 数组为空、`has_pwd_input` 为 false，无任何明文 URL 或密码输入框。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称原始文件名 `Berlin_Template_Daily_40.html`，但 ground_truth 落盘文件名为哈希命名（`2c132f6b...1494e.html`），原始交付名无法在本地字节层面核验。
- 原 MD 以父级事件绑定 “LokiBot 凭据窃密”，但 ground_truth 中 `urls` 为空、`has_pwd_input` 为 false、无任何明文家族串，父级归属与窃密目标均不可验证（命中 E8 父级字段缺失/不可核验）。
- 原 MD 的 `coercion_mechanisms: corporate-template-document-lure` 无字节依据：实测文件无 `<body>`、无任何可见文档内容，用户打开仅见空白页。
- 原 MD 将 SG 列入 `solvable_layers`，但载荷字符串全部数值加密、零明文 DOM，静态层可解决性属过度声称（命中 E7 SG-OVERCLAIM-ENCRYPTED-OR-PACKED）。
- 目录分类 [密码框诱导] 与实测不符：无假密码弹窗、无网页登录框、无银行覆盖层，仅有 head 内一段混淆脚本。
- `HTML Smuggling` 的具体投放机制（如 atob/Blob/createObjectURL 下载）在 ground_truth 首尾片段中未能直接观察到，只能确认数值解码与 window 属性赋值。
<!-- CLAUDE_AUDIT_END -->
