---
title: "俄 SVR APT29（Midnight Blizzard）外交品酒会 WINELOADER 一阶段 wine.pdf（/OpenAction -> seeceafcleaners[.]co[.]uk/wine.php 实样）"
type: sample_analysis
track: APT攻击
platform: Windows
family: "APT29 (Midnight Blizzard / WINELOADER)"
sha256: 3739b2eae11c8367b576869b68d502b97676fb68d18cc0045f661fbe354afcb9
first_seen: "2024-03-02"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT29 Cozy Bear假冒外交品酒会与政党晚宴PDF诱饵投放WINELOADER后门.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\3739b2eae11c8367\\3739b2eae11c8367b576869b68d502b97676fb68d18cc0045f661fbe354afcb9.pdf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\3739b2eae11c8367b576869b68d502b97676fb68d18cc0045f661fbe354afcb9.zip"
attack_surface: ["pdf_embedded_uri_link", "apt_spearphishing_delivery"]
coercion_mechanisms: ["wine_themed_event_lure"]
evasion_techniques: ["external_uri_redirect", "user_click_gated_delivery"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT29 Cozy Bear假冒外交品酒会与政党晚宴PDF诱饵投放WINELOADER后门.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# 俄 SVR APT29（Midnight Blizzard）外交品酒会 WINELOADER 一阶段 wine.pdf（/OpenAction -> seeceafcleaners[.]co[.]uk/wine.php 实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `3739b2eae11c8367b576869b68d502b97676fb68d18cc0045f661fbe354afcb9` |
| **原始交付文件名 / 归档** | `wine.pdf` |
| **归属家族 / 赛道** | `APT29 (Midnight Blizzard / WINELOADER)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2024-03-02`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `41,311` 字节 |
| **本地落盘路径（永久留存）** | [3739b2eae11c8367b576869b68d502b97676fb68d18cc0045f661fbe354afcb9.pdf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3739b2eae11c8367/3739b2eae11c8367b576869b68d502b97676fb68d18cc0045f661fbe354afcb9.pdf) |
| **本地归档路径** | [3739b2eae11c8367b576869b68d502b97676fb68d18cc0045f661fbe354afcb9.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3739b2eae11c8367b576869b68d502b97676fb68d18cc0045f661fbe354afcb9.zip) |
| **父级事件档案** | [[[APT] APT29 Cozy Bear假冒外交品酒会与政党晚宴PDF诱饵投放WINELOADER后门]] |

## 2. 核心发现摘要

俄罗斯对外情报局（SVR）关联顶级 APT 组织 **`APT29`（Midnight Blizzard / Cozy Bear）** 轰动欧洲外交界的**“驻外使馆品酒会邀请函”**行动一阶段真实 PDF 样本 **`wine.pdf`**（41 KB，与同日落盘的二阶段 `wine.hta` `1c759307` 构成完整两阶段原样闭环！）。文档仅 41 KB，利用 PDF `/OpenAction` 与 `/URI` 直接指向被攻陷的英国保洁公司合法站点 **`hxxps://seeceafcleaners[.]co[.]uk/wine[.]php`**，绕过纯文本链接过滤将欧洲使馆外交官精准引流下载 `WINELOADER` 载荷包。

## 3. 逆向与静态结构实证

- 一阶段原样实证：41 KB `wine.pdf` 内直接检出 `/OpenAction` 与 `/URI (hxxps://seeceafcleaners[.]co[.]uk/wine[.]php)`，以被黑英国中小商业网站充当高信誉一阶段跳转点。
- 全链原样成对闭环：与同日二阶段 `wine.hta`（`1c759307`）及三周后德国政党晚宴 `invite.hta`（`a0f183ea`）构成 `APT29` 2024 欧洲外交鱼叉三部曲完整物证链。

## 4. 完整诱导与攻击链还原

冒充印度/欧洲驻外使馆发送品酒会邀请邮件附带 `wine.pdf` -> 外交官打开 PDF 点击或触发 `/OpenAction` 跳转 `seeceafcleaners[.]co[.]uk/wine.php` -> 下载含 `wine.hta` 的压缩包释放并侧载 `WINELOADER` 模块化后门。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-PDF-OpenAction-URI`, `APT-Diplomatic-SpearPhishing`
- **诱导心理机制**：`european-embassy-wine-tasting-invitation-lure`
- **对抗逃逸特征**：`pdf-openaction-auto-redirect`, `compromised-uk-smb-website-staging`
- **分层落地判定**：`SG` 针对外交邀请 PDF 含 `/OpenAction` 跳往无关第三方中小企业域名 `*.php` 直接标高危；`page-tagger` 与 `3B-Agent` 拦截跳转后触发 `.zip`/`.hta` 下载；`HSDR` 在二阶段 `mshta.exe` 执行时强制阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — PDF 为可阅读诱饵文档且带外链注解，SG 可做文档层文本或链接诱饵判定，但诱饵正文未被 ground_truth 明文覆盖。
- **落盘二进制精确校验**：`SHA-256 = 3739b2eae11c8367b576869b68d502b97676fb68d18cc0045f661fbe354afcb9` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3739b2eae11c8367/3739b2eae11c8367b576869b68d502b97676fb68d18cc0045f661fbe354afcb9.pdf)

**实证复核摘要**：PDF 1.5 样本哈希校验一致，字节层可见 3 处外链注解指向 hxxps://seeceafcleaners[.]co[.]uk/wine[.]php，支持定向投递诱饵判断；但 /OpenAction 自动跳转未获字节证实，MD 技术描述应改写为注解链接投递，且落地页内容不在本样本静态边界内。

**本地磁盘实测证据锚点**：
- PDF 内 3 处 /Annot Link 注解的 /URI 均指向 hxxps://seeceafcleaners[.]co[.]uk/wine[.]php。
- PDF 头为 %PDF-1.5，SHA-256 与 MD 一致；未见 /OpenAction 明文串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题称 /OpenAction 自动跳转，但 ground_truth 仅见 /Annot/Subtype/Link 的 /URI 注解，自动跳转说法未获字节证实
<!-- CLAUDE_AUDIT_END -->
