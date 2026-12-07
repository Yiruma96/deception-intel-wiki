---
title: "[事件] Android与Lockerpin.A激进诱骗激活设备管理员并强制设置随机系统锁屏PIN阻断常规卸载勒索案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "美国与北美"
date: "2015-09"
hop: "Hop-114A"
ui_self_check: "受害者安装伪装应用后遭遇恶意界面激进覆盖诱导激活设备管理员权限，随即手机被强制设置未知系统锁屏PIN且无法像早期锁屏木马那样仅靠重启或取消窗口恢复控制。"
---

# [事件] Android与Lockerpin.A激进诱骗激活设备管理员并强制设置随机系统锁屏PIN阻断常规卸载勒索案

## 0. §四.4 界面诱骗一句话自检
> 受害者安装伪装应用后遭遇恶意界面激进覆盖诱导激活设备管理员权限，随即手机被强制设置未知系统锁屏PIN且无法像早期锁屏木马那样仅靠重启或取消窗口恢复控制。

## 1. 事件摘要与核心载体
ESET披露在美国大规模传播的首款在野直接篡改系统锁屏PIN的Android勒索软件Android/Lockerpin.A：区别于早期仅靠死循环将勒索窗口置顶（可通过ADB或安全模式轻松解除）的锁屏木马，Lockerpin采用极具侵略性的界面诱导与防撤销技巧骗取并牢牢维持设备管理员（Device Administrator）权限以阻止卸载，随后直接调用设备策略接口为受害设备设置未知锁屏PIN码，令无Root权限且未部署企业MDM的普通用户在未付赎金前除恢复出厂设置清空全部数据外几乎无计可施。

## 2. 端侧交互行为链（4 阶段）
1. 通过色情播放器或仿冒应用渠道向美国安卓用户分发恶意侧载安装包 → 2. 启动后运用激进界面遮罩与高频弹窗诱骗用户点击激活系统设备管理员权限 → 3. 获取管理员特权后立即启用防撤销保护阻止用户在系统设置中停用或卸载应用 → 4. 强制重置系统锁屏PIN码并弹出勒索界面，迫使普通用户面临支付赎金或恢复出厂清空数据的困境

## 3. 权威披露核心信号与界面诱骗机制
> Android/Lockerpin.A突破传统置顶窗口锁屏模式，通过激进诱骗并固守设备管理员权限直接篡改系统锁屏PIN，成为防卸载与锁机勒索演进的关键节点。

## 4. 3B Agent 端侧防御与检测要点
由HSDR对非企业管理应用在高频弹窗或叠加遮罩下触发系统设备管理员激活页面的行为进行防点击劫持校验，并阻断异常重设锁屏PIN调用。

## 5. 权威一手信源
- [Aggressive Android ransomware spreading in the USA - ESET](https://www.eset.com/blog/en/home-topics/cybersecurity-protection/aggressive-android-ransomware-spreading-in-the-usa/)
