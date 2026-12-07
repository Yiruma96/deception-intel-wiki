---
title: "Web 2025-08 ACHStub_XNZSCHPTIF.svg（Kratos 钓鱼套件残码 + Google DoubleClick 广告开放重定向实样）"
type: sample_analysis
track: 密码框诱导
platform: Web
family: "Kratos-SVG-DoubleClick-Phish"
sha256: 25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad
first_seen: "2025-08-25"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Rockstar 2FA（Storm-1575）OneDrive快捷方式与汽车诱饵AiTM套件.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\25657c170ef416de\\25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad.zip"
attack_surface: ["svg-inline-script-smuggling", "ad-network-open-redirect", "credential-phishing-redirect"]
coercion_mechanisms: ["prefilled-victim-email", "trusted-ad-ecosystem-redirect"]
evasion_techniques: ["custom-affine-hex-obfuscation", "svg-cdata-inline-script", "benign-prose-comment-padding"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Rockstar 2FA（Storm-1575）OneDrive快捷方式与汽车诱饵AiTM套件.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Web 2025-08 ACHStub_XNZSCHPTIF.svg（Kratos 钓鱼套件残码 + Google DoubleClick 广告开放重定向实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad` |
| **原始交付文件名 / 归档** | `ACHStub_XNZSCHPTIF.svg` |
| **归属家族 / 赛道** | `Kratos-SVG-DoubleClick-Phish` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2025-08-25`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `2,293` 字节 |
| **本地落盘路径（永久留存）** | [25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad.svg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/25657c170ef416de/25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad.svg) |
| **本地归档路径** | [25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad.zip) |
| **父级事件档案** | [[[事件] Rockstar 2FA（Storm-1575）OneDrive快捷方式与汽车诱饵AiTM套件]] |

## 2. 核心发现摘要

2025-08-25 捕获的美国 ACH 银行转账回单诱饵 `ACHStub_XNZSCHPTIF.svg`（2,293 字节）。实测逆向其反转+仿射密码 `(parseInt(hex, 16) - 7) / 3` 意外揭露了地下钓鱼套件的内部代号与构建测试桩 **`hxxp://localhost/kratos/panel-test`**；主载荷直接滥用 **Google DoubleClick 广告点击追踪域（`adclick[.]g[.]doubleclick[.]net/pcs/click?xai=...&adurl=...`）**作为高信誉白域名跳板，将受害者重定向至带预填企业邮箱的凭证收割页 `hxxps://0z1[.]irtickli[.]com/oVeNZAkenTon/#Xjessica[.]mason@puffer[.]com`。

## 3. 逆向与静态结构实证

- 仿射密码逆向揭露套件代号：函数 `yoluqo()` 对 `seyuvo` 执行字符串反转、剔除 `[xqzmv]` 噪声字符与 `(hex-7)/3` 仿射逆变换，实测解码出 **`hxxp://localhost/kratos/panel-test`**——确证该 SVG 由名为 `Kratos` 的地下钓鱼生成器自动产出（以非空校验 `if (qoruza)` 作为控制流守卫）。
- 滥用 Google 白域名开放重定向：利用合法 `adclick[.]g[.]doubleclick[.]net` 携带 `adurl=` 参数绕过基于首跳域名信誉的邮件安全网关与防火墙，精准跳转并传递受害者邮箱 `#Xjessica[.]mason@puffer[.]com`。
- AI 生成文学散文注释稀释：文件首尾夹杂无关英文散文 XML 注释（`<!-- He composed a beautiful painting in the woods. -->`、`<!-- A writer created a beautiful painting in the desert. -->`）干扰词袋与哈希聚类。

## 4. 完整诱导与攻击链还原

伪装美国 ACH 银行付款回单的 `.svg` 邮件附件 -> 浏览器打开触发 `application/ecmascript` 内联解码守卫 -> 借 `adclick.g.doubleclick.net` 白域跳转至 `0z1[.]irtickli[.]com` 并通过 URL Fragment 预填目标企业邮箱诱导输入密码。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-SVG-Phishing-Smuggling`, `Web-AdNetwork-Open-Redirect`
- **诱导心理机制**：`us-ach-payment-stub-lure`, `prefilled-corporate-email-phish`
- **对抗逃逸特征**：`google-doubleclick-adurl-redirect`, `reverse-affine-hex-cipher`, `ai-generated-prose-xml-comments`
- **分层落地判定**：`SG` 针对 `.svg` 内含 `application/ecmascript` + `adclick.g.doubleclick.net.*adurl=` 广告参数嵌套跳转规则实施秒级识别；`page-tagger` 递归解包 `adurl=` 落地目标域并校验 URL Fragment 预填邮箱 + 密码框组合；`3B-Agent` 结合散文注释异常与白域跳板行为判定高置信度凭证钓鱼。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — 样本为全明文 SVG/XML（magic 为 `<?xml ve`），内联 ECMAScript、解码函数与外部 URL 全部可见，静态层可直接还原仿射十六进制解码链与重定向目标，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/25657c170ef416de/25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad.svg)

**实证复核摘要**：该样本为 2,293 字节全明文 SVG，以 CDATA 内联 ECMAScript，对字符串执行反转、字符过滤与十六进制仿射还原（(code-7)/3），恢复出经 Google DoubleClick 广告参数（adurl=）掩护的开放重定向链，最终指向 hxxps://0z1[.]irtickli[.]com，且 URL 片段预置了受害者邮箱地址。文件本身不含任何密码输入框（has_pwd_input=false），属凭据钓鱼链中的 HTML/SVG 走私与跳转阶段，真正的凭据采集界面位于证据范围之外的落地页，故不应将其描述为密码框 UI 本体。原 MD 的 `Kratos 钓鱼套件` 家族归属、`ACH 银行转账回单诱饵` 内容叙述与 `Rockstar 2FA/OneDrive` 父级事件均无法在本地字节中验证，需按实测证据重写。

**本地磁盘实测证据锚点**：
- 样本为 2,293 字节明文 SVG（magic 起始 `<?xml ve`），内联 `<script type="application/ecmascript">` 以 CDATA 包裹，`yoluqo()` 解码函数依次执行字符串反转、过滤 `[xqzmv]`、按 `-` 分片后以 `(parseInt(hex,16)-7)/3` 做仿射十六进制还原。
- 解码链路恢复出的外链为 hxxps://0z1[.]irtickli[.]com/oVeNZAkenTon/#Xjessica[.]mason@puffer[.]com，并借道 hxxps://adclick[.]g[.]doubleclick[.]net/pcs/click?...&adurl= 的广告开放重定向参数完成跳转，URL 片段中内嵌一个邮箱地址。
- `has_pwd_input` 为 false，SVG 内不存在密码框或登录表单；脚本尾部将 `qafena.style.display` 置为 `block`，配合预置的 `target="_blank"` 隐藏锚点触发外跳。

**自查纠偏记录（较旧版报告修正项）**：
- 原标题与家族字段声称的 `Kratos 钓鱼套件残码` 在 ground_truth 中无任何明文指纹或 Kratos 字样支撑，属不可在本地字节验证的归因。
- 原 MD 称其为 `美国 ACH 银行转账回单诱饵`，但 SVG 字节内无 ACH/回单相关文案，该诱饵仅来自原始交付文件名 `ACHStub_XNZSCHPTIF.svg`；本地实测文件名为 SHA-256 命名文件，原始名无法在本地取证中核验。
<!-- CLAUDE_AUDIT_END -->
