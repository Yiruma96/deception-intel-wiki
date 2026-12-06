---
title: "[事件] 假Cloudflare Turnstile人机验证倒计时弹窗诱按Win+R粘贴执行StealC"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48A"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球"
date: "2026-07"
ui_self_check: "受害者在假 Cloudflare 人机验证页，被倒计时话术诱导按 Win+R 粘贴执行 PowerShell，致 StealC 窃密木马落地。"
tags:
  - "Hop-48A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 假Cloudflare Turnstile人机验证倒计时弹窗诱按Win+R粘贴执行StealC

## 0. §四.4 界面诱骗一句话自检
> 受害者在假 Cloudflare 人机验证页，被倒计时话术诱导按 Win+R 粘贴执行 PowerShell，致 StealC 窃密木马落地。

## 1. 事件摘要与核心载体
Malwarebytes 2026 年 7 月披露涉及 20 余个 SyncTDS 域名的新型 ClickFix 活动：渲染逼真的 "Verify you are human" / "Manual Verification Required" 页面暗写剪贴板，诱骗按下 `Win+R` 粘贴执行拉取 ResiLoader 与 StealC。

## 2. 端侧交互行为链（4 阶段）
1. 访问受损或重定向诱饵网页 → 2. 弹出假 Cloudflare 验证并暗中向剪贴板写入 PowerShell → 3. 提示按下 Win+R 粘贴回车完成“手动验证” → 4. 拉取 ResiLoader 注入 StealC 窃密。

## 3. 权威披露原话与界面诱骗信号
> Verify you are human / Manual Verification Required

## 4. 3B Agent 端侧防御与检测要点
3B Agent 实时捕获“浏览器向剪贴板写入含 PowerShell/mshta 命令 + 用户唤起 Win+R 粘贴”跨进程高危链并直接阻断。

## 5. 权威一手信源
- [Malwarebytes: Fake Google & Cloudflare Verification Spreads Malware](https://www.malwarebytes.com/blog/threat-intel/2026/07/fake-google-and-cloudflare-verification-pages-spread-multiple-malware-families)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] ClickFix_CloudflareWinR_2425a3ad]] — 2026-09-06 捕获的 24.5 KB 多语言 ClickFix 钓鱼页（保留俄语作者注释 `НАСТРОЙКА КОМАНДЫ (СКРЫТАЯ)`），借 Google Favicon 接口动态盗用 Cloudflare 图标，伪造人机验证诱导受害者按 `Win + R` 粘贴执行落地临时文件再拉起隐藏窗口 PowerShell 远控下载链。
