---
title: "[sample] WebPhish_TelegramUrgence_a929f313（高仿Telegram法国应急通告频道钓鱼落地页）"
category: 密码框诱导
platform: Web
family: TelegramChannelPhish
sha256: a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87
first_seen: 2026-11-28
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 高仿Telegram紧急通知频道预览页与第三方登录门户分流窃取账号会话.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a929f313dfcde658\\a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87.zip"
attack_surface: ["telegram_brand_impersonation", "preview_page_lure"]
coercion_mechanisms: ["emergency_alert_lure", "member_count_social_proof"]
evasion_techniques: ["noindex_nofollow", "two_stage_redirect_portal"]
solvable_layers: ["page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 密码框诱导, TelegramChannelPhish]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 高仿Telegram紧急通知频道预览页与第三方登录门户分流窃取账号会话.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] WebPhish_TelegramUrgence_a929f313（高仿Telegram法国应急通告频道钓鱼落地页）

> **一句话核心结论**：2026-11-28 捕获的法语应急协调主题高仿 `t.me` 频道预览页（3,896 成员背书 + 暗黑模式与 `TWallpaper` 动效复刻），托管于 `tg[.]myloginportal[.]com` 并经 `/go` 跳转链路引流至 Telegram 凭据/会话窃取页。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87` |
| 威胁家族 / 平台 | **TelegramChannelPhish** / Web/HTML |
| 捕获日期（MalwareBazaar） | `2026-11-28` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 高仿Telegram紧急通知频道预览页与第三方登录门户分流窃取账号会话]] |
| 原始样本名 / 体积 | `267ba914ef0cbaf898054f097745b81e.html` / `8,046` 字节 |
| 本地样本实体路径 | [a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a929f313dfcde658/a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a929f313dfcde658\a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87.html`) |
| 本地加密归档包（密码 `infected`） | [a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **像素级官方模板复刻**：页面标题 `Telegram: Monitoring des situations d’urgence`，同步伪造 `og:site_name=Telegram`、`og:title`、`twitter:image` 等社交预览卡片，并以 `TWallpaper.init` 复现 Telegram 动态壁纸及 `prefers-color-scheme: dark` 主题同步。
- **公共应急权威背书**：描述文案为 `"Annonces nationales, coordination cityone par departement."` 并展示 `3,896 members` 社会认同人数，诱导用户点击 `"View in Telegram"`。
- **反爬取与两段分流**：头部声明 `<meta name="robots" content="noindex, nofollow">` 规避搜索引擎与常规扫描；真实头像与跳转端点指向钓鱼域 `tg[.]myloginportal[.]com/267ba914ef0cbaf898054f097745b81e/` 及其 `/go` 路径，同时混入真实 `telegram[.]org/dl` 链接增强可信度。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `page-tagger` | 视觉与元数据声明 Telegram 品牌，但托管域/资源域为 `tg[.]myloginportal[.]com` 非官方域 | **直接命中** |
| `3B-Agent` | 识别应急通告社工诱饵与跨站 `/go` 登录门户分流意图 | **直接命中** |
| `SG` | 依赖域名信誉与 URL 模板匹配，对新注册子域覆盖有限 | 辅助 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`web_brand_impersonation_phish`, `telegram_channel_preview_clone`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`emergency_government_alert_lure`, `inflated_member_social_proof`, `native_theme_sync_mimicry`
- **对抗规避手法（`evasion_techniques`）**：`noindex_nofollow_crawler_evasion`, `two_stage_redirect_to_login_portal`, `official_download_link_blending`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, 3B-Agent` — 不含独立 SG 强特征：8 KB 单页需页面级品牌语义判定，宜由 page-tagger 承担。
- **落盘二进制精确校验**：`SHA-256 = a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a929f313dfcde658/a929f313dfcde658e621da101518f94ff62bc2dde7e037e507a60c4b488cce87.html)

**实证复核摘要**：8 KB 高仿 Telegram 紧急通告频道预览页，凭门户域名与品牌元数据可判为钓鱼引流前端；文件本体不含凭据采集逻辑，凭据窃取依赖外部门户，属两段式链路。

**本地磁盘实测证据锚点**：
- `<title>` 与 og 元数据冒充 Telegram 法语“紧急态势监控”频道，og:image 指向 `hxxps://tg[.]myloginportal[.]com/267ba914ef0cbaf898054f097745b81e/avatar`
- 页面含 `<meta name='robots' content='noindex, nofollow'>` 反爬标记，并夹带官方 `hxxps://telegram[.]org/dl` 下载链接以混充正当性

**自查纠偏记录（较旧版报告修正项）**：
- 文件本体为频道预览克隆页，未见凭据表单；凭据/会话窃取发生在外部门户，MD 两段式链路表述成立但需注明
- ground_truth 的 ui_pwd 字段被截断，3,896 成员等数字未能由实测字段独立复核
<!-- CLAUDE_AUDIT_END -->
