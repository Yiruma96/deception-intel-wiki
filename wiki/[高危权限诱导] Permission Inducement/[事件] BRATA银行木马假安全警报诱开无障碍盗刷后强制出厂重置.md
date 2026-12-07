---
title: "[事件] BRATA银行木马假安全警报诱开无障碍盗刷后强制出厂重置"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "巴西/欧美拉美"
date: "2023-06"
ui_self_check: "受害者在假银行警报短信及仿冒App界面，被安全更新话术诱骗侧载并授予无障碍与设备管理权限，遭盗刷并强制擦除。"
tags:
  - "Hop-47A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] BRATA银行木马假安全警报诱开无障碍盗刷后强制出厂重置

## 0. §四.4 界面诱骗一句话自检
> 受害者在假银行警报短信及仿冒App界面，被安全更新话术诱骗侧载并授予无障碍与设备管理权限，遭盗刷并强制擦除。

## 1. 事件摘要与核心载体
Zimperium 综述披露 BRATA 经假银行安全警报短信引导侧载仿冒 App，诱授无障碍与设备管理员权限盗刷后立即触发恢复出厂设置毁灭取证。

## 2. 端侧交互行为链（4 阶段）
1. 接收假银行警报短信链接 → 2. 侧载仿冒安全更新 App → 3. 弹窗索取无障碍与设备管理权限 → 4. 盗刷后强制执行出厂重置。

## 3. 权威披露原话与界面诱骗信号
> after a successful attack, the malware will launch a factory reset on the phone

## 4. 3B Agent 端侧防御与检测要点
严禁通过短信外链侧载银行安全更新应用；端侧阻断非官方应用同时申请无障碍与设备管理员权限。

## 5. 权威一手信源
- [Zimperium: Emerging Mobile Threats (BRATA)](https://zimperium.com/blog/half-year-review-emerging-mobile-threats-and-key-trends-in-2022)

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202109_BRATA_VivoInternetGratis_8Perm_Full8DEX_VirtualDisplay_4c57c5ea|Android 2021-09 BRATA 巴西运营商免费流量诱饵 Vivo Internet Gratis（仅 8 项极简权限却塞满 8/8 全栈 DEX 控屏/黑屏/虚拟显示能力实样）]]（`2021-09-14` | `Android` | `4c57c5eae5a1`）

- [`[sample] BRATA_com.xd.craft.school_27e0ec79.md`](./samples/%5Bsample%5D%20BRATA_com.xd.craft.school_27e0ec79.md) — Beingyi 加固 + B4A 未加密布局 + 真机 UTG 双证（西语单按钮 `Proceder` + 意西双语通知 + 悬浮窗引导 `manuale_over.bal` + 仿 Android 系统 PIN 密码页 `assets/pin_geeet.bal`）
