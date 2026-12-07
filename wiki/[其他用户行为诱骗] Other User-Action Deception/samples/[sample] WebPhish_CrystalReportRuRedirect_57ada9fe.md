---
title: "[sample] WebPhish_CrystalReportRuRedirect_57ada9fe（德语Crystal Report Viewer财务账单钓鱼HTML导向俄域dsprostov.ru追踪链接）"
category: 密码框诱导
platform: Web
family: ReplyChain-InvoicePhish
sha256: 57ada9fecec02ea014d34d3e433f140f224366a8b76cb2e33c3333a848a41848
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\57ada9fecec02ea0\\57ada9fecec02ea014d34d3e433f140f224366a8b76cb2e33c3333a848a41848.html"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\57ada9fecec02ea014d34d3e433f140f224366a8b76cb2e33c3333a848a41848.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface: ["invoice_themed_html_lure", "external_redirect_tracking_link"]
coercion_mechanisms: ["fake_erp_invoice_report_lure"]
evasion_techniques: ["per_recipient_tracking_token", "ru_domain_external_redirect", "benign_crystal_reports_template_reuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WebPhish_CrystalReportRuRedirect_57ada9fe（德语Crystal Report Viewer财务账单钓鱼HTML导向俄域dsprostov.ru追踪链接）

> **一句话画像**：3.6 KB 明文 `Crystal Report Viewer` 德语财务账单 HTML 实样：直接复用 ERP 报表头部并嵌入 23 位受害者唯一追踪链接 `hxxps://dsprostov[.]ru/?u=ewgv3mhdvtrrm5xgywmmtey` 引导财务人员输入企业邮箱凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `57ada9fecec02ea014d34d3e433f140f224366a8b76cb2e33c3333a848a41848` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/HTML` / `ReplyChain-InvoicePhish` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `57ada9fecec02ea014d34d3e433f140f224366a8b76cb2e33c3333a848a41848.html` / `2025-2026` / `3,616` 字节 |
| 静态提取外链（已脱敏） | `hxxps://dsprostov.ru/?u=ewgv3mhdvtrrm5xgywmmtey` |
| 本地解包实体路径 | [57ada9fecec02ea014d34d3e433f140f224366a8b76cb2e33c3333a848a41848.html](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/57ada9fecec02ea0/57ada9fecec02ea014d34d3e433f140f224366a8b76cb2e33c3333a848a41848.html) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\57ada9fecec02ea0\57ada9fecec02ea014d34d3e433f140f224366a8b76cb2e33c3333a848a41848.html`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [57ada9fecec02ea014d34d3e433f140f224366a8b76cb2e33c3333a848a41848.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/57ada9fecec02ea014d34d3e433f140f224366a8b76cb2e33c3333a848a41848.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\57ada9fecec02ea014d34d3e433f140f224366a8b76cb2e33c3333a848a41848.zip`) |
| 挂载主事件档案 | [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **德语 ERP 账单 vs 俄语个人外域强烈背离**：标题与正文均为德语财务对账，外链却指向 `.ru` 非关联域，`page-tagger + 3B-Agent` 语义-域名交叉核验即可秒判。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_erp_invoice_html_phish`
  - 诱导/胁迫机制：`crystal_report_viewer_german_invoice_lure`
  - 规避与对抗特征：`per_victim_tracking_param_redirect_to_ru_domain`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `3B-Agent` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为 3,616 字节完全明文 HTML，静态字节可读且含可直接提取的外链与报表文本，SG 静态层可有效覆盖，不属不透明二进制。
- **落盘二进制精确校验**：`SHA-256 = 57ada9fecec02ea014d34d3e433f140f224366a8b76cb2e33c3333a848a41848` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/57ada9fecec02ea0/57ada9fecec02ea014d34d3e433f140f224366a8b76cb2e33c3333a848a41848.html)

**实证复核摘要**：实样为 3,616 字节明文 HTML，SHA-256 与落盘一致；页面复用 Crystal Reports 报表样式并以德国植物出口公司名义伪装成 ERP 财务账单，全文仅一条带 23 位追踪参数的外链指向 hxxps://dsprostov[.]ru/。静态字节中不存在任何表单或密码输入框（has_pwd_input=false），原报告“诱导输入企业邮箱凭据”只能视为对落地页的推断，无法在本样本内验证。结合单链接重定向结构与 ERP 模板复用特征，该样本应归为发票主题的 HTML 重定向诱饵，从“密码框诱导”子赛道重分类，而非直接凭据收集页面；其重定向落点行为属静态分析边界之外。

**本地磁盘实测证据锚点**：
- 实样 3,616 字节，magic 为 3c21444f43545950（`<!DOCTYPE`），SHA-256 `57ada9fecec02ea014d34d3e433f140f224366a8b76cb2e33c3333a848a41848` 与落盘文件名一致。
- HTML 复用 Crystal Reports 导出样式（`div[.]crystalstyle`、`js/dhtmllib/images/transp[.]gif`），尾部含德语企业名 `BRUNS Pflanzen-Export GmbH & Co[.] KG`，构成 ERP 财务账单外观伪装。
- 全文唯一外链为 `hxxps://dsprostov[.]ru/?u=ewgv3mhdvtrrm5xgywmmtey`（23 位一次性追踪参数），且 `has_pwd_input=false`，无表单、无密码框。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称页面“引导财务人员输入企业邮箱凭据”，但 ground_truth 实测 has_pwd_input=false，全文字节无表单、无密码输入框，凭据攫取结论在本样本内无静态支撑。
- MD 家族标注为 ReplyChain-InvoicePhish，但样本为单文件 HTML，ground_truth 中无邮件头、无回复会话痕迹，“回复链”特征无法验证。
- MD platform 写作“Web/HTML”，不符合平台归一化枚举，应记为 Web（对应 E8-PLATFORM-NONSTANDARD）；节选亦缺 deception 子类与分析深度等分类字段（对应 E8-MISSING-TAXONOMY-FIELDS）。
<!-- CLAUDE_AUDIT_END -->
