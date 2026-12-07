---
title: "[sample] WebPhish_SVG_AzureVerify_7b440d8a（2026-03 SVG foreignObject仿Azure安全文档验证+URL哈希提取目标邮箱）"
category: 密码框诱导
platform: Web
family: SVG-AzureDocPhish
sha256: 7b440d8a4734e7ccb94b8279970beaf03583c763afe81fb3d1099f69c046955a
first_seen: 2026-03-05
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7b440d8a4734e7cc\\7b440d8a4734e7ccb94b8279970beaf03583c763afe81fb3d1099f69c046955a.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\7b440d8a4734e7ccb94b8279970beaf03583c763afe81fb3d1099f69c046955a.zip"
attack_surface: ["svg_foreignobject_phish", "fake_m365_azure_verification"]
coercion_mechanisms: ["fake_security_verification_urgency", "url_hash_email_capture"]
evasion_techniques: ["svg_cdata_script_embedding", "base64_obfuscated_redirect"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Web/SVG, 密码框诱导, SVG-AzureDocPhish]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WebPhish_SVG_AzureVerify_7b440d8a（2026-03 SVG foreignObject仿Azure安全文档验证+URL哈希提取目标邮箱）

> **一句话核心结论**：2026-03-05 捕获的 6.7 KB SVG 钓鱼附件 `mcasset3.svg`，在 `<foreignObject>` 中高仿 `Microsoft Secure Document Sharing` 与 `Microsoft Azure Advanced Security` 倒计时核验页，从 URL 锚点提取 `#&chila=<目标邮箱>` 并经 Base64 解码自动重定向至预填邮箱的 M365 凭据窃取门户。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `7b440d8a4734e7ccb94b8279970beaf03583c763afe81fb3d1099f69c046955a` |
| 威胁家族 / 平台 | **SVG-AzureDocPhish** / Web/SVG |
| 捕获日期（MalwareBazaar） | `2026-03-05` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]] |
| 原始样本名 / 体积 | `mcasset3.svg` / `6,745` 字节 |
| 静态脚本与结构特征 | `atob, svg_foreignObject, redirect` |
| 本地样本实体路径 | [7b440d8a4734e7ccb94b8279970beaf03583c763afe81fb3d1099f69c046955a.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7b440d8a4734e7cc/7b440d8a4734e7ccb94b8279970beaf03583c763afe81fb3d1099f69c046955a.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7b440d8a4734e7cc\7b440d8a4734e7ccb94b8279970beaf03583c763afe81fb3d1099f69c046955a.svg`) |
| 本地加密归档包（密码 `infected`） | [7b440d8a4734e7ccb94b8279970beaf03583c763afe81fb3d1099f69c046955a.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/7b440d8a4734e7ccb94b8279970beaf03583c763afe81fb3d1099f69c046955a.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\7b440d8a4734e7ccb94b8279970beaf03583c763afe81fb3d1099f69c046955a.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **SVG 内嵌 HTML 伪造微软安全验证**：标题 `Microsoft Secure Document Sharing - Security Verification`，展示 `"Performing advanced security verification for document access..."` 与 `"Estimated time remaining: 0 seconds"` 动态过渡。
- **URL Fragment 传递受害者邮箱逃避日志审计**：脚本显式注释 `Extract "chila" parameter from URL hash (e.g. #&chila=abc@abc.com)`，利用 `#` 锚点不上传服务端 HTTP 日志的特性把目标邮箱无痕透传至下一跳钓鱼登录页。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `page-tagger` | 识别 `.svg` 图像文件内嵌 `<foreignObject>` 仿微软安全验证与自动跳转逻辑 | **直接命中** |
| `3B-Agent` | 阻断经 SVG 附件透传目标邮箱并跳转至非微软域 M365 登录框的钓鱼链 | **直接命中** |
| `SG` | 静态命中 SVG `<script>` + `window.location.hash` + `atob` 重定向模板 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`browser_svg_foreignobject_phish`, `fake_m365_azure_verification`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_azure_security_verification_countdown`, `url_hash_email_autofill_chila`
- **对抗规避手法（`evasion_techniques`）**：`svg_cdata_script_wrapper`, `url_fragment_email_passing`, `base64_obfuscated_redirect_target`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `3B-Agent`, `SG`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — 样本是 6.7 KB 的纯文本 SVG（printable_ratio 为 0.999），SG 依靠明文中的品牌仿冒和延迟跳转脚本可以得到弱命中，但文件中没有落地载荷，也没有密码框，因此 SG 只能作为辅助层。
- **落盘二进制精确校验**：`SHA-256 = 7b440d8a4734e7ccb94b8279970beaf03583c763afe81fb3d1099f69c046955a` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7b440d8a4734e7cc/7b440d8a4734e7ccb94b8279970beaf03583c763afe81fb3d1099f69c046955a.svg)

**实证复核摘要**：该样本是 6.7 KB 的明文 SVG 钓鱼页，用 foreignObject 内嵌 HTML 仿冒 Microsoft Azure 安全核验，从 URL 锚点提取目标邮箱后延迟跳转到 base64 混淆的占位目标。实测字节中不含任何密码输入框，因此把该样本归入“密码框诱导”的证据不足，应重分类为没有 UI 密码框的投递或跳转子轨；由于跳转落地页未闭合，静态证据只能止于跳转器本身。

**本地磁盘实测证据锚点**：
- 6,745 字节的纯文本 SVG，`<foreignObject>` 内嵌 HTML 与 CDATA 脚本，标题仿冒“Microsoft Secure Document Sharing - Security Verification”，且带有 noindex/nofollow。
- 尾部脚本读取 URL 锚点中的目标邮箱，并执行 `window.location.href = finalUrl + encodeURIComponent(finalEmail)` 延迟跳转；目标链接经过 base64 混淆，且为占位内容。

**自查纠偏记录（较旧版报告修正项）**：
- 该样本被归入“密码框诱导”，但实测 has_pwd_input=false、ui_pwd_hits=[]，全文没有密码输入框，只收集邮箱并延迟跳转
- 实测 urls 为空，跳转目标是占位符或 base64（“PUT YOUR LINK HERE”），最终的钓鱼落地页并未包含在样本内
<!-- CLAUDE_AUDIT_END -->
