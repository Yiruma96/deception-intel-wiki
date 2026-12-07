---
title: "Web 2024-12 软连字符 &shy; 与十进制实体拆分绕过凭据钓鱼 HTML（tmpCA68.HtM / P&shy;as&shy;sw&shy;ord 实样）"
type: sample_analysis
track: 密码框诱导
platform: Web
family: "SoftHyphen-Entity-HTML-Phish"
sha256: 5102722bb679241d5097ca150e5f582892d8fb73799e1e47e6fa90027513af68
first_seen: "2024-12-10"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\5102722bb679241d\\5102722bb679241d5097ca150e5f582892d8fb73799e1e47e6fa90027513af68.htm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\5102722bb679241d5097ca150e5f582892d8fb73799e1e47e6fa90027513af68.zip"
attack_surface: ["HTML-credential-form", "compromised-WP-exfil"]
coercion_mechanisms: ["fake-protected-file-lure", "autofocus-password-prompt"]
evasion_techniques: ["soft-hyphen-shy-keyword-split", "decimal-HTML-entity-encoding"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Web 2024-12 软连字符 &shy; 与十进制实体拆分绕过凭据钓鱼 HTML（tmpCA68.HtM / P&shy;as&shy;sw&shy;ord 实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `5102722bb679241d5097ca150e5f582892d8fb73799e1e47e6fa90027513af68` |
| **原始交付文件名 / 归档** | `tmpCA68.HtM` |
| **归属家族 / 赛道** | `SoftHyphen-Entity-HTML-Phish` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2024-12-10`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `118,823` 字节 |
| **本地落盘路径（永久留存）** | [5102722bb679241d5097ca150e5f582892d8fb73799e1e47e6fa90027513af68.htm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/5102722bb679241d/5102722bb679241d5097ca150e5f582892d8fb73799e1e47e6fa90027513af68.htm) |
| **本地归档路径** | [5102722bb679241d5097ca150e5f582892d8fb73799e1e47e6fa90027513af68.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/5102722bb679241d5097ca150e5f582892d8fb73799e1e47e6fa90027513af68.zip) |
| **父级事件档案** | [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |

## 2. 核心发现摘要

2024-12-10 捕获的 116 KB 离线文档凭据钓鱼 HTML（`tmpCA68.HtM`，标题 `m.s - #eufc#`）。该样本极具代表性地采用了**不可见软连字符 `&shy;`（U+00AD）与十进制 HTML 实体混合拆分**来规避纯文本关键词扫描——密码框占位符被拆写为 `...&#110;&#116;&#101;&#114;&#32;P&shy;as&shy;sw&shy;ord`（浏览器视觉渲染仍为完整的 `Enter Password`），按钮文本编码为 `&#86;&#105;&#101;&#119;&#32;&#70;&#105;&#108;&#101;`（`View File`），表单直传被黑 WordPress 站点深层路径 `reciclatgestamayo[.]com/wp-includes/blocks/tag-cloud/man/bizwwi[.]php`。

## 3. 逆向与静态结构实证

- 抗文本匹配微混淆铁证：在 `placeholder` 属性中穿插十进制实体与 `&shy;` 软连字符（`P&shy;as&shy;sw&shy;ord`），令未执行 HTML 实体解码与零宽/软连字符归一化的传统关键词引擎彻底丢失 `Enter Password` 与 `View File` 文本特征。
- 被黑站点深层潜伏外传：将外传脚本 `bizwwi[.]php` 藏匿于合法西班牙站点 WordPress 核心目录 `/wp-includes/blocks/tag-cloud/man/` 下，同时借 `i[.]gyazo[.]com` 图床承载文档预览视觉背景。
- 自动聚焦陷阱：`<input type="password" ... autofocus required>` 配合顶部导航栏仿造云盘阅读器界面，诱使收件人下意识输入办公邮箱密码“查看文件”。

## 4. 完整诱导与攻击链还原

邮件附带伪装加密文档的 `tmpCA68.HtM` -> 本地打开呈现云盘顶部导航与模糊文档预览图，密码框自动获焦显示 `Enter Password` 与 `View File` -> 受害者输入密码后被静默提交至失陷 WordPress 后端 `bizwwi[.]php`。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-Credential-Phishing-Form`, `Web-Compromised-WP-Exfil`
- **诱导心理机制**：`fake-protected-file-view-lure`, `autofocus-password-modal`
- **对抗逃逸特征**：`html-soft-hyphen-shy-keyword-split`, `decimal-html-entity-cta-encoding`, `gyazo-image-hotlink`, `compromised-wp-block-php-exfil`
- **分层落地判定**：`SG` 在扫描 HTML 前必须先执行完整 HTML 实体解码并剔除 `U+00AD`（`&shy;`）与零宽字符，且将出现 `&shy;` 切割 `Password`/`Login` 等敏感词直接视为高置信对抗特征；`page-tagger` 读取浏览器渲染后 DOM 文本完全不受实体与 `&shy;` 影响，直接识别“本地 HTML + 密码框 + 提交至异源 `/wp-includes/*.php`”；`3B-Agent` 实现 100% 识别。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — HTML 明文含 type=password 输入框与提交逻辑及外传域名，静态层可直接提取，含 SG。
- **落盘二进制精确校验**：`SHA-256 = 5102722bb679241d5097ca150e5f582892d8fb73799e1e47e6fa90027513af68` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5102722bb679241d/5102722bb679241d5097ca150e5f582892d8fb73799e1e47e6fa90027513af68.htm)

**实证复核摘要**：该 HTML 通过软连字符 `&shy;` 与十进制实体拆分 password 等关键词，配合假受保护文件页诱导输入凭据；字节级核验确认表单与外传域名，整页可解。

**本地磁盘实测证据锚点**：
- 正文含 `<input id=didd ... type=password name=password placeholder="&#69;...P&shy;as&shy;sw&shy;ord" autofocus required>`，表单直接采集口令
- 外链含图床 hxxps://i[.]gyazo[.]com/d3a1f36450ca824d55e587c68a65de6d[.]png 及疑似外传域 hxxps://www[.]reciclatgestamayo[.]co...
<!-- CLAUDE_AUDIT_END -->
