---
title: "Windows 2023-04 QakBot 2.96 MB OneNote 陷阱 Neque.one（塞入《卡尔文与霍布斯》漫画维基百科文本稀释内嵌 VBS+PE 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "QakBot-OneNote-WikiPadding"
sha256: c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9
first_seen: "2023-04-24"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c1a4c4ed2d090893\\c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.one"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["OneNote container delivery", "embedded MSI payload"]
coercion_mechanisms: ["embedded-attachment-open-trap"]
evasion_techniques: ["size-inflation padding (content unverified)", "container-embedded payload"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2023-04 QakBot 2.96 MB OneNote 陷阱 Neque.one（塞入《卡尔文与霍布斯》漫画维基百科文本稀释内嵌 VBS+PE 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9` |
| **归档 SHA-256（MalwareBazaar）** | `c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9` |
| **原始文件名 / 类型** | `Neque.one` / `one`（`2,968,940` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `QakBot-OneNote-WikiPadding` |
| **首次捕获日期 / 情报标签** | `2023-04-24` / `1682330454, BB25, one, Qakbot, Quakbot` |
| **本地解包实样路径** | [c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.one](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c1a4c4ed2d090893/c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.one) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c1a4c4ed2d090893\c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.one`) |
| **本地原始加密归档路径** | [c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.zip`) |
| **挂载父页面** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实样深度逆向摘要

2023-04-24 捕获的极具创意的 2.96 MB **`QakBot` OneNote 文本稀释对抗实样 `Neque.one`**。攻击者为了大幅压低 2.96 MB `.one` 二进制的熵值并干扰自然语言/垃圾邮件分类器，竟然在 OneNote 页面底层成段填充了**经典美国连环漫画《卡尔文与霍布斯》（*Calvin and Hobbes*）的英文维基百科长篇词条**（`a joke about Hobbes taking a bath in the washing machine... Calvinball-style battle`），而暗中同时捆绑了 `<script language="vbscript">` 混淆加载器与完整 PE 二进制！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`one` / `2,968,940` 字节
- 长篇漫画维基文本稀释铁证：在 2,968,940 字节内同时检出大段 `Calvin and Hobbes` 英文维基文章、`<script language="vbscript">` 混淆块及内嵌 `MZ` PE 载荷。

## 4. 真实诱导与攻击链还原

通过劫持邮件线程发送 `Neque.one` -> 凭借大段正常英文维基百科文本绕过文本语义与熵值网关 -> 诱骗在 OneNote 内双击嵌入附件执行 VBS+PE -> 植入 `QakBot` 窃取企业邮箱往来与网银凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 直接扫描 `.one` 容器内嵌入的 `<script language="vbscript">`/`.hta`/PE 载荷（免疫背景维基文本稀释）；`HSDR` 阻断 `ONENOTE.EXE` 派生 `wscript.exe`/`mshta.exe`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — .one 为容器型不透明载荷，bin_beh 仅见 MSI 安装器元数据与通用命令串，无明文恶意脚本/URL，静态文本层无可判特征，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c1a4c4ed2d090893/c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.one)

**实证复核摘要**：实样为 2,968,940 B 的 OneNote 容器（魔数 e4525c7b8cd8a74d），字节层只能确认容器内嵌 MSI 安装器元数据（ProductCode、『Microsoft Azure』、AI_TRIAL_M）及 attrib/timeout 安装器动作串，外链仅见 Adobe XMP/SVG 命名空间。MD 宣称的内嵌 VBS+PE、QakBot 家族特征与维基文本填充在 ground_truth 中均无对应明文，且『296MB』与实测 2.97 MB 相差约百倍，证据链需整体重写。样本无任何假密码弹窗或网页登录框字节，应归为静默窃密投递器并移出密码框诱导子赛道。静态可判性受容器封装限制，SG 静态层不成立，仅行为侧可覆盖。

**本地磁盘实测证据锚点**：
- 实样 2,968,940 B，SHA-256 与磁盘文件名一致；魔数 e4525c7b8cd8a74d 与 OneNote .one 容器格式相符。
- bin_beh 含完整 MSI 元数据（ProductCode {6F2B0DF6-4010-4F62-BA54-CAFC72ACC942}、ProductName 『Microsoft Azure』、AI_TRIAL_M）及 msi[.]dll/atlthunk[.]dll 引用，指示容器内嵌安装器载荷。
- bin_beh 含 `%%SystemRoot%%\System32\attrib[.]exe -r "%s"`、`timeout[.]exe 5` 等安装器自定义动作串；全部外链仅为 Adobe XMP/SVG 命名空间（hxxp://ns[.]adobe[.]com/xap/1[.]0/ 等），无恶意 C2。

**自查纠偏记录（较旧版报告修正项）**：
- 文件名与 frontmatter 的 evasion 标签声称『296MB』维基文本填充，但实测仅 2,968,940 B（≈2.97 MB），量级差约 100 倍，且正文表格自身写作 2,968,940 B，前后自相矛盾。
- MD 宣称内嵌 VBS+PE 与《卡尔文与霍布斯》维基百科文本，但 ground_truth 的 bin_beh 中仅见 MSI 安装器/产品元数据与通用命令，无任何 VBS/脚本或维基文本明文，字节层不可证实。
- QakBot 家族归属仅来自 MD 转述的情报标签，bin_beh 中无 QakBot 特征串，无法独立复核。
- MD 将 SG 与 page-tagger 列为可解层，但样本为本地 .one 容器文档且内嵌 MSI 不透明，非网页 DOM/文本页面，page-tagger 与静态文本门控均不适用。
<!-- CLAUDE_AUDIT_END -->
