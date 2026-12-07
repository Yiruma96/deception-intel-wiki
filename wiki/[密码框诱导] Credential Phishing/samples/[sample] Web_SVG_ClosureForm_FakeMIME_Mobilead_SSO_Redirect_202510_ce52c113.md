---
title: "Web 2025-10 closure form.svg（伪造随机 MIME 类型 + 双层 Base64 + 越南 SSO 开放重定向钓鱼实样）"
type: sample_analysis
track: 密码框诱导
platform: Web
family: "SVG-FakeMIME-OpenRedirect-Phish"
sha256: ce52c1135d67b4c0a27835f54bebd2aa5ac42b6b0dc18271bd61535c84a10ae5
first_seen: "2025-10-20"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Greatness 面向M365的API代理与模糊文档诱饵AiTM钓鱼套件.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ce52c1135d67b4c0\\ce52c1135d67b4c0a27835f54bebd2aa5ac42b6b0dc18271bd61535c84a10ae5.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\ce52c1135d67b4c0a27835f54bebd2aa5ac42b6b0dc18271bd61535c84a10ae5.zip"
attack_surface: ["SVG-open-redirect", "SSO-abuse"]
coercion_mechanisms: ["business-form-lure"]
evasion_techniques: ["fake-MIME-data-URI", "double-base64"]
solvable_layers: ["page-tagger", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Greatness 面向M365的API代理与模糊文档诱饵AiTM钓鱼套件.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Web 2025-10 closure form.svg（伪造随机 MIME 类型 + 双层 Base64 + 越南 SSO 开放重定向钓鱼实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `ce52c1135d67b4c0a27835f54bebd2aa5ac42b6b0dc18271bd61535c84a10ae5` |
| **原始交付文件名 / 归档** | `closure form.svg` |
| **归属家族 / 赛道** | `SVG-FakeMIME-OpenRedirect-Phish` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2025-10-20`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,071` 字节 |
| **本地落盘路径（永久留存）** | [ce52c1135d67b4c0a27835f54bebd2aa5ac42b6b0dc18271bd61535c84a10ae5.svg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ce52c1135d67b4c0/ce52c1135d67b4c0a27835f54bebd2aa5ac42b6b0dc18271bd61535c84a10ae5.svg) |
| **本地归档路径** | [ce52c1135d67b4c0a27835f54bebd2aa5ac42b6b0dc18271bd61535c84a10ae5.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ce52c1135d67b4c0a27835f54bebd2aa5ac42b6b0dc18271bd61535c84a10ae5.zip) |
| **父级事件档案** | [[[事件] Greatness 面向M365的API代理与模糊文档诱饵AiTM钓鱼套件]] |

## 2. 核心发现摘要

2025-10-20 捕获的 1,071 字节精巧钓鱼载荷 `closure form.svg`（`ce52c113`），集成四大前沿 SVG 逃逸手法：（1）用透明 `<linearGradient>`、`opacity="0"` 矩形/椭圆与 `rgba(0,0,0,0)` 多边形伪造合法矢量图结构；（2）将执行脚本藏于**伪造随机 MIME 类型**的 `xlink:href="data:parasol9350/lawmaker5448;base64,..."`；（3）内嵌双层 Base64 与邮件群发模板宏 `##BASE64_MAIL3##`；（4）借助越南合法站点的 SSO 开放重定向（**`hxxps://mobilead[.]vn/sso/s?url=...`**）跳板至智利被黑域名 **`hxxps://cmdesmeralda[.]cl/wurycmz/1fchnwb/imn1uwl/l/l/#D`** 凭证钓鱼页。

## 3. 逆向与静态结构实证

- 伪造随机 MIME 数据 URI：`<script type="text/javascript" xlink:href="data:parasol9350/lawmaker5448;base64,...">`，利用浏览器忽略 `data:` 伪 MIME 仍按 `type="text/javascript"` 执行的解析宽容度，绕过仅匹配 `data:text/javascript` 的安全网关。
- 双层 Base64 与模板宏拼接：首层解码得 `window.location.href = atob("aHR0...") + feather8479`，其中 `feather8479 = '##BASE64_MAIL3##'`（钓鱼群发平台替换受害者 Base64 邮箱的宏槽位），二次解码直指 `mobilead[.]vn/sso/s?url=https%3A%2F%2Fcmdesmeralda%2Ecl%2F...%23D`。
- 全透明矢量噪声垫片：内含 `<rect opacity="0"/>`、`<circle fill="transparent"/>`、`<polygon fill="rgba(0,0,0,0)"/>`、`<g opacity="0">`，用于欺骗统计 SVG 图形节点数/文本比的静态分类器。

## 4. 完整诱导与攻击链还原

业务邮件发送 `closure form.svg`（发信引擎自动填充受害者 Base64 邮箱宏）-> 浏览器解析无画面纯透明 SVG 并静默执行伪 MIME `data:` 脚本 -> 经 `mobilead[.]vn` SSO 开放重定向跳板至 `cmdesmeralda[.]cl` 预填邮箱登录钓鱼页。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-SVG-Phishing-Smuggling`, `Web-SSO-Open-Redirect`
- **诱导心理机制**：`closure-form-business-lure`, `email-prefill-macro-personalization`
- **对抗逃逸特征**：`fake-random-mime-data-uri`, `double-base64-script-payload`, `transparent-vector-padding`, `legitimate-sso-open-redirect`
- **分层落地判定**：`SG` 针对 `.svg` 内 `<script xlink:href="data:*;base64,...">`（无论 MIME 字符串为何）与全透明几何噪声比（`opacity=0`/`transparent` 占比 100%）直接判黑；`page-tagger` 结合多跳 `sso?url=` 开放重定向与落地密码表单实时拦截；`3B-Agent` 关联邮件附件零渲染自动外跳特征阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, 3B-Agent` — SVG 无登录框且跳转地址双层编码，SG 无法直接命中，需解码并结合终局页面判定。
- **落盘二进制精确校验**：`SHA-256 = ce52c1135d67b4c0a27835f54bebd2aa5ac42b6b0dc18271bd61535c84a10ae5` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ce52c1135d67b4c0/ce52c1135d67b4c0a27835f54bebd2aa5ac42b6b0dc18271bd61535c84a10ae5.svg)

**实证复核摘要**：1071 字节 SVG 以伪随机 MIME 的 data URI 承载双层 Base64 脚本，最终经越南 SSO 开放重定向进入钓鱼链；样本内无登录框，结论限于脚本解码与重定向行为。

**本地磁盘实测证据锚点**：
- SVG 使用 data:parasol9350/lawmaker5448 伪 MIME 承载 Base64 脚本，解码后外层为 window.location.href 赋值，内层指向 hxxps://mobilead[.]vn/sso/s?url=... 开放重定向链。
- 文件 1071 字节、printable_ratio=1[.]0，含全透明渐变/矢量填充与 SHA-256 校验一致。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth.urls 为空，跳转 URL 藏于双层 Base64 与伪 MIME data URI 中，需解码获取。
<!-- CLAUDE_AUDIT_END -->
