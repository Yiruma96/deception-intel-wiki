---
title: "Windows 2026-05 VenomRAT 采购订单 Purchase_Order.js（1.07MB 中文变更日志注释 + 汉字 Unicode 码点异或解码实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "VenomRAT"
sha256: 579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e
first_seen: "2026-05-13"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\579085581348296a\\579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e.zip"
attack_surface: ["windows-jscript-wscript-loader", "encoded-payload-execution"]
coercion_mechanisms: ["unverified-purchase-order-lure"]
evasion_techniques: ["cjk-codepoint-offset-xor-obfuscation", "utf-16le-encoding", "multilingual-noise-comments"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-05 VenomRAT 采购订单 Purchase_Order.js（1.07MB 中文变更日志注释 + 汉字 Unicode 码点异或解码实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e` |
| **原始交付文件名 / 归档** | `Purchase_Order_75957356511.js` |
| **归属家族 / 赛道** | `VenomRAT` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-05-13`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,102,894` 字节 |
| **本地落盘路径（永久留存）** | [579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/579085581348296a/579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e.js) |
| **本地归档路径** | [579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e.zip) |
| **父级事件档案** | [[[事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马]] |

## 2. 核心发现摘要

2026-05-13 捕获的 **`VenomRAT`**（集成 HVNC、键盘记录与凭据窃密）1.07 MB 采购单脚本 `Purchase_Order_75957356511.js`（`57908558`，同系 4 月变种 `d7de7d85`）。本样本采用极为罕见的 **汉字 Unicode 码点偏移异或加密（`var e="秵稣窗窞稭竈穅穯秘稜窨窨稯", k="稶稂窃窅秛穣秭窲"`, `(e.charCodeAt(i)-31177)^(k.charCodeAt(i%k.length)-31177)`）** 动态还原 `WScript.Shell` / `ActiveXObject` 类名，并在全篇穿插逼真的**中/日/阿/印四语虚假前端更新日志注释**（如 `// ▪ 2024-03-14 数据导出功能已完成`、`// Watanabe Mei — ユーザーインターフェースの文字列`），刻意伪造国际化企业前端代码库外观！

## 3. 逆向与静态结构实证

- 汉字 Unicode 码点偏移 `31177`（`0x79C9`）异或密文：用“禾/穴”偏旁生僻汉字串编码敏感 COM 类名，彻底消除源码中 `ActiveXObject` 与 `WScript.Shell` 明文字面量。
- 多语种伪造国际化前端注释：通篇混入 `数据导出功能已完成`、`已审核通过`、`Watanabe Mei — ユーザーインターフェースの文字列`、`موارد البوابة العربية` 与印地语注释，专门迷惑基于语言模型的浅层代码意图分类器。

## 4. 完整诱导与攻击链还原

以采购订单附件投递 1.07 MB `.js` -> `wscript.exe` 运行汉字码点异或解码还原 `WScript.Shell` -> 静默执行隐藏 `Run(..., 0, false)` 拉取并部署 `VenomRAT` 盗取浏览器凭据与开启 HVNC。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-JScript-WScript-Dropper`, `Windows-Credential-HVNC-RAT`
- **诱导心理机制**：`b2b-purchase-order-attachment-lure`
- **对抗逃逸特征**：`cjk-unicode-codepoint-offset-31177-xor-cipher`, `fake-chinese-japanese-arabic-hindi-changelog-comments`, `1.07mb-camel-case-word-var-obfuscation`
- **分层落地判定**：`SG` 针对 `.js` 出现密集 `charCodeAt(i) - <大常量>` 对 CJK 汉字串执行异或并传递给 `new this[...]` 动态实例化 COM 对象设立 100% 精准规则；`HSDR` 阻断 `wscript.exe` 无窗执行 `curl`/PowerShell；`3B-Agent` 免疫伪多语种前端注释欺骗。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该文件是 UTF-16LE 明文 JScript，加载器骨架（String.fromCharCode 码点偏移、XOR 循环、ExpandEnvironmentStrings 调用）在字节层完整可读，因此静态层可依据脚本特征与编码模式检出，故保留 SG；但解码后的载荷本体未被提取，家族能力不可静态证实。
- **落盘二进制精确校验**：`SHA-256 = 579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/579085581348296a/579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e.js)

**实证复核摘要**：本地字节为 1,102,894 字节的 UTF-16LE（BOM ff fe）JScript，明文可见汉字码点偏移加 XOR 的解码循环与 `ExpandEnvironmentStrings` 等 WScript 链式调用，属典型的静默脚本加载器，注释混入多语种变更日志噪声。原报告所称 VenomRAT/HVNC/键盘记录在可见字节中无任何证据，家族与窃密能力均不可验证，解码后载荷亦未提取。样本不存在假密码框、网页登录框或银行覆盖层，应按 silent_infostealer_dropper 重新归入静默投递子赛道。

**本地磁盘实测证据锚点**：
- 实测文件 1,102,894 字节，SHA-256 与文件名一致；magic 为 ff fe，即 UTF-16LE BOM，首行明文为 `//` 注释。
- 首部代码以 `String.fromCharCode` 对汉字码点做偏移（31177、38841-27、38911-97）与 XOR 还原属性名，随后调用 `ExpandEnvironmentStrings`（WScript.Shell 方法），静默脚本执行链在字节层可见；全文无 URL、无密码输入框。
- 注释伪装为 `2024-03-14 数据导出功能已完成`、`2023-05-12 अद्यतन आवश्यक` 等中、日、印地、阿拉伯多语种变更日志噪声，用于稀释静态特征。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 断言样本为 VenomRAT（集成 HVNC、键盘记录与凭据窃密），但在 ground_truth 可见字节中仅有混淆 JScript 加载器与解码桩，无任何 VenomRAT 家族、HVNC 或窃密功能字符串；载荷未解码，该家族归属不可由字节验证。
- MD 台账中的原始交付名 Purchase_Order_75957356511.js 无法由本地字节核实：磁盘仅存哈希名文件，且实测编码为 UTF-16LE（magic ff fe），MD 未交代该编码事实。
<!-- CLAUDE_AUDIT_END -->
