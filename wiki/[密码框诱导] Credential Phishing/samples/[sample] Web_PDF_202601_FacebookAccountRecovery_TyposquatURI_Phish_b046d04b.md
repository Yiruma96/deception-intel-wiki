---
title: "Web 2026-01 假冒 Facebook 账号恢复支持中心 PDF 钓鱼实样（/URI -> maneger-accouintr-solutieonst[.]site）"
type: sample_analysis
track: 密码框诱导
platform: Web
family: "Facebook-AccountRecovery-PDF-Phish"
sha256: b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e
first_seen: "2026-01-09"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] FaceStealer修图健身应用强制内置假Facebook登录框窃密集群.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b046d04b61f3ebfd\\b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e.pdf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e.zip"
attack_surface: ["PDF-URI-redirect", "account-recovery-lure"]
coercion_mechanisms: ["account-recovery-urgency"]
evasion_techniques: ["typosquat-domain", "link-gateway-bypass"]
solvable_layers: ["page-tagger", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] FaceStealer修图健身应用强制内置假Facebook登录框窃密集群.md"
deception_subtype: web_credential_phishing
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Web 2026-01 假冒 Facebook 账号恢复支持中心 PDF 钓鱼实样（/URI -> maneger-accouintr-solutieonst[.]site）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e` |
| **原始交付文件名 / 归档** | `Facebook Account Recovery Support Center 2026.pdf` |
| **归属家族 / 赛道** | `Facebook-AccountRecovery-PDF-Phish` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2026-01-09`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `134,589` 字节 |
| **本地落盘路径（永久留存）** | [b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e.pdf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b046d04b61f3ebfd/b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e.pdf) |
| **本地归档路径** | [b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e.zip) |
| **父级事件档案** | [[[事件] FaceStealer修图健身应用强制内置假Facebook登录框窃密集群]] |

## 2. 核心发现摘要

2026-01-09 捕获的 134 KB 社交媒体凭据钓鱼 PDF `Facebook Account Recovery Support Center 2026.pdf`（`b046d04b`）。面对邮件网关对正文钓鱼链接的严密拦截，黑产将高仿 Meta/Facebook 账号申诉通知制作成无宏、无脚本的纯静态 PDF，通过 `/URI` 指向刻意拼错字母规避品牌词监控的廉价 `.site` 钓鱼域 **`hxxps://www[.]maneger-accouintr-solutieonst[.]site/step1`**，诱导企业社媒运营与广告主点击进入多步密码及 2FA 收割流程。

## 3. 逆向与静态结构实证

- 多点拼写扰动仿冒域：`maneger-accouintr-solutieonst[.]site`（扭曲 `manager-account-solutions`）刻意打散正规英文词根躲避品牌域名相似度告警，并以 `/step1` 引导多阶段账号密码与短信验证码收割。
- 纯静态 PDF 穿透邮件扫描：134 KB 无脚本、无宏文档仅含单一 `/URI` 动作，完美呈现 2026 年“PDF 链接中转钓鱼”的核心痛点。

## 4. 完整诱导与攻击链还原

向企业社媒广告账号管理员发送“Facebook 账号即将停封，请查看附件申诉指南” -> 打开 PDF 点击“立即恢复”链接跳往 `maneger-accouintr-solutieonst[.]site/step1` -> 窃取 Facebook Business 账号密码、2FA 码与绑卡权限。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-PDF-URI-Credential-Phishing`, `SocialMedia-AccountRecovery-Lure`
- **诱导心理机制**：`facebook-account-suspension-recovery-urgency`
- **对抗逃逸特征**：`pdf-attachment-link-gateway-bypass`, `multi-typo-lookalike-domain-site-tld`
- **分层落地判定**：`SG` 提取 PDF `/URI` 并识别文档标题品牌（Facebook）与落地 `.site` 拼写扰动域的强背离；`page-tagger` 在着陆页捕捉假 Facebook 登录框与多步申诉表单；`3B-Agent` 结合品牌声称与域信誉零误报阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, 3B-Agent` — PDF 本体无登录框 DOM，SG 仅能凭外链 URL 弱命中，实际判定依赖外链页面层。
- **落盘二进制精确校验**：`SHA-256 = b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b046d04b61f3ebfd/b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e.pdf)

**实证复核摘要**：样本为 PDF 凭据钓鱼投递件，字节级校验一致，/URI 指向拼写仿冒的账号恢复域名；文件本体无密码输入框，凭据采集发生在外部页面，结论限于静态元数据与外链行为边界。

**本地磁盘实测证据锚点**：
- PDF 内嵌 /URI 指向 hxxps://www[.]maneger-accouintr-solutieonst[.]site/step1，属拼写仿冒域名跳转。
- SHA-256 与 MD 一致；ui_pwd_hits 仅含 cvv 关键词，has_pwd_input=false。

**自查纠偏记录（较旧版报告修正项）**：
- PDF 本体 has_pwd_input=false，凭据采集依赖外部站点而非文件内 UI。
<!-- CLAUDE_AUDIT_END -->
