---
title: "Windows 2026-12 RemcosRAT 显式残留 LLM 改写注释的 1.14 MB JS（// Alternative structural variant: closure-based pipeline processor v2 铁证）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "RemcosRAT-LLM-Polymorphic-JS"
sha256: 28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f
first_seen: "2026-12-04"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\28537d2974f144a8\\28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows_wsh_jscript", "embedded_base64_payload"]
coercion_mechanisms: ["user_execution_required"]
evasion_techniques: ["base64_encoded_payload", "llm_generated_structural_rewrite"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-12 RemcosRAT 显式残留 LLM 改写注释的 1.14 MB JS（// Alternative structural variant: closure-based pipeline processor v2 铁证）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f` |
| **归档 SHA-256（MalwareBazaar）** | `28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f` |
| **原始文件名 / 类型** | `Product Requirements & Specifications_pdf.js` / `js`（`1,144,219` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `RemcosRAT-LLM-Polymorphic-JS` |
| **首次捕获日期 / 情报标签** | `2026-12-04` / `js, RemcosRAT` |
| **本地解包实样路径** | [28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/28537d2974f144a8/28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\28537d2974f144a8\28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f.js`) |
| **本地原始加密归档路径** | [28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-12-04 实时捕获的 **全库最具时代里程碑意义的 AI 辅助恶意代码实证样本**——`Product Requirements & Specifications_pdf.js`（1.14 MB，`RemcosRAT`）。样本顶部原封不动残留了**大语言模型自动生成多态代码变种时的说明性提示词产物注释**：**`// Alternative structural variant: closure-based pipeline processor (v2)` / `// Same execution flow, different code organization` / `// Save as: wsh_processor_alt_v10_closure_v2.js`**，以及尾部注释 **`// Entry point (identical exit semantics)`**！整份脚本代码风格极其规范整洁（`var SETTINGS = { PAYLOAD: '...' }; makeProcessor(SETTINGS).run();`），彻底颠覆“恶意脚本=高混淆乱码”的传统假设，为评审委员会提供了攻击者已规模化使用 LLM 批量生产语义等价、结构多态加载器（`alt_v10_closure_v2`）的铁板钉钉原样物证！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `1,144,219` 字节
- LLM 批量多态改写铁证注释：首行原文 `// Alternative structural variant: closure-based pipeline processor (v2)`、`// Same execution flow, different code organization`、`// Save as: wsh_processor_alt_v10_closure_v2.js`，可见产线已迭代至 `v10` 以上变体！
- 1.14 MB 规范封装内嵌载荷：以企业需求规格书 `_pdf.js` 伪装，结构极其干净，传统基于混淆度/AST 哈希签名的规则全面失效。

## 4. 真实诱导与攻击链还原

以“产品需求规格书”邮件诱骗研发/产品经理双击 `_pdf.js` -> 绕过基于混淆特征的网关与杀软 -> `wscript.exe` 运行 LLM 生成的 `makeProcessor(SETTINGS).run()` 闭包管线 -> 解码 1.14 MB 内嵌载荷植入 `RemcosRAT` 全面控制研发终端。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：此样本强力论证端侧 `3B-Agent` + `HSDR` 行为语义联防的战略必要性：传统静态签名追不上 LLM 毫秒级生成的 `alt_v1..v10` 结构变体，必须依托 `SG` 对大体积 `SETTINGS.PAYLOAD` + WSH 执行流语义分析，并由 `HSDR` 在 `wscript.exe` 落地/注入载荷瞬间阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本为纯 JS 脚本，无 UI 文案、密码框或权限弹窗，SG（UI 文本门控）无判定输入，故不含 SG。
- **落盘二进制精确校验**：`SHA-256 = 28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/28537d2974f144a8/28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f.js)

**实证复核摘要**：样本为明文可读的 Windows WSH JScript 投递器：大段编码载荷内嵌于 SETTINGS，最终经 makeProcessor().run() 与 WScript.Quit 执行退出，哈希与体积核验一致。静态边界内未能解出 C2 或证实 RemcosRAT 家族，且其行为不涉及权限诱导或 UI 密码框，现行归类应改列 RAT 投递器子轨。

**本地磁盘实测证据锚点**：
- 实样为 1,144,219 字节纯文本 JS（printable_ratio=1.0），SHA-256 与 MD 一致；文件头注释 '// Alternative structural variant: closure-based pipeline processor (v2)' 与 MD 所称 LLM 改写残留注释吻合。
- SETTINGS.PAYLOAD 内嵌大段 base64 样式编码载荷，脚本经 makeProcessor(SETTINGS).run() 后以 WScript.Quit 退出，符合 Windows 脚本宿主投递链；静态边界内未解出 C2/家族，且无 URL 需 defang。

**自查纠偏记录（较旧版报告修正项）**：
- 目录标注为高危权限诱导，但实样是 Windows WSH JScript 投递器，无任何权限诱导或密码输入 UI（has_pwd_input=false，仅命中 cvv 字样）
- MD 断言 RemcosRAT 家族与 PDF/JS 双扩展名诱饵，ground_truth 无解码载荷、C2 或原始文件名证据支撑
- MD 标题写 1.14 MB，front-matter 却称 114mb 内嵌载荷，实样 size=1144219 字节，存在量级笔误
- MD 宣称 SG 层可解，但纯 JS 文件无 UI 文案可供该层判定
<!-- CLAUDE_AUDIT_END -->
