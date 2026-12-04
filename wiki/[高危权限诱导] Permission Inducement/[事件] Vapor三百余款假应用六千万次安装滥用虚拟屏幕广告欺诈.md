---
title: "[事件] Vapor三百余款假应用六千万次安装滥用虚拟屏幕广告欺诈"
schema_version: "2.2"
hop: "Hop-33A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球"
date: "2025-03"
tactics: ["Defense Evasion", "Impact"]
tags:
  - "Hop-33A"
  - "RealWorldCase"
---

# [事件] Vapor三百余款假应用六千万次安装滥用虚拟屏幕广告欺诈

## 1. 事件摘要与核心载体
IAS 与 Bitdefender 2025 年披露大型恶意软件行动 Vapor，通过 180 至 331 款仿冒清理、健康与记账类应用在官方商店斩获 5,600 万至 6,000 万次安装，安装后隐藏桌面图标并利用虚拟显示（`createVirtualDisplay`）在后台持续弹窗实施广告欺诈与钓鱼。

## 2. 端侧交互行为链（4 阶段）
1. 批量上架仿冒实用工具类应用并借社交广告快速铺量至数千万安装 → 2. 安装后通过动态更新切换行为，隐藏自身桌面启动图标防止卸载 → 3. 滥用系统虚拟显示接口在后台持续渲染不可见广告或弹屏干扰 → 4. 部分变体进一步弹出假冒登录页套取用户账号与银行卡信息。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字广告诱饵文案（以免费清理、步数奖励与实用工具为主）。

## 4. 3B Agent 端侧防御与检测要点
端侧安全代理对非投屏/录屏类应用调用虚拟显示接口及安装后立即隐藏桌面图标的异常组合进行高危告警并提示一键卸载。

## 5. 权威一手信源
- [IAS Threat Lab: Vapor Ad Fraud Scheme](https://integralads.com/insider/ias-threat-lab-fraud-scheme-fake-android-apps/)
- [Bitdefender Labs: Malicious Play Apps Bypassed Android Security](https://www.bitdefender.com/en-gb/blog/labs/malicious-google-play-apps-bypassed-android-security)
