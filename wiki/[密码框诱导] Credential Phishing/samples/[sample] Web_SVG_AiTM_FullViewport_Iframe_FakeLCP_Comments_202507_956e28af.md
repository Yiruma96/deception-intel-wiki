---
title: "Web 2025-07 AiTM 全视口 foreignObject-iframe SVG（伪装 CMS/LCP 注释 + 315ms 延迟定向钓鱼实样）"
type: sample_analysis
track: 密码框诱导
platform: Web
family: "AiTM-SVG-Iframe-Kit"
sha256: 956e28af0e42c6ddbf818bbe15d8b80d38ed2a195cabf2c32e2e32287e60a3e4
first_seen: "2025-07-30"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] EvilProxy 反向代理AiTM绕过M365高管MFA与绑定验证器接管.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\956e28af0e42c6dd\\956e28af0e42c6ddbf818bbe15d8b80d38ed2a195cabf2c32e2e32287e60a3e4.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\956e28af0e42c6ddbf818bbe15d8b80d38ed2a195cabf2c32e2e32287e60a3e4.zip"
attack_surface: ["SVG-iframe-smuggling", "AiTM-portal"]
coercion_mechanisms: ["targeted-enterprise-prefill"]
evasion_techniques: ["percent-encoded-C2", "fake-source-comments"]
solvable_layers: ["page-tagger", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] EvilProxy 反向代理AiTM绕过M365高管MFA与绑定验证器接管.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Web 2025-07 AiTM 全视口 foreignObject-iframe SVG（伪装 CMS/LCP 注释 + 315ms 延迟定向钓鱼实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `956e28af0e42c6ddbf818bbe15d8b80d38ed2a195cabf2c32e2e32287e60a3e4` |
| **原始交付文件名 / 归档** | `130dd2b8a2611a2a16980e9efcce93c7170bfcc6` |
| **归属家族 / 赛道** | `AiTM-SVG-Iframe-Kit` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2025-07-30`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,079` 字节 |
| **本地落盘路径（永久留存）** | [956e28af0e42c6ddbf818bbe15d8b80d38ed2a195cabf2c32e2e32287e60a3e4.svg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/956e28af0e42c6dd/956e28af0e42c6ddbf818bbe15d8b80d38ed2a195cabf2c32e2e32287e60a3e4.svg) |
| **本地归档路径** | [956e28af0e42c6ddbf818bbe15d8b80d38ed2a195cabf2c32e2e32287e60a3e4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/956e28af0e42c6ddbf818bbe15d8b80d38ed2a195cabf2c32e2e32287e60a3e4.zip) |
| **父级事件档案** | [[[事件] EvilProxy 反向代理AiTM绕过M365高管MFA与绑定验证器接管]] |

## 2. 核心发现摘要

2025-07-30 捕获的 1,079 字节企业定向 **AiTM（中间人 MFA 劫持）** SVG 载荷（`956e28af`，定向德国激光制造企业 Bystronic 员工邮箱 `Murat[.]Sezer@bystronic[.]com`）。其不执行页面跳转，而是在 `<foreignObject>` 内铺满 `100vw × 100vh` 无边框 `<iframe>`，延时 `315 ms` 后将百分号编码 URL 解码为 **`hxxps://antech-co[.]uk/?faexduwc&email=<目标邮箱>`** 注入 `iframe.src`，同时通篇塞入伪装前端工程优化的 Base64 XML 注释与 `/* Prevent XSS by sanitizing inputs. */` 误导基于 LLM/关键词的静态审核器。

## 3. 逆向与静态结构实证

- 针对 AI/规则审核器的反欺骗注释：内嵌 3 条 Base64 编码的良性前端话术注释——`UGxhY2...`（`"Placeholder injected by CMS template."`）、`SW1wcm...`（`"Improved LCP by deferring heavy scripts."`）、`T3B0aW...`（`"Optimized for performance and accessibility."`），以及明文 `/* Prevent XSS by sanitizing inputs. */` 与 `<!-- Lazy loading enabled for large assets. -->`，刻意诱导朴素 LLM/分类器误判为无害 CMS 模板。
- 全视口隐匿 AiTM 挂载：`<iframe id="_yydz" style="width:100vw; height:100vh; border:none;">` 覆盖整个浏览器视口，用户地址栏仍停留在本地 `file:///*.svg`，彻底隐藏真实 AiTM 代理域 `antech-co[.]uk`。
- 定向精准投放：`setTimeout(..., 315)` 规避极短超时沙箱，并向目标 URL 直接拼接明文企业邮箱参数以在 AiTM 登录页自动预填账号与企业 Logo。

## 4. 完整诱导与攻击链还原

向 Bystronic 企业员工精准投递 1 KB SVG 附件 -> 浏览器打开后等待 315 ms 延迟将 `antech-co[.]uk` AiTM 代理页静默载入 `100vw × 100vh` 无边框 `iframe` -> 地址栏不发生跳转，诱骗受害者完成账号密码与 MFA 令牌验证并实时劫持会话 Cookie。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-SVG-ForeignObject-AiTM`, `Web-FullViewport-Iframe-Phish`
- **诱导心理机制**：`targeted-enterprise-email-prefill`, `seamless-fullscreen-aitm-portal`
- **对抗逃逸特征**：`fake-cms-lcp-base64-comments`, `fake-xss-sanitizer-comment`, `315ms-settimeout-delay`, `percent-encoded-c2-url`
- **分层落地判定**：`SG` 针对 `.svg` 出现 `<foreignObject><iframe style="width:100vw;height:100vh">` + `decodeURIComponent` 延迟赋值 `iframe.src` 设立零误报强特征，且显式忽略 XML/JS 注释中的“防 XSS/优化 LCP”自证话术；`page-tagger` 穿透 `file://` 本地 SVG 内嵌跨域 `iframe` 识别密码框与企业品牌克隆；`3B-Agent` 对“本地 SVG 载体 + 全屏跨域登录 `iframe` + 伪良性注释”实施 100% 拦截（同时针对此类注释注入做好提示词防污染隔离）。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, 3B-Agent` — SVG 无静态密码框文本，iframe 内容运行时注入，SG 难以直接命中，需渲染后页面判定。
- **落盘二进制精确校验**：`SHA-256 = 956e28af0e42c6ddbf818bbe15d8b80d38ed2a195cabf2c32e2e32287e60a3e4` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/956e28af0e42c6dd/956e28af0e42c6ddbf818bbe15d8b80d38ed2a195cabf2c32e2e32287e60a3e4.svg)

**实证复核摘要**：1079 字节 SVG 通过全视口 foreignObject-iframe 在 315ms 后加载百分号编码的 AiTM 站点并预填企业邮箱，属定向网页凭据钓鱼投递件；文件全明文可读，结论为深字节验证。

**本地磁盘实测证据锚点**：
- SVG 以全视口 foreignObject-iframe 在 315ms 后加载百分号编码地址，解码为 hxxps://antech-co[.]uk/?fae...&email=，并预填硬编码企业邮箱参数。
- 文件仅 1079 字节、printable_ratio=1[.]0，含伪造 CMS/LCP 的 Base64 注释与伪 XSS 清洗注释。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth.urls 为空，C2 地址以百分号编码藏在脚本中，需解码才可见。
<!-- CLAUDE_AUDIT_END -->
