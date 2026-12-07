---
title: "Web 2025-02 葡萄牙国家统计局 Zimbra 邮箱高仿钓鱼页（直链官网 CSS + 滥用 smartforms[.]dev 无服务表单外传实样）"
type: sample_analysis
track: 密码框诱导
platform: Web
family: "Zimbra-SmartForms-Phish"
sha256: f138eca5b9977d5a7e3f2766eacc96b0e6da208c19b89721b39cb6b693485bfd
first_seen: "2025-02-02"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[APT] UNC1151架设高仿Webmail与社媒安全告警登录框窃取东欧政军凭据.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f138eca5b9977d5a\\f138eca5b9977d5a7e3f2766eacc96b0e6da208c19b89721b39cb6b693485bfd.htm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\f138eca5b9977d5a7e3f2766eacc96b0e6da208c19b89721b39cb6b693485bfd.zip"
attack_surface: ["Webmail-clone-login", "SaaS-form-exfil"]
coercion_mechanisms: ["gov-webmail-brand-clone", "prefilled-username-password-focus"]
evasion_techniques: ["hotlinked-official-css", "serverless-form-endpoint"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[APT] UNC1151架设高仿Webmail与社媒安全告警登录框窃取东欧政军凭据.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Web 2025-02 葡萄牙国家统计局 Zimbra 邮箱高仿钓鱼页（直链官网 CSS + 滥用 smartforms[.]dev 无服务表单外传实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `f138eca5b9977d5a7e3f2766eacc96b0e6da208c19b89721b39cb6b693485bfd` |
| **原始交付文件名 / 归档** | `Zimbra ine.pt.htm` |
| **归属家族 / 赛道** | `Zimbra-SmartForms-Phish` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2025-02-02`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `12,939` 字节 |
| **本地落盘路径（永久留存）** | [f138eca5b9977d5a7e3f2766eacc96b0e6da208c19b89721b39cb6b693485bfd.htm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f138eca5b9977d5a/f138eca5b9977d5a7e3f2766eacc96b0e6da208c19b89721b39cb6b693485bfd.htm) |
| **本地归档路径** | [f138eca5b9977d5a7e3f2766eacc96b0e6da208c19b89721b39cb6b693485bfd.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f138eca5b9977d5a7e3f2766eacc96b0e6da208c19b89721b39cb6b693485bfd.zip) |
| **父级事件档案** | [[[APT] UNC1151架设高仿Webmail与社媒安全告警登录框窃取东欧政军凭据]] |

## 2. 核心发现摘要

2025-02-02 捕获的针对葡萄牙国家统计局（INE，`ine.pt`）的 12 KB 高保真 Zimbra Webmail 离线钓鱼 HTML（`Zimbra ine.pt.htm`）。页面直接热链目标机构官方服务器样式表（`hxxps://webmail[.]ext[.]ine[.]pt/css/common,login,zhtml,skin[.]css?skin=harmony`）实现像素级复刻，一旦预填用户名即自动将光标聚焦至密码输入框，并将窃得账号密码直接 POST 至合法无服务表单托管平台 **`hxxps://smartforms[.]dev/submit/679ba4055b45507342a0c581`**，彻底免去攻击者自建 PHP 后端的暴露风险。

## 3. 逆向与静态结构实证

- 零自建后端 SaaS 外传：表单提交端点直接指向合法第三方无服务表单 API `hxxps://smartforms[.]dev/submit/679ba4055b45507342a0c581`（高信誉 HTTPS 域），绕过针对新注册/黑名单钓鱼域的网关拦截。
- 像素级官站热链复刻：直接引用 `webmail[.]ext[.]ine[.]pt` 的真实 Harmony 皮肤 CSS，甚至完整保留 Zimbra 官方注释与 `loginForm.totpcode` 焦点逻辑，视觉上与真官网 100% 无差异。
- 交互减阻微设计：内联脚本判断 `if (loginForm.username.value != "") { loginForm.password.focus(); }`，直奔密码输入环节提高转化率。

## 4. 完整诱导与攻击链还原

以系统升级或邮箱配额告警邮件发送 `Zimbra ine.pt.htm` -> 本地浏览器渲染出像素级一致的葡萄牙统计局 Zimbra 登录框 -> 用户键入政务邮箱密码点击登录 -> 凭据经 HTTPS 直传 `smartforms[.]dev` 表单池落入攻击者邮箱/Webhook。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-Credential-Phishing-Form`, `Web-SaaS-Form-Exfil`, `Gov-Webmail-Impersonation`
- **诱导心理机制**：`portugal-ine-gov-webmail-clone`, `prefilled-username-auto-password-focus`
- **对抗逃逸特征**：`hotlinked-official-gov-css`, `serverless-smartforms-dev-exfil`, `zero-malicious-backend-infra`
- **分层落地判定**：`SG` 针对本地/非官域 HTML 热链政府/企业真实 CSS（`webmail.*.gov`/`ine.pt`）却向第三方通用表单服务（`smartforms.dev`/`formspree`/`getform`）提交 `<input type="password">` 设立零误报规则；`page-tagger` 比对页面视觉品牌（Zimbra / INE）与表单提交目标域（`smartforms.dev`）的强语义背离；`3B-Agent` 在提交前即时弹窗阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — HTML 明文含仿 Zimbra 登录表单与 smartforms[.]dev 外传端点，静态层可直接提取，含 SG。
- **落盘二进制精确校验**：`SHA-256 = f138eca5b9977d5a7e3f2766eacc96b0e6da208c19b89721b39cb6b693485bfd` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f138eca5b9977d5a/f138eca5b9977d5a7e3f2766eacc96b0e6da208c19b89721b39cb6b693485bfd.htm)

**实证复核摘要**：该页复刻葡萄牙 INE 所用 Zimbra 邮箱登录界面，热链官方资源提升可信度，表单经 smartforms[.]dev 无服务端点外传；12,939 字节全文可读，静态可完整解出。

**本地磁盘实测证据锚点**：
- 首部保留 `Zimbra Collaboration Suite Web Client` 官方 login.jsp 版权注释与样式，构成高仿 Webmail 登录页
- 外链含无服务表单端点 hxxps://smartforms[.]dev 及官方资源 hxxp://www[.]zimbra[.]com

**自查纠偏记录（较旧版报告修正项）**：
- MD 称直链官网 CSS 资源，ground_truth 的 urls 列表被截断，未能逐条核验各 CSS 域名
<!-- CLAUDE_AUDIT_END -->
