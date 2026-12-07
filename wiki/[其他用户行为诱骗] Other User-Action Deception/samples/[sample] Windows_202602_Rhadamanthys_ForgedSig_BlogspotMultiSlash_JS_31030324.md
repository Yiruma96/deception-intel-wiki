---
title: "Windows 2026-02 Rhadamanthys 假发票 JS（伪造 // SIG // 签名块 + Google Blogspot 多斜杠假 PDF 载荷托管实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "Rhadamanthys-JS-Downloader"
sha256: 31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07
first_seen: "2026-02-25"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\31030324a813c318\\31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSH-JScript-Downloader", "blogspot-white-domain-hosting"]
coercion_mechanisms: ["pdf-disguised-payload-lure", "forged-code-signing-appearance"]
evasion_techniques: ["forged-authenticode-signature-comment", "blogspot-white-domain-abuse", "multi-slash-url-path-obfuscation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-02 Rhadamanthys 假发票 JS（伪造 // SIG // 签名块 + Google Blogspot 多斜杠假 PDF 载荷托管实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07` |
| **归档 SHA-256（MalwareBazaar）** | `31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07` |
| **原始文件名 / 类型** | `invoice-1637482117.pdf (53).js` / `js`（`97,514` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `Rhadamanthys-JS-Downloader` |
| **首次捕获日期 / 情报标签** | `2026-02-25` / `js, Rhadamanthys` |
| **本地解包实样路径** | [31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/31030324a813c318/31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\31030324a813c318\31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07.js`) |
| **本地原始加密归档路径** | [31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07.zip`) |
| **挂载父页面** | [[[事件] Rhadamanthys Stealer 集成AI OCR自动识别图片助记词与2025捣毁案]] |

## 2. 实样深度逆向摘要

2026-02-25 实时捕获的双重逃逸 `Rhadamanthys` 发票诱饵 **`invoice-1637482117.pdf (53).js`**。样本在脚本起始位置直接伪造微软 Authenticode 脚本签名头 **`// SIG // Begin signature block // SIG // MIImgQYJKoZIhvcN...`** 以欺骗仅检查签名块存在性的启发式规则；同时将二阶段载荷寄生在白域 **Google Blogspot** 上，并以 11 连斜杠与假 `.pdf` 后缀（**`hxxps://potalgonabunbunsed[.]blogspot[.]com///////////i[.]pdf`**）混淆 URL 路径检测规则。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `97,514` 字节
- **提取网络指标（已去活）**：`hxxps://potalgonabunbunsed[.]blogspot[.]com///////////i[.]pdf`
- 伪造 Authenticode 签名块：`// SIG // Begin signature block` 实为虚假注释块，未通过实际加密验签。
- 白域 Blogspot + 11 连斜杠假 PDF 路径：`potalgonabunbunsed[.]blogspot[.]com///////////i[.]pdf` 规避基于域信誉与后缀名的网络过滤。

## 4. 真实诱导与攻击链还原

借 `.pdf (53).js` 双扩展名假发票诱骗财务人员双击 -> `wscript.exe` 忽略伪造 `// SIG //` 注释块 -> 从 Google Blogspot 拉取假 `.pdf` 载荷并内存解密运行 `Rhadamanthys` 窃取浏览器密码与助记词图片。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对“`.pdf*.js` 双扩展名 + 验签失败的伪 `// SIG //` 块 + 连续冗余斜杠白域 URL”静态判黑；`HSDR` 阻断 `wscript.exe` 向 Blogspot 等静态博客域名拉取可执行载荷。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — JS 为 97,514 字节纯文本脚本，伪造的 // SIG // 签名块与 Blogspot 载荷 URL 均以明文呈现，静态文本与规则层可直接覆盖，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/31030324a813c318/31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07.js)

**实证复核摘要**：该 JS 以纯注释形式伪造 `// SIG //` 代码签名块（内嵌 SSL.com EV 根证书 Base64），并引用 Blogspot 白域名上以多斜杠路径伪装的 i[.]pdf 载荷，典型利用“看起来已签名 + 可信云托管”降低执行疑虑。文件为 97,514 字节明文文本，静态可完整覆盖签名伪造与 URL 层，但下载执行逻辑与 Rhadamanthys 窃密能力未在本次节选字节中验证。全文件无密码输入框，属静默下载器投递，应从“密码框诱导”改归 silent_infostealer_dropper 子赛道。

**本地磁盘实测证据锚点**：
- 文件 magic 为 `2f2f2f2f0d0a2f2f`（`////` 换行），随后为 `// SIG // Begin signature block`，内嵌 SSL.com EV Root CA 的 Base64 证书与逐行 `// SIG //` 注释，构成以注释伪装的假 Authenticode 签名块。
- 实测唯一 URL 为 `hxxps://potalgonabunbunsed[.]blogspot[.]com///////////i[.]pdf`，滥用 Google Blogspot 白域名并以 11 个连续斜杠混淆路径，载荷以 i[.]pdf 后缀伪装。
- 取证结果 urls 长度 1、has_pwd_input 为 false，权重集中在注释签名伪造与白域名下载两点，未见本地凭证输入界面。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称原始文件名 `invoice-1637482117.pdf (53).js`，ground_truth 仅记录哈希命名的 .js，原始投放文件名不可验证。
- attack_surface 中“Windows-Browser-Crypto-Stealer”能力声明缺乏 payload 字节支撑；本次取证仅含下载器本体与单个 URL，Rhadamanthys 最终窃密行为无法从 ground_truth 验证。
- 原 MD 归入“密码框诱导”赛道，但实测 has_pwd_input 为 false，无任何假密码弹窗或网页登录框，实为静默下载投递脚本。
<!-- CLAUDE_AUDIT_END -->
