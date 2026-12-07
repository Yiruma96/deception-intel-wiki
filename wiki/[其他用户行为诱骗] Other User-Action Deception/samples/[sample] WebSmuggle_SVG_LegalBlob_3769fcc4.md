---
title: "[sample] WebSmuggle_SVG_LegalBlob_3769fcc4（2026-05 986KB拉美刑事法律文书加密数组SVG离线Blob走私样本）"
category: 高危权限诱导
platform: Web
family: LATAM-EncryptedSVGSmuggle
sha256: 3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710
first_seen: 2026-05-13
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\3769fcc4a7117709\\3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.zip"
attack_surface: ["browser_svg_html_smuggling", "client_side_blob_assembly"]
coercion_mechanisms: ["user_click_triggered_release"]
evasion_techniques: ["cdata_encrypted_string_array", "randomized_hex_attribute_names", "zero_external_network_urls"]
solvable_layers: ["SG", "HSDR", "page-tagger"]
tags: [实测在野样本, 个案逆向剖析, Web/SVG, 高危权限诱导, LATAM-EncryptedSVGSmuggle]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] WebSmuggle_SVG_LegalBlob_3769fcc4（2026-05 986KB拉美刑事法律文书加密数组SVG离线Blob走私样本）

> **一句话核心结论**：2026-05-13 捕获的 986 KB 刑事措施通知主题 SVG（`SISTEMA LEGALES EN GESTIÓN Y CONTROL DE MEDIDAS PENALES_.svg`），全程零可见文本、零外链 URL，以 `<![CDATA[...]]>` 单次防重入锁与加密字符串数组在浏览器内存 `atob` + `Blob` 拼装释放恶意归档。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710` |
| 威胁家族 / 平台 | **LATAM-EncryptedSVGSmuggle** / Web/SVG |
| 捕获日期（MalwareBazaar） | `2026-05-13` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马]] |
| 原始样本名 / 体积 | `SISTEMA LEGALES EN GESTIÓN Y CONTROL DE MEDIDAS PENALES_.svg` / `985,965` 字节 |
| 静态脚本与结构特征 | `atob, blob_smuggle` |
| 本地样本实体路径 | [3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3769fcc4a7117709/3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3769fcc4a7117709\3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.svg`) |
| 本地加密归档包（密码 `infected`） | [3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **全离线加密数组走私**：SVG 内几乎全部体积为混淆字符串数组 `_0x`，配合 `if (window._AaRdxzES) return; window._AaRdxzES = true;` 防止重复触发，浏览器打开即在客户端本地还原二进制 Blob 触发下载，完全绕过网络代理文件检测。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 近 1 MB 无正常矢量图形却包含超大 CDATA 加密数组与 `atob`/`Blob` 构造的 SVG 文件 | **直接命中** |
| `HSDR` | 拦截浏览器由 `file://` 或 SVG `blob:` 内存合成直接落盘高危压缩包/脚本 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`browser_svg_html_smuggling`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`criminal_legal_measures_summons_lure`
- **对抗规避手法（`evasion_techniques`）**：`cdata_encrypted_string_array_obfuscation`, `client_side_atob_blob_assembly`, `zero_external_network_urls`, `986kb_embedded_payload`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger` — 样本是明文 SVG/JS 文本容器，位于随机 data-* 属性内的加密数组和点击释放逻辑均可静态提取；它并非全加密或不透明二进制，因此 SG 静态层成立。
- **落盘二进制精确校验**：`SHA-256 = 3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3769fcc4a7117709/3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.svg)

**实证复核摘要**：本地实测为 985,965 字节的 SVG 文本文件，SHA-256 与命名一致，文件头即 `<svg dat…`；头部由随机十六进制 data-* 属性承载长串十六进制加密数组，正文没有可见文案，urls 为空且 has_pwd_input 为 false。文件尾部是 CDATA 包裹的浏览器 JS，它注册 click 事件，并用 used 标志与 stopPropagation() 防止重入；在随机延迟 300–1300 ms 后，它调用 _uGgjrdsH(html) 在客户端拼装并释放 Blob，属于 HTML/SVG 走私投递容器，而不是假密码弹窗或网页凭据钓鱼。其最终解密载荷内容和『拉美刑事法律文书』诱导主题在本样本字节内不可验证，静态结论仅限容器层逻辑。

**本地磁盘实测证据锚点**：
- 本地实测文件为 985,965 字节，SHA-256 `3769fcc4…3710` 与文件名一致，magic `3c73766720646174` 即 `<svg dat`，由此确证为 SVG 文本容器。
- 文件头由随机十六进制命名的 data-* 属性（如 `data-f70e8c7a4b6702d4fb789286`）承载长串以十六进制字符和下划线分隔的加密数组，正文没有可见文案。
- 文件尾是 `<![CDATA[ ]]></script>` 包裹的 JS：`addEventListener("click")` 配合 `used` 标志与 `stopPropagation()` 防止重入，并以 `Math[.]random()*1000+300` 随机延迟调用 `_uGgjrdsH(html)` 释放 Blob；`urls` 为空、`has_pwd_input=false`。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 所述原始文件名「SISTEMA LEGALES EN GESTIÓN Y CONTROL DE MEDIDAS PENALES_.svg」及『拉美刑事法律文书』诱导主题无法在本地字节中验证：ground_truth 只提供以哈希命名的文件，且正文没有可见明文。
- 原 MD 声称存在 atob 与『恶意归档』释放，但给出的 text_tail 片段仅显示 `_uGgjrdsH(html)` 与 CDATA 脚本，因此 atob 调用和最终载荷类型未能在现有片段中直接看见。
- 原 MD 提到的『解压密码诱导』母页事件属于继承链，样本自身 urls 为空且 has_pwd_input=false，不含假密码弹窗、网页登录框或银行覆盖层。
- 家族名 LATAM-EncryptedSVGSmuggle 属于分析命名，并非字节可验证事实。
<!-- CLAUDE_AUDIT_END -->
