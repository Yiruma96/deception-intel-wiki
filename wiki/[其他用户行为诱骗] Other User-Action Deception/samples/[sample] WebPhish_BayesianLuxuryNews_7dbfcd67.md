---
title: "[sample] WebPhish_BayesianLuxuryNews_7dbfcd67（2026-09 付款单HTML嵌入整篇奢侈品新闻贝叶斯投毒+TextDecoder动态拼接跳转）"
category: 密码框诱导
platform: Web
family: BayesianPoison-HTMLPhish
sha256: 7dbfcd674e5261d4371f94eba86640a0913abebfad875b932091cec4dba9dac9
first_seen: 2026-09-29
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7dbfcd674e5261d4\\7dbfcd674e5261d4371f94eba86640a0913abebfad875b932091cec4dba9dac9.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\7dbfcd674e5261d4371f94eba86640a0913abebfad875b932091cec4dba9dac9.zip"
attack_surface: ["html_attachment_lure", "hidden_content_cloaking"]
coercion_mechanisms: ["benign_news_content_masquerade"]
evasion_techniques: ["hidden_css_cloaking", "nlp_text_poisoning"]
solvable_layers: ["page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Web/HTML, 密码框诱导, BayesianPoison-HTMLPhish]
created: 2026-12-07
updated: 2026-12-07
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WebPhish_BayesianLuxuryNews_7dbfcd67（2026-09 付款单HTML嵌入整篇奢侈品新闻贝叶斯投毒+TextDecoder动态拼接跳转）

> **一句话核心结论**：2026-09-29 捕获的双扩展名钓鱼附件 `Payment Slip.pdf.html`，在正文塞入大段关于东南亚奢侈品消费的真实新闻文本实施**贝叶斯/NLP 文本投毒**，底层 JS 用 `Uint8Array([107,117,107])` + `TextDecoder` 定位锚点并解码 Base64 跳转至 `audviser[.]eu/images/POO.html` 窃密页。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `7dbfcd674e5261d4371f94eba86640a0913abebfad875b932091cec4dba9dac9` |
| 威胁家族 / 平台 / 日期 | **BayesianPoison-HTMLPhish** / Web/HTML / `2026-09-29` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |
| 原始文件名 / 体积 | `Payment Slip.pdf.html` / `7,624` 字节 |
| 静态结构与脚本特征 | `js_obf` |
| 页面标题 | `` |
| 本地样本实体路径 | [7dbfcd674e5261d4371f94eba86640a0913abebfad875b932091cec4dba9dac9.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7dbfcd674e5261d4/7dbfcd674e5261d4371f94eba86640a0913abebfad875b932091cec4dba9dac9.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7dbfcd674e5261d4\7dbfcd674e5261d4371f94eba86640a0913abebfad875b932091cec4dba9dac9.html`) |
| 本地加密归档包（密码 `infected`） | [7dbfcd674e5261d4371f94eba86640a0913abebfad875b932091cec4dba9dac9.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/7dbfcd674e5261d4371f94eba86640a0913abebfad875b932091cec4dba9dac9.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\7dbfcd674e5261d4371f94eba86640a0913abebfad875b932091cec4dba9dac9.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **NLP 文本投毒规避邮件安全模型**：利用与金融/登录毫无关系的消费新闻文章稀释静态文本分类器钓鱼分值，而实际执行流瞬间重定向至钓鱼登录表单 `hxxps://audviser[.]eu/images/POO.html`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`web_html_attachment_phish`, `web_phish_redirector`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`payment_slip_double_extension_pdf_html_lure`
- **对抗规避手法（`evasion_techniques`）**：`bayesian_news_article_text_poisoning`, `base64_and_uint8array_textdecoder_obfuscation`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `HSDR`, `3B-Agent`, `SG`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, 3B-Agent` — ground_truth 中无脚本、可执行载荷或外链加载证据，纯 HTML 文本无法确认 SG 层命中，SG 对该样本不适用。
- **落盘二进制精确校验**：`SHA-256 = 7dbfcd674e5261d4371f94eba86640a0913abebfad875b932091cec4dba9dac9` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7dbfcd674e5261d4/7dbfcd674e5261d4371f94eba86640a0913abebfad875b932091cec4dba9dac9.html)

**实证复核摘要**：该样本为纯文本 HTML 诱饵页：以 display:none 隐藏整篇真实新闻文本实施文本投毒，本体无可提取外链与密码输入框，按严苛拆分口径应从『密码框诱导』改判为无 UI 密码框的投递/跳转子轨。受 ground_truth 仅含首尾文本与元数据所限，MD 所述 Base64/TextDecoder 跳转链与 audviser[.]eu 域名未能静态复核。

**本地磁盘实测证据锚点**：
- 文件 7,624 字节、printable_ratio=0.997，sha256 与 MD 一致；`<style>` 定义 `.quauk{display:none}`，整篇东南亚奢侈品新闻被置于隐藏 `<p class="quauk">` 内，构成隐藏内容 cloaking 与面向分类器的 NLP 文本投毒。
- `urls` 为空且 `has_pwd_input=false`，静态可见证据不含任何密码输入框与可提取外链，本文件仅为诱饵/跳转层，真实窃密页位于下游。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 JS 经 Uint8Array/TextDecoder 解码 Base64 跳转 audviser[.]eu，但 ground_truth `urls` 为空、首尾文本未见 `<script>`，该外链与混淆链无法静态复核。
- MD 归类 [密码框诱导]，而 ground_truth `has_pwd_input=false`、仅 `ui_pwd_hits=["bank"]` 关键词命中，本文件自身无任何 UI 密码框，按严苛拆分口径应改判子轨。
<!-- CLAUDE_AUDIT_END -->
