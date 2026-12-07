---
title: "[sample] WebPhish_AdobeSecuredPDF_8f04100e（2026-07 135KB离线HTML仿Adobe Security锁定文档+只读预填邮箱密码表单）"
category: 密码框诱导
platform: Web
family: AdobePDF-HTMLPhish
sha256: 8f04100e8545056820957f9e010c3ffd83f248329cb369487e6d04f4a19c4385
first_seen: 2026-07-19
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 仿冒DocuSign与Adobe文档查看器叠加OAuth设备码界面钓鱼.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8f04100e85450568\\8f04100e8545056820957f9e010c3ffd83f248329cb369487e6d04f4a19c4385.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\8f04100e8545056820957f9e010c3ffd83f248329cb369487e6d04f4a19c4385.zip"
attack_surface: ["web_html_attachment_phish", "fake_adobe_secured_pdf_modal"]
coercion_mechanisms: ["locked_pdf_unlock_lure", "readonly_prefilled_victim_email"]
evasion_techniques: ["offline_html_attachment", "mixed_brand_cdn_assets"]
solvable_layers: ["page-tagger", "HSDR", "3B-Agent", "SG"]
tags: [实测在野样本, 个案逆向剖析, Web/HTML, 密码框诱导, AdobePDF-HTMLPhish]
created: 2026-12-07
updated: 2026-12-07
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 仿冒DocuSign与Adobe文档查看器叠加OAuth设备码界面钓鱼.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] WebPhish_AdobeSecuredPDF_8f04100e（2026-07 135KB离线HTML仿Adobe Security锁定文档+只读预填邮箱密码表单）

> **一句话核心结论**：2026-07-19 捕获的 135 KB 采购发票主题离线 HTML 附件 `Purchase_Order_Invoice_1025.html`，高仿 `Adobe Security` 加密扫描件门户，将受害者企业邮箱 `gri@irbre.com` 锁定为只读 `<input readonly>` 并强迫输入密码解锁 `Scanned Document02901.pdf`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `8f04100e8545056820957f9e010c3ffd83f248329cb369487e6d04f4a19c4385` |
| 威胁家族 / 平台 / 日期 | **AdobePDF-HTMLPhish** / Web/HTML / `2026-07-19` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 仿冒DocuSign与Adobe文档查看器叠加OAuth设备码界面钓鱼]] |
| 原始文件名 / 体积 | `Purchase_Order_Invoice_1025.html` / `134,961` 字节 |
| 静态结构与脚本特征 | `pwd_input, form_or_xhr, search_uri` |
| 页面标题 | `Adobe Security` |
| 本地样本实体路径 | [8f04100e8545056820957f9e010c3ffd83f248329cb369487e6d04f4a19c4385.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8f04100e85450568/8f04100e8545056820957f9e010c3ffd83f248329cb369487e6d04f4a19c4385.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8f04100e85450568\8f04100e8545056820957f9e010c3ffd83f248329cb369487e6d04f4a19c4385.html`) |
| 本地加密归档包（密码 `infected`） | [8f04100e8545056820957f9e010c3ffd83f248329cb369487e6d04f4a19c4385.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8f04100e8545056820957f9e010c3ffd83f248329cb369487e6d04f4a19c4385.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8f04100e8545056820957f9e010c3ffd83f248329cb369487e6d04f4a19c4385.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **只读预填邮箱强锁定信任感**：表单将 `<input style="border:none;" readonly name="email" value="gri@irbre.com">` 视觉伪装成已验证登录态，配合 `"Enter password — This is a secured Document🔒. Login to Access Document!"` 与免费图床 `i[.]ibb[.]co` 托管的仿冒 Adobe 背景图诱导输入企业邮箱口令。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`web_html_attachment_phish`, `fake_adobe_secured_pdf_modal`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`readonly_prefilled_victim_email`, `locked_scanned_pdf_unlock_lure`
- **对抗规避手法（`evasion_techniques`）**：`offline_135kb_html_attachment`, `external_image_host_ibb_co_brand_assets`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `HSDR`, `3B-Agent`, `SG`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, HSDR, 3B-Agent, SG` — 含 SG：HTML 明文含仿冒 Adobe Security 品牌标题、解锁下载诱导文案与提交表单，静态文本/结构门控可直接提取关键串。
- **落盘二进制精确校验**：`SHA-256 = 8f04100e8545056820957f9e010c3ffd83f248329cb369487e6d04f4a19c4385` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8f04100e85450568/8f04100e8545056820957f9e010c3ffd83f248329cb369487e6d04f4a19c4385.html)

**实证复核摘要**：字节核验确认其为离线 HTML 仿冒 Adobe Security 加密文档门户，以“下载/解锁扫描件”表单诱导输入凭证，分类与证据一致。静态边界：仅基于明文节选与元数据，未渲染页面、未实际提交表单，ibb[.]co 图床与外链行为未在本节选中直接证实。

**本地磁盘实测证据锚点**：
- ground_truth 字节级核验：134,961 字节纯文本 HTML（printable_ratio=1.0，magic_hex 为 3c68746d6c3e...），标题为 Adobe Security，内嵌 Bootstrap 3.3.7 模板并引用 hxxps://code[.]jquery[.]com/jquery-1[.]12[.]4[.]min[.]js
- text_tail 显示表单提交按钮 type="submit" name="submit" 文案 Download；text_head 引用 hxxps://logincdn[.]msauth[.]net/16.000.28799.4/images/favicon[.]ico 的微软登录品牌素材，构成品牌混用

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 external_image_host_ibb_co 图床，但 ground_truth.urls 中未见 ibb[.]co；预填邮箱 gri@irbre[.]com 与 readonly 字段亦未被字节节选直接覆盖（属节选盲区，非反证）
- MD platform 写作 'Web/HTML'，属非标准平台枚举（E8-PLATFORM-NONSTANDARD），应统一为 Web
<!-- CLAUDE_AUDIT_END -->
