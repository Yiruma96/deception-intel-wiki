---
title: "[事件] ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击"
category: "ClickFix命令诱导"
hop: "Hop 28B"
active_period: "2024-12 – 2025"
region: "北美、大洋洲、亚洲及欧洲酒店业"
target_os: "Windows"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 28B"
---

# [事件] ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击

> **归属类别**：`[ClickFix命令诱导] ClickFix Inducement` ｜ **活跃周期**：2024-12 – 2025 ｜ **主要波及地区**：北美、大洋洲、亚洲及欧洲酒店业 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：Storm-1865

## 一、事件核心摘要

微软威胁情报（2025-03）披露 Storm-1865 专攻旅游旺季的酒店前台员工：冒充 Booking.com 发送住客差评或订单异常邮件，落地页在半透明假 Booking.com 背景上叠加假 CAPTCHA，诱导执行 `mshta.exe` 投递 XWorm/Lumma/AsyncRAT/PureRAT，窃取酒店后台后进而向真实住客实施二次银行卡诈骗。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 旺季发送假 Booking.com 邮件：以住客差评、重复扣款或紧急咨询为由发送含链接或 PDF 附件邮件。
- 2. 仿冒背景叠加假 CAPTCHA：点击链接进入半透明 Booking.com 页面并弹出“验证人类身份”步骤。
- 3. 诱导运行 `mshta.exe` 命令：静默复制命令并指示按快捷键打开运行框粘贴回车。
- 4. 接管酒店后台二次诈骗：落地 XWorm/Lumma/VenomRAT/PureRAT 盗取酒店账号，再冒充酒店向住客发假付款链接。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 追踪集群：Storm-1865；载荷：XWorm、Lumma、VenomRAT、AsyncRAT、NetSupport RAT。

## 四、一手权威报告逐字原话

> Clicking the link leads to a webpage that displays a fake CAPTCHA overlayed on a subtly visible background designed to mimic a legitimate Booking.com page.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- page-tagger: 识别仿冒 OTA 酒店后台页面叠加假 CAPTCHA 命令行引导；HSDR: 阻断 `mshta.exe` 拉取外部脚本。

## 六、一手权威信源

- [Phishing campaign impersonates Booking.com, delivers a suite of credential-stealing malware - Microsoft](https://www.microsoft.com/en-us/security/blog/2025/03/13/phishing-campaign-impersonates-booking-com-delivers-a-suite-of-credential-stealing-malware/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] ClickFix_202603_Booking_FakeCaptcha_DynamicServerCmd_d4e28d5c|ClickFix 2026-03 Booking 假人机校验页（服务端动态下发剪贴板指令 + 全局 copy 事件劫持实样）]]（`d4e28d5cfe20`，`Windows`，永久落盘验证）
- [[samples/[sample] ClickFix_Booking_2026Mar_WikimediaSVGHotlink_Gaowvdoxh_91132067|[sample] ClickFix_Booking_2026Mar_WikimediaSVGHotlink_Gaowvdoxh_91132067（2026-03-31 仿Booking.com假人机验证ClickFix实样：盗链维基百科官方Booking SVG徽标+剪贴板注入+gaowvdoxh[.]com）]]（`sha256:911320677000` · 本地实样已落盘）
- [[samples/[sample] ClickFix_Vidar_2026May_BookingCopyEventHijack_08e2c3c6|[sample] ClickFix_Vidar_2026May_BookingCopyEventHijack_08e2c3c6（2026-05-23 Booking.com ClickFix Vidar实样captcha.htm：俄语开发者源码注释+拦截copy事件强制覆写剪贴板+动态接口/get_captcha_text）]]（`sha256:08e2c3c69cb7` · 本地实样已落盘）
