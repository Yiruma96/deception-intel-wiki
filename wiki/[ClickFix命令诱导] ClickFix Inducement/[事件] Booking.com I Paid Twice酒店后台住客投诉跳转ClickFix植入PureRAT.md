---
title: "[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-51B"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球酒店业"
date: "2025-10"
ui_self_check: "酒店员工在邮件/假冒 Extranet 网页界面，被住客重复扣款投诉与人机校验话术诱导复制执行 PowerShell 植入 PureRAT。"
tags:
  - "Hop-51B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT

## 0. §四.4 界面诱骗一句话自检
> 酒店员工在邮件/假冒 Extranet 网页界面，被住客重复扣款投诉与人机校验话术诱导复制执行 PowerShell 植入 PureRAT。

## 1. 事件摘要与核心载体
Sekoia 披露 2025 年 4–10 月波及全球酒店业的 "I Paid Twice" 行动：假住客发送重复扣款投诉链导流至高仿酒店后台，弹出 ClickFix reCAPTCHA 验证框诱骗酒店员工运行恶意 PowerShell 落地 PureRAT。

## 2. 端侧交互行为链（4 阶段）
1. 酒店前台收到假住客“重复扣款”紧急投诉邮件 → 2. 点击投诉链接跳转高仿 Extranet 后台 → 3. 页面弹出 ClickFix reCAPTCHA 人机校验框 → 4. 复制运行 PowerShell 感染 PureRAT 并盗窃酒店后台权限。

## 3. 权威披露原话与界面诱骗信号
> Emails impersonating Booking.com lead hotel staff through a ClickFix reCAPTCHA lure that runs a malicious PowerShell command.

## 4. 3B Agent 端侧防御与检测要点
酒店前台工作机禁止运行 PowerShell，端侧 3B Agent 识别“酒店后台投诉链接 + ClickFix 人机验证”高危链。

## 5. 权威一手信源
- [Sekoia: 'I Paid Twice' Phishing Targeting Booking.com Hotels](https://www.sekoia.com/blog/phishing-campaigns-i-paid-twice-targeting-booking-com-hotels-and-customers)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_202604_PureRAT_BookingCom_FakeTurnstile_GlobalCopyIntercept_ClickFixHTML_21c07c68|Web 2026-04 PureRAT 仿 Booking.com 酒店后台人机校验 ClickFix HTML（官方 SVG 徽标 + 全局复制劫持 + 禁用右键菜单实样）]]（`2026-04-22` | `Web` | `21c07c68a32d`）
- [[samples/[sample] Web_202604_PureHVNC_ClickFix_DynamicGetCommandAPI_HTML_894e0c11|Web 2026-04 PureHVNC 动态指令接口 ClickFix HTML（?get_command=1 云端按需下发剪贴板载荷实样）]]（`894e0c11f59e` · `Web` · 本地实样已落盘）
- [[samples/[sample] ClickFix_Booking_2026Mar_BkngIdDomain_Surosystem_df31bc86|[sample] ClickFix_Booking_2026Mar_BkngIdDomain_Surosystem_df31bc86（2026-03-28 仿Booking订单号域bkng-id2958572165912.com.html ClickFix实样：假人机验证剪贴板投毒与surosystem[.]net外传）]]（`sha256:df31bc866298` · 本地实样已落盘）
