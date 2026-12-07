---
title: "[事件] 高仿Telegram紧急通知频道预览页与第三方登录门户分流窃取账号会话"
category: 密码框诱导
tags: [密码框诱导, Telegram钓鱼, 频道预览仿冒, 紧急通告诱饵, 会话劫持]
created: 2026-12-06
updated: 2026-12-06
---

# [事件] 高仿Telegram紧急通知频道预览页与第三方登录门户分流窃取账号会话

## 1. 事件与攻击范式概述
该类钓鱼页面精准克隆 `t.me` 官方频道预览落地页（包含暗黑/浅色主题自适应、`TWallpaper` 动态底纹与 OpenGraph 卡片元数据），以国家/地方应急协调通知频道为社会工程诱饵，托管于仿冒第三方登录门户域名（如 `tg[.]myloginportal[.]com`），引导受害者点击“View in Telegram”跳转至恶意分流入口 `/go` 完成手机号、验证码及两步验证口令或二维码会话窃取。

## 2. 端侧检测切入点
- **SG / page-tagger 品牌-域名一致性校验**：页面标题、OpenGraph `og:site_name` 与视觉样式高度仿冒 Telegram 官方，但头像资源及跳转目标指向非官方 `myloginportal[.]com` 等钓鱼域。
- **3B-Agent 多步会话防劫持**：拦截非官方域承接的 IM 登录/扫码/验证码回填流程。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202611_PowerShellStealer_ExemsiMSIWrapper_AdminPDFBat_TelegramBotC2_8b2625f7|Windows 2026-11 PowerShellStealer 商业未注册 MSI Wrapper 封装 phpwXqfkj.msi（EXEMSI.COM 提权运行 PDF.bat + Telegram Bot answerCallbackQuery 交互控机实样）]]（`2026-11-28` | `Windows` | `8b2625f7b669`）
- [[[sample] WebPhish_TelegramUrgence_a929f313]] — 2026-11-28 捕获的法语应急协调主题高仿 `t.me` 频道预览页（3,896 成员背书 + 暗黑模式与 `TWallpaper` 动效复刻），托管于 `tg[.]myloginportal[.]com` 并经 `/go` 跳转链路引流至 Telegram 凭据/会话窃取页。
