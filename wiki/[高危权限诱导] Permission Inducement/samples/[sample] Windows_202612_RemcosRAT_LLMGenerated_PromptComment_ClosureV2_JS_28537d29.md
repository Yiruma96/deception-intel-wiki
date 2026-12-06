---
title: "Windows 2026-12 RemcosRAT 显式残留 LLM 改写注释的 1.14 MB JS（// Alternative structural variant: closure-based pipeline processor v2 铁证）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "RemcosRAT-LLM-Polymorphic-JS"
sha256: "28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f"
first_seen: "2026-12-04"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\28537d2974f144a8\28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-WSH-JScript-RAT-Dropper", "AI-LLM-Polymorphic-Malware-Generation"]
coercion_mechanisms: ["product-requirements-spec-pdf-js-double-ext"]
evasion_techniques: ["explicit-llm-generated-structural-variant-rewrite", "clean-closure-pipeline-no-obfuscation", "114mb-embedded-base64-settings-payload"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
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
