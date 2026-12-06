---
title: "[sample] ClickFix_Booking_2026Mar_BkngIdDomain_Surosystem_df31bc86（2026-03-28 仿Booking订单号域bkng-id2958572165912.com.html ClickFix实样：假人机验证剪贴板投毒与surosystem[.]net外传）"
category: ClickFix
platform: Web/HTML
family: ClickFix-Booking-FakeCaptcha
sha256: df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e
archive_sha256: d5abb20305ac39749e204085193add54eff7839031ee07e8849c90d8b8dc1b8e
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\df31bc8662984ef8\df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - clickfix_clipboard_injection
  - web_fake_captcha_verification
coercion_mechanisms:
  - booking_order_id_domain_checking_human_lure
evasion_techniques:
  - booking_abbreviated_order_domain_bkng_id_spoof
  - no_cache_anti_archiving_meta_headers
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] ClickFix_Booking_2026Mar_BkngIdDomain_Surosystem_df31bc86（2026-03-28 仿Booking订单号域bkng-id2958572165912.com.html ClickFix实样：假人机验证剪贴板投毒与surosystem[.]net外传）

> **一句话画像**：**2026-03-28** 捕获的另一典型 **Booking.com 酒店客诉 ClickFix 实样**（文件名即仿冒域名 **`bkng-id2958572165912.com.html`**，19.8 KB，关联 `surosystem[.]net`）：利用缩写 `bkng-id<订单编号>` 模拟 Booking 订单核验链接，页面显式配置 `no-cache, no-store, must-revalidate` 抑制缓存留证，并以 `Checking if you are human` 触发剪贴板命令投毒诱骗酒店前台在终端执行。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e` |
| 所属赛道 / 平台 / 家族 | `ClickFix` / `Web/HTML` / `ClickFix-Booking-FakeCaptcha` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `bkng-id2958572165912.com.html` / `2026-03-28` / `19,821` 字节 |
| 网页形态 / 标题 / 特征标记 | `html` / `Checking if you are human` / `clickfix_clipboard, svg_container, form_exfil` |
| 本地解包实体路径 | [df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/df31bc8662984ef8/df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\df31bc8662984ef8\df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.html`) |
| 本地加密归档包（密码 `infected`） | [df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.zip`) |
| 挂载主事件档案 | [[[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT]] |

## 2. 实际攻击手法与静态逆向实证

- **连同 Wave 30（`08e2c3c6`）与同波（`91132067`）形成三份 2026 Booking.com ClickFix 实样集群**：全面覆盖 3 月至 5 月该垂直行业高发 ClickFix 攻击的真实模板变体。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`clickfix_clipboard_injection, web_fake_captcha_verification`
  - 诱导/胁迫机制：`booking_order_id_domain_checking_human_lure`
  - 规避与对抗特征：`booking_abbreviated_order_domain_bkng_id_spoof, no_cache_anti_archiving_meta_headers`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截 `bkng-id*` 缩写仿冒域 + `Checking if you are human` + 剪贴板写入原语。
  - **HSDR（高敏行为识别）**：在剪贴板命令进入 `Win+R` / 终端执行时实时阻断。
  - **page-tagger / 3B-Agent**：精准识别 Booking 酒店后台客诉链路中的假人机校验命令诱骗。
