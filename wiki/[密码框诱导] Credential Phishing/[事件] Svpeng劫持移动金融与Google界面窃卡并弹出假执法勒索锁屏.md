---
title: "[事件] Svpeng劫持移动金融与Google界面窃卡并弹出假执法勒索锁屏"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-58A"
region: "俄罗斯/欧美"
date: "2017-07"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-58A"
  - "端侧界面诱骗"
---

# [事件] Svpeng劫持移动金融与Google界面窃卡并弹出假执法勒索锁屏

## 0. §四.4 界面诱骗一句话自检

> 受害者在Google与多国网银应用前台被Svpeng弹出的钓鱼覆盖层诱导输入信用卡与网银凭据，或在全屏假执法罚单锁屏界面被胁迫支付赎金。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58A` ｜ **活跃地区**：俄罗斯/欧美 ｜ **时间**：`2017-07`
- **核心摘要**：Svpeng银行木马既可针对Google应用及英德土等多国网银弹出钓鱼覆盖层窃取银行卡与账户凭据，也能在部分变种中弹出全屏伪造执法警告锁屏界面勒索赎金。

## 2. 端侧用户诱导行为链（四步法）

1. 借恶意广告或假冒更新诱导用户在安卓设备安装APK → 2. 诱导开启无障碍或设备管理权限以获取界面控制能力 → 3. 在目标银行、PayPal或Google应用前台叠加伪造窗口窃取账密与卡号 → 4. 部分变种弹出全屏假执法罚单界面锁定屏幕索要赎金

## 3. 一手通报与诱骗话术原话

> Like most mobile bankers, Svpeng overlays some Google apps to steal credit card details.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

保持系统与浏览器更新并拒绝非官方渠道安装包，端侧应对高危覆盖层及锁定屏幕类全屏置顶窗口实施异常检测与阻断。

## 5. 一手核验信源

1. [A new era in mobile banking Trojans - Kaspersky Securelist](https://securelist.com/a-new-era-in-mobile-banking-trojans/79198/)
2. [Svpeng.q Trojan infects Android devices from Google AdSense - Kaspersky](https://www.kaspersky.com/blog/advertising-svpeng/13423/)

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] Svpeng_yzl.nctvmz_74cd5726.md`](./samples/%5Bsample%5D%20Svpeng_yzl.nctvmz_74cd5726.md) — 全明文源码 + 真机 UTG 双证（盗用 2,200+ 字 Google 服务条款全文充当无障碍标签与描述物理挤出警告 + 200ms 定时器暴力重跳 + 真机实证 `RELAUNCHED_A11Y_SETTINGS`）
- [Svpeng (`com.seoadvice.swentoday` / `0c4ec6b4`) — 伪装俄语二手平台Авито+冒名Google Play无障碍安全承诺Toast死循环实测逆向](samples/[sample]%20Svpeng_Avito_GooglePlayToast_0c4ec6b4.md)
- [[[sample] Svpeng_AvitoGooglePlayToast_4b48e426]] — 真机 UTG 实测 Svpeng 样本（桌面冒充俄罗斯分类平台 `Avito`），无界面权限门串行索取无障碍/默认短信/设备管理器/悬浮窗，借 10 秒俄语 Toast 诱导用户在系统列表开启冒名为 `Google Play` 的服务并在 `onActivityResult` 死循环重跳，获权瞬间自动点确默认短信并压制卸载。
- [[[sample] Svpeng_AvitoGamePkgToast_3317fae9]] — 真机 UTG 实测 Svpeng 样本，包名劫持手游 `com.nanohead.fort.last.world.war.bestActionGame`，桌面显示俄语 `Авито`，全程零自制引导页、仅抛一条 10 秒俄语 Toast 即直跳系统设置页诱开冒名为 `Google Play` 的服务并在 `onActivityResult` 无限重跳。
