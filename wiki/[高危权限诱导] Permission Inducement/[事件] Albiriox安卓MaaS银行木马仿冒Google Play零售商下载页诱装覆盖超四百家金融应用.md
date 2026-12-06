---
title: "[事件] Albiriox安卓MaaS银行木马仿冒Google Play零售商下载页诱装覆盖超四百家金融应用"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-57-Daily"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "奥地利/欧洲/全球"
date: "2025-12"
ui_self_check: "受害者在短信链接跳转的高仿Google Play零售商促销应用下载页，被优惠活动诱骗安装恶意Dropper并授予安装与高危权限，随后被加载Albiriox主载荷实时远控掏空银行与加密账户。"
tags:
  - "Hop-57-Daily"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Albiriox安卓MaaS银行木马仿冒Google Play零售商下载页诱装覆盖超四百家金融应用

## 0. §四.4 界面诱骗一句话自检
> 受害者在短信链接跳转的高仿Google Play零售商促销应用下载页，被优惠活动诱骗安装恶意Dropper并授予安装与高危权限，随后被加载Albiriox主载荷实时远控掏空银行与加密账户。

## 1. 事件摘要与核心载体
Cleafy 与 Malwarebytes 2025 年底披露快速崛起的安卓远控银行木马 MaaS 家族 Albiriox（始于 2025 年 9 月招募，首发波次主攻奥地利并迅速扩至全球）：内置超 400 家银行、支付与加密应用监控名单，通过仿冒 Google Play 页面的虚假零售商应用诱装加载器，获授额外权限后拉取主载荷实施同机实时会话盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 通过短信钓鱼将受害者导向像素级仿冒 Google Play 的虚假本地零售商优惠应用页 → 2. 诱导点击安装看似轻量无害的一阶段 Dropper 加载器并批准安装未知应用等高危权限 → 3. 加载器静默拉取并安装经加壳混淆的 Albiriox 主木马载荷 → 4. 监听超 400 款金融与加密应用实时会话，远程操控受害者手机直接转空资金。

## 3. 权威披露原话与界面诱骗信号
> In at least one campaign, victims were lured with a bogus retailer app that mimicked a Google Play download page to trick them into installing a malicious dropper... Its internal application-monitoring database included more than 400 applications.

## 4. 3B Agent 端侧防御与检测要点
page-tagger 精准识别浏览器中伪装成 `play.google.com` 商店界面却触发本地 `.apk` 下载的假商店落地页，阻断新装未知应用立即请求 `REQUEST_INSTALL_PACKAGES` 的二阶段释放链。

### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `Albiriox` / `net.nccjus.kedkgbv` | `8703ee8685a47d40...` | 2026-07 BadPack ZIP 畸形头 + `assets/index.html` 多语种无障碍仿真页 + 华为/荣耀受保护应用与小米电池优化专项绕过话术 + 9 项高危 DEX API | [查看完整逆向](./samples/%5Bsample%5D%20Albiriox_net.nccjus.kedkgbv_8703ee86.md) |

| `Albiriox` / `com.nmz.nmz` | `3269a0116ce0915a...` | 伪装 `TikTok 18+` + 无障碍防撤权原话 `An inspection is in progress, please do not turn off.` + 德/英双语假密码框 `Passwort eingeben für %1$s` | [查看完整逆向](./samples/%5Bsample%5D%20Albiriox_com.nmz.nmz_3269a011.md) |
## 5. 权威一手信源
- [Malwarebytes: Albiriox Android Malware Controls Phone and Drains Bank Account](https://www.malwarebytes.com/blog/news/2025/12/new-android-malware-lets-criminals-control-your-phone-and-drain-your-bank-account)
- [Cleafy Labs Research Index: Albiriox Exposed](https://www.cleafy.com/labs)
