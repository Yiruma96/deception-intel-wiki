---
title: "Web 2025-03 Receipt_.svg 凭据钓鱼（Kratos 套件隐藏锚点 + 仿 Azure SharePoint 预填企业邮箱实样）"
type: sample_analysis
track: 密码框诱导
platform: Web
family: "Kratos-SVG-SharePoint-Phish"
sha256: fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477
first_seen: "2025-03-05"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\fa0f8f2150a17dc9\\fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477.zip"
attack_surface: ["SVG-script-redirect-smuggling", "SharePoint-brand-impersonation"]
coercion_mechanisms: ["payment-receipt-lure", "prefilled-corporate-email-fragment"]
evasion_techniques: ["obfuscated-decoder-function", "hidden-anchor-display-toggle", "ai-generated-filler-comments"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Web 2025-03 Receipt_.svg 凭据钓鱼（Kratos 套件隐藏锚点 + 仿 Azure SharePoint 预填企业邮箱实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477` |
| **原始交付文件名 / 归档** | `Receipt_.svg` |
| **归属家族 / 赛道** | `Kratos-SVG-SharePoint-Phish` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2025-03-05`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,307` 字节 |
| **本地落盘路径（永久留存）** | [fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477.svg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/fa0f8f2150a17dc9/fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477.svg) |
| **本地归档路径** | [fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477.zip) |
| **父级事件档案** | [[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]] |

## 2. 核心发现摘要

2025-03-05 捕获的 1,307 字节收据诱饵 `Receipt_.svg`（`fa0f8f21`），与 Wave 37 五个月后的 `ACHStub_XNZSCHPTIF.svg`（`25657c17`）直接实证了 **`Kratos` SVG 钓鱼套件横跨 2025 年 3 月至 8 月的长期演进**：共享完全相同的 `yoluqo()` 解码守卫、隐藏元素 `<a id="xicebi" style="display:none;">` 及相同英文散文注释（`He composed a beautiful painting in the woods.`），早期本版直接向隐藏锚点写入高仿微软共享文档子域 **`hxxps://azsharepointonlinem[.]faxstoragepro[.]com/MAZRA#jjimenez@perustn[.]com`**（后期 8 月版升级叠加 Google DoubleClick 开放重定向跳板）。

## 3. 逆向与静态结构实证

- 跨半年 Kratos 套件代际演进铁证：3 月版 `fa0f8f21` 直连仿冒子域 `azsharepointonlinem[.]faxstoragepro[.]com` 并借 Fragment 预填目标邮箱 `#jjimenez@perustn[.]com`；8 月版 `25657c17` 则在相同 `xicebi`/`yoluqo` 框架外再套一层 `adclick.g.doubleclick.net` 白域重定向。

## 4. 完整诱导与攻击链还原

以付款收据 `Receipt_.svg` 发送给企业员工 -> 浏览器打开运行 `yoluqo` 守卫激活全屏隐藏链接跳往假 Azure SharePoint 在线文档登录页并自动预填企业邮箱 -> 诱输 M365 密码。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-SVG-Phishing-Smuggling`, `Web-SharePoint-Brand-Impersonation`
- **诱导心理机制**：`payment-receipt-svg-lure`, `prefilled-corporate-email-fragment`
- **对抗逃逸特征**：`kratos-kit-yoluqo-affine-guard`, `hidden-anchor-display-toggle`, `ai-prose-xml-comments`, `sharepoint-subdomain-spoofing`
- **分层落地判定**：`SG` 针对 `.svg` 内含 `application/ecmascript` + `style="display:none;"` 锚点动态赋 `href` + `#<email>` 预填特征一举覆盖整个 `Kratos` 半年多代变种；`page-tagger` 识别假 SharePoint 登录框。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — 样本为 1,307 字节明文 SVG，脚本、隐藏锚点与外联域名均可静态完整解析，无加密、加壳或编译期不透明边界，因此 SG 静态层能够覆盖其重定向逻辑。
- **落盘二进制精确校验**：`SHA-256 = fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fa0f8f2150a17dc9/fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477.svg)

**实证复核摘要**：该样本是 1,307 字节的明文 SVG 走私投递器，不是终端可执行体：其内嵌 ECMAScript 经反转、字符剔除与仿射解码后，使隐藏锚点 xicebi 指向仿 Azure SharePoint 域名，并携带 #jjimenez@perustn[.]com 邮箱片段，形成「点击即跳转+预填」的鱼叉式引导；XML 注释中夹带 AI 生成散文化文本，用于规避内容检测。样本本体 has_pwd_input=false，不含密码框或登录表单，真实凭据采集位于外部落地页，静态层能够完整证实的仅有重定向链路、品牌仿冒与混淆解码机制，落地页的凭据窃取实现已超出本样本的字节边界。

**本地磁盘实测证据锚点**：
- 全文 1,307 字节明文 SVG，<script type="application/ecmascript"> 内嵌 yoluqo() 解码链：字符串反转后剔除 xqzmv 字符，再按 (parseInt(hex,16)-7)/3 做仿射映射还原输出，字节级可完整解析。
- 隐藏锚点 <a id="xicebi" href="" style="display:none"> 在脚本执行后被赋值为 hxxps://azsharepointonlinem[.]faxstoragepro[.]com/MAZRA#jjimenez@perustn[.]com，并切换为 display:block，借 URL 片段预填企业邮箱，实现仿 Azure SharePoint 的点击跳转诱导。
- 样本字节内 has_pwd_input=false，不含任何表单或密码控件；两处 XML 注释为 AI 生成式散文化英文（woods/desert 绘画句式），构成文本层规避尝试。

**自查纠偏记录（较旧版报告修正项）**：
- 定性边界偏差：ground_truth 记录 has_pwd_input=false，SVG 字节内无任何密码输入框或登录表单；凭据采集实际发生在外部落地页，而原 MD 未写明「样本本体仅为重定向投递器」这一定位层级。
- 家族归属「Kratos 套件」仅由 yoluqo/riqufo/wijuro/wakili 等混淆函数命名推断，ground_truth 中不存在可直接佐证 Kratos 品牌的明文串。
- Wave 42/Wave 37 波次、父级事件档案与原始交付名 Receipt_.svg 均属原报告自述元数据：ground_truth 的 file_name 为哈希名，且 SVG 正文无 Receipt 字样，因此无法由本地字节复核。
<!-- CLAUDE_AUDIT_END -->
