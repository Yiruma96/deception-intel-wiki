---
title: "[sample] APT_SearchURI_IranBrussels_ec6ee066（2026-11-05 布鲁塞尔伊朗核危机闭门会议HTML滥用search协议重定向SMB）"
category: APT攻击
platform: Windows
family: APT-SearchURISMB
sha256: ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c
first_seen: 2026-11-05
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] 外交与军政主题HTML滥用search协议重定向远程SMB共享窃密与诱点执行链.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ec6ee066bbefbedf\\ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c.zip"
attack_surface: ["windows_search_uri_abuse", "remote_smb_path_redirect", "html_meta_refresh_injection"]
coercion_mechanisms: ["closed_door_diplomatic_conference_lure", "personalized_smb_folder_displayname"]
evasion_techniques: ["delayed_meta_refresh_redirect", "displayname_spoofing"]
solvable_layers: ["page-tagger", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, APT攻击, APT-SearchURISMB]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] 外交与军政主题HTML滥用search协议重定向远程SMB共享窃密与诱点执行链.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_SearchURI_IranBrussels_ec6ee066（2026-11-05 布鲁塞尔伊朗核危机闭门会议HTML滥用search协议重定向SMB）

> **一句话核心结论**：2026-11-05 捕获的同源外交 APT HTML 样本（`Meeting_Program_Iran_Brussels_14.11.2026.html`），冒充布鲁塞尔欧洲国际关系研究所闭门专家会议议程，采用与塞内加尔武官案完全同源的 UA 过滤与 `<meta refresh>` 注入手法，重定向 Windows 资源管理器至个性化公网 SMB 路径 `\\38[.]244[.]132[.]48\iran_scenarios\i.raczynski_2\`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c` |
| 威胁家族 / 平台 | **APT-SearchURISMB** / Web/Windows |
| 捕获日期（MalwareBazaar） | `2026-11-05` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] 外交与军政主题HTML滥用search协议重定向远程SMB共享窃密与诱点执行链]] |
| 原始样本名 / 体积 | `Meeting_Program_Iran_Brussels_14.11.2026.html` / `5,575` 字节 |
| 本地样本实体路径 | [ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ec6ee066bbefbedf/ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ec6ee066bbefbedf\ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c.html`) |
| 本地加密归档包（密码 `infected`） | [ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **跨洲同源工具链实证**：距离 2026-10-04 塞内加尔军政样本仅一个月，代码采用完全相同的 `checkBrowser()` 逻辑排除 `Mobile`/`Mac OS`/`Firefox`；说明该 APT 组织在 2026 年 Q4 将 `HTML -> search: URI -> 公网 SMB` 作为跨欧洲外交智库与非洲军政目标的标准化初始投递框架。
- **高仿真闭门议程与定向命名**：页面伪装为 `European Institute of International Relations, 27 A Boulevard Charlemagne, Brussels` 举办的 `Iran Nuclear Crisis: Development Scenarios Through the End of 2027` 闭门日程；目标 SMB 子路径直接嵌入个性化目标标识 `i.raczynski_2`，并将 Explorer 显示名伪造为 `displayname=Iran%20Crisis`。
- **静默隐藏诱饵层**：针对 Windows 目标在 `DOMContentLoaded` 阶段直接隐藏 `#block222` 提示块并零延迟注入 `<meta http-equiv="refresh">` 发起 SMB 重定向。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `page-tagger` | 识别离线 HTML 动态构造 `search:` 协议指向公网 SMB IP（`38[.]244[.]132[.]48`）及针对特定浏览器的环境分流 | **直接命中** |
| `HSDR` | 进程/协议层硬阻断浏览器向公网 IP 发起的 `search:` UNC 路径拉起与 SMB 445 外联 | **直接命中** |
| `3B-Agent` | 结合会议议程静态展示页面不应触发远程文件共享协议的语义矛盾即时告警 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`browser_search_uri_smuggling`, `remote_smb_ntlm_leak_and_explorer_lure`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`closed_diplomatic_conference_program_lure`, `personalized_smb_folder_displayname`
- **对抗规避手法（`evasion_techniques`）**：`ua_environment_filtering_block_mac_mobile_ff`, `dynamic_meta_refresh_search_uri`, `dom_decoy_hiding_on_target_os`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, HSDR, 3B-Agent` — 页面为 5,575 字节纯 HTML，诱饵语义与重定向逻辑均以明文存在，属 page-tagger 的网页结构/文本判定域，故不依赖二进制静态 SG 层。
- **落盘二进制精确校验**：`SHA-256 = ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ec6ee066bbefbedf/ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c.html)

**实证复核摘要**：该样本为 5,575 字节纯 HTML 会议议程诱饵，标题冒充 2026-11-14 布鲁塞尔伊朗核危机闭门会议，正文可读且无密码输入框。页尾脚本延迟写入 meta refresh，把浏览器导航到 search: 协议并携带指向 38[.]244[.]132[.]48 的 SMB UNC 路径与 displayname 伪装，属于 Windows 协议处理程序滥用与 NTLM 泄露前置链。原报告关于 UA 过滤、DOM 隐藏与同源判定的描述未获本地字节支持，需按现有 head/tail 证据重写。

**本地磁盘实测证据锚点**：
- 实样为 5,575 字节 HTML，SHA-256 `ec6ee066bbefbedfad45706f26e5f121e56ae696a0af6d25cc3f94ae7f48c07c`，标题为 “Meeting Program: Iran Nuclear Crisis Scenarios 2027 | Brussels, 14 Nov 2026”。
- 页尾 JS 延迟写入 meta refresh，目标为 `search:query=&crumb=location:\\38[.]244[.]132[.]48\iran_scenarios\i[.]raczynski_2\&displayname=Iran%20Crisis`，借 search 协议将资源管理器导向远程 SMB 共享。
- 全文 `urls` 为空且 `has_pwd_input=false`，无 HTTP(S) 外链与密码框，属协议处理程序滥用而非网页凭据钓鱼。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称的 UA 环境过滤（屏蔽 macOS/移动端/Firefox）与 DOM 诱饵隐藏代码未出现在 ground_truth 的 head/tail 片段中，无法字节证实。
- MD 的原始文件名 `Meeting_Program_Iran_Brussels_14.11.2026.html`、MalwareBazaar 捕获日期 2026-11-05 及与塞内加尔武官案同源的判断均无本地取证支撑。
- MD 平台字段 `Web/Windows` 非标准，按攻击目标归一为 Windows；页面无密码输入框，不应归入网页凭据钓鱼，且缺 source_pool 字段与 E8 初筛一致。
<!-- CLAUDE_AUDIT_END -->
