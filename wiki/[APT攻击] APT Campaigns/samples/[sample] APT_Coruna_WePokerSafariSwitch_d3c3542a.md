---
title: "[sample] APT_Coruna_WePokerSafariSwitch_d3c3542a（2026-11 中文WePoker/USDT免费领钻水坑页强诱切换iPhone自带Safari并暗插Coruna全屏iframe）"
category: APT攻击
platform: Web/iOS
family: Coruna-iOSEK
sha256: d3c3542aa380a6a47c321cda47a6221d33c0a79863b549ae53d94f0268884880
first_seen: 2026-11-26
parent_event: "[[[APT] 2026在野iOS18.5-18.6.2 WebKit水坑多阶段JS载荷链与iPad桌面模式指纹门控案]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d3c3542aa380a6a4\d3c3542aa380a6a47c321cda47a6221d33c0a79863b549ae53d94f0268884880.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d3c3542aa380a6a47c321cda47a6221d33c0a79863b549ae53d94f0268884880.zip"
attack_surface: ["web_forced_browser_switch_lure", "ios_webkit_watering_hole_iframe"]
coercion_mechanisms: ["chinese_wepoker_free_diamonds_usdt_lure", "forced_switch_to_iphone_safari_coaching"]
evasion_techniques: ["hidden_fixed_iframe_exploit_kit_loader", "campaign_code_ojr2253n_tracking"]
solvable_layers: ["page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Web/iOS, APT攻击, Coruna-iOSEK]
created: 2026-12-07
updated: 2026-12-07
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
