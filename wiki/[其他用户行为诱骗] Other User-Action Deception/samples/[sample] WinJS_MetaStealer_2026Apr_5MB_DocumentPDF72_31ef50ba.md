---
title: "[sample] WinJS_MetaStealer_2026Apr_5MB_DocumentPDF72_31ef50ba（2026-04-01 MetaStealer 5.92MB巨型双扩展名脚本Document.PDF_72.js：内嵌巨量Base64壳体规避网络查杀窃取凭据）"
category: 密码框诱导
platform: Windows
family: MetaStealer
sha256: 31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131
archive_sha256: 518eac5f923bb9347564de92cd788f5147029a3657c79656d201c38b0d2d937c
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\31ef50baf936f130\\31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.js"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["windows_jscript_base64_dropper", "embedded_ole_document"]
coercion_mechanisms: ["document_attachment_lure"]
evasion_techniques: ["base64_embedded_ole_payload", "arithmetic_expression_obfuscation", "file_bloat_5_92mb"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WinJS_MetaStealer_2026Apr_5MB_DocumentPDF72_31ef50ba（2026-04-01 MetaStealer 5.92MB巨型双扩展名脚本Document.PDF_72.js：内嵌巨量Base64壳体规避网络查杀窃取凭据）

> **一句话画像**：**2026-04-01** 捕获的 **`MetaStealer`** **5.92 MB 巨型自包含 JScript 实样 `Document.PDF_72.js`**：文件名借 `.PDF_72` 伪造商业 PDF 编号附件，文本内直接嵌入数兆字节 Base64 编码的二进制窃密壳（可见典型 x64 指令序列 Base64 片段 `dSCLRSiLTSSKXRBQ...`），脱离外部下载依赖即可离线在宿主机展开 `MetaStealer` 收割浏览器、邮箱与钱包凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/JS` / `MetaStealer` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Document.PDF_72.js` / `2026-04-01` / `5,924,778` 字节 |
| 形态 / 签名链 / CodeSign ID | `Script/Archive` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `js, MetaStealer` |
| 本地解包实体路径 | [31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.js](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/31ef50baf936f130/31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.js) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\31ef50baf936f130\31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.js`) |
| 本地加密归档包（密码 `infected`） | [31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.zip`) |
| 挂载主事件档案 | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实际攻击手法与静态逆向实证

- **离线自包含 5.92 MB 脚本规避网络 IOC 拦截**：不依赖可能失效的外部下载域名，直接把完整二阶段二进制编码进 `.js` 附件内，同时以近 6 MB 文本体积绕过部分脚本引擎的体积截断阈值。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_wscript_bloated_js_stealer, b2b_document_double_extension_lure`
  - 诱导/胁迫机制：`fake_pdf_72_document_js_attachment_lure`
  - 规避与对抗特征：`5_92mb_bloated_base64_shellcode_js, embedded_x64_stub_base64_dSCLRSiL`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接阻断文件名含 `.PDF_` 伪装且体积超过 1 MB、内嵌超长 Base64 连续块的 `.js` 附件。
  - **HSDR（高敏行为识别）**：实时阻断 `wscript.exe` 解析大体积 `.js` 落盘或内存注入 `MetaStealer` 读取浏览器凭据。
  - **3B-Agent**：针对假借 PDF 文档投递 `.js` 附件的商贸邮件给出阻断提示。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 纯文本 JScript 及内嵌 Base64/OLE 块可被静态扫描，故保留 SG；算术混淆仅提高提取成本，不构成不透明二进制。
- **落盘二进制精确校验**：`SHA-256 = 31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/31ef50baf936f130/31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.js)

**实证复核摘要**：样本为 5,924,778 字节纯文本 JScript，首个 Base64 常量解码后为 OLE 复合文档魔数，尾部以十六进制算术恒等式与空 catch 构成控制流混淆，属大体量脚本投递器形态。原报告所称 x64 shellcode 片段与 MetaStealer 家族在 ground_truth 首尾字节中无法验证，且来源池标记为 MacLocal 与 Windows WScript 形态存在交叉不一致。样本无密码框 UI，应改列后台静默窃密投递子轨。

**本地磁盘实测证据锚点**：
- 实样真实落盘，5,924,778 字节，magic `76 61 72 20 65 71 61 3d` 即 `var eqa=`，为纯文本 JScript。
- text_head 赋值 Base64 串 `0M8R4KGxGuE...`，其前缀解码为 OLE 复合文档头 `D0 CF 11 E0 A1 B1 1A E1`。
- text_tail 由 `0x` 十六进制算术恒等式与 `catch(a0_0x758462){}` 空捕获构成，urls 为空、has_pwd_input 为 false。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称内嵌 x64 指令序列 Base64 片段 `dSCLRSiL`，但 text_head 首个 Base64 块 `0M8R4KGxGuE...` 解码为 OLE 复合文档魔数 `D0 CF 11 E0 A1 B1 1A E1`，并非可验证的 PE/x64 shellcode。
- MetaStealer 家族归属、`Document.PDF_72.js` 原始文件名与 2026-04-01 捕获时间在 ground_truth 中均无对应字段，无法核验。
- source_pool 标为 MalwareBazaar_MacLocal、归档路径位于 macOS 无障碍数据集，而样本为 WScript 风格 Windows JS，平台与来源交叉不一致（对应 E8-PLATFORM-NONSTANDARD）。
<!-- CLAUDE_AUDIT_END -->
