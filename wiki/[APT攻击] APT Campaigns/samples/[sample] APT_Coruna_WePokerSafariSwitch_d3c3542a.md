---
title: "[sample] APT_Coruna_WePokerSafariSwitch_d3c3542a（2026-11 中文WePoker/USDT免费领钻水坑页强诱切换iPhone自带Safari并暗插Coruna全屏iframe）"
category: APT攻击
platform: Web
family: Coruna-iOSEK
sha256: d3c3542aa380a6a47c321cda47a6221d33c0a79863b549ae53d94f0268884880
first_seen: 2026-11-26
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] 2026在野iOS18.5-18.6.2 WebKit水坑多阶段JS载荷链与iPad桌面模式指纹门控案.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d3c3542aa380a6a4\\d3c3542aa380a6a47c321cda47a6221d33c0a79863b549ae53d94f0268884880.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\d3c3542aa380a6a47c321cda47a6221d33c0a79863b549ae53d94f0268884880.zip"
attack_surface: ["web_forced_browser_switch_lure", "ios_webkit_watering_hole_iframe"]
coercion_mechanisms: ["chinese_wepoker_free_diamonds_usdt_lure", "forced_switch_to_iphone_safari_coaching"]
evasion_techniques: ["hidden_fixed_iframe_exploit_kit_loader", "campaign_code_ojr2253n_tracking"]
solvable_layers: ["page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Web/iOS, APT攻击, Coruna-iOSEK]
created: 2026-12-07
updated: 2026-12-07
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] 2026在野iOS18.5-18.6.2 WebKit水坑多阶段JS载荷链与iPad桌面模式指纹门控案.md"
deception_subtype: browser_exploit_or_drainer
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_Coruna_WePokerSafariSwitch_d3c3542a（2026-11 中文WePoker/USDT免费领钻水坑页强诱切换iPhone自带Safari并暗插Coruna全屏iframe）

> **一句话核心结论**：2026-11-26 捕获的 36.8 KB 中文水坑引流页 `auukk_coruna_lure.html`（冒充 `WePoker` 免费领钻石与 `₮ USDT充值`），核心社工机制为**强迫受害者切换浏览器环境**：弹窗提示 `请使用 iPhone 自带 Safari 打开...如系统询问是否打开 Safari，请选择打开`，同时在底层注入固定全屏 `iframe` 拉起 Coruna iOS 漏洞利用套件（`8itk5k-3n302ot5eo[.]store/?c=OJR2253N`）。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `d3c3542aa380a6a47c321cda47a6221d33c0a79863b549ae53d94f0268884880` |
| 威胁家族 / 平台 / 日期 | **Coruna-iOSEK** / Web/iOS / `2026-11-26` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] 2026在野iOS18.5-18.6.2 WebKit水坑多阶段JS载荷链与iPad桌面模式指纹门控案]] |
| 原始文件名 / 体积 | `auukk_coruna_lure.html` / `36,792` 字节 |
| 静态结构与脚本特征 | `form_or_xhr, saas_exfil, clickfix` |
| 页面标题 | `首页` |
| 本地样本实体路径 | [d3c3542aa380a6a47c321cda47a6221d33c0a79863b549ae53d94f0268884880.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d3c3542aa380a6a4/d3c3542aa380a6a47c321cda47a6221d33c0a79863b549ae53d94f0268884880.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d3c3542aa380a6a4\d3c3542aa380a6a47c321cda47a6221d33c0a79863b549ae53d94f0268884880.html`) |
| 本地加密归档包（密码 `infected`） | [d3c3542aa380a6a47c321cda47a6221d33c0a79863b549ae53d94f0268884880.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d3c3542aa380a6a47c321cda47a6221d33c0a79863b549ae53d94f0268884880.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d3c3542aa380a6a47c321cda47a6221d33c0a79863b549ae53d94f0268884880.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **浏览器环境切换社工诱导实证**：与 Windows 端 APT 强迫切 Chrome/Edge 触发 `search:` 协议异曲同工，iOS 端 Coruna 行动利用中文博彩/USDT 福利页强制诱导微信/第三方内置浏览器用户跳出至原生 Safari 以命中 WebKit 漏洞利用链，表单并设 `recharge-account`/`wepoker-account` 字段兼收账号信息。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | 辅助 |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | 辅助 |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`web_forced_browser_switch_lure`, `ios_webkit_watering_hole_iframe`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`chinese_wepoker_free_diamonds_usdt_lure`, `forced_switch_to_iphone_safari_coaching`
- **对抗规避手法（`evasion_techniques`）**：`hidden_fixed_iframe_exploit_kit_loader`, `campaign_code_ojr2253n_tracking`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`browser_exploit_or_drainer`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, 3B-Agent` — 全文无真实密码输入框或凭据采集 UI（has_pwd_input:false），不含 SG 语料；可解层为 page-tagger 对中文领钻诱饵与『切换 iPhone Safari』话术的识别，以及 3B-Agent 对 iframe 投递链的研判。
- **落盘二进制精确校验**：`SHA-256 = d3c3542aa380a6a47c321cda47a6221d33c0a79863b549ae53d94f0268884880` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d3c3542aa380a6a4/d3c3542aa380a6a47c321cda47a6221d33c0a79863b549ae53d94f0268884880.html)

**实证复核摘要**：该样本是冒充 WePoker 免费领钻与 USDT 充值的中文水坑页，核心机制为强诱受害者切换到 iPhone 自带 Safari，并在后台暗插隐藏 iframe 加载外部利用套件。静态边界：HTML 本体字节完整可读，但隐藏 iframe 指向的后续 JS/WebKit 利用链不在样本内，只能确认到投递器层，实际利用行为无法在本次静态核查中验证。

**本地磁盘实测证据锚点**：
- 页面头部内联脚本动态创建 0×0 隐藏 iframe（position:fixed;left:-1000px;width:0;height:0），src 指向 hxxps://www[.]8itk5k-3n302ot5eo[.]store/?c=，并用 URLSearchParams 取 c 参数（默认 OJR2253N）做投放追踪，属典型水坑投递器结构。
- 样本为 36,792 字节 HTML，printable_ratio 为 0.999，sha256=d3c3542a…884880 与 MD 记录完全一致，字节层可完整审阅。

**自查纠偏记录（较旧版报告修正项）**：
- `ui_pwd_hits` 仅命中 'webview' 关键词而 `has_pwd_input:false`，页面无任何密码框，不可按网页凭据钓鱼归类，应归为投递器/浏览器利用链。
- `text_tail` 出现『演示操作已完成，请配置接口后启用真实交易。』模板占位文案，与 WePoker 领钻完整业务话术不一致，提示该水坑页前端为可配置的仿冒交易模板骨架。
<!-- CLAUDE_AUDIT_END -->
