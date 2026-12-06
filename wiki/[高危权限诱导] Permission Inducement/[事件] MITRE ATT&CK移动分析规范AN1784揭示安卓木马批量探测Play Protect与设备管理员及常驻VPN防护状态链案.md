---
title: "[事件] MITRE ATT&CK移动分析规范AN1784揭示安卓木马批量探测Play Protect与设备管理员及常驻VPN防护状态链案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球Android企业与个人受控终端"
date: "2026-05"
hop: "Hop-106A"
ui_self_check: "受害者刚侧载启动一款伪装工具尚未察觉异样，木马已在毫秒级时间内密集调用系统接口盘点本机安装的杀软、MDM、VPN及Play Protect状态，精准查明是否已有其他应用占据Device Admin、无障碍或Always-on VPN后再决定弹出何种定制诱导话术。"
---

# [事件] MITRE ATT&CK移动分析规范AN1784揭示安卓木马批量探测Play Protect与设备管理员及常驻VPN防护状态链案

## 0. §四.4 界面诱骗一句话自检
> 受害者刚侧载启动一款伪装工具尚未察觉异样，木马已在毫秒级时间内密集调用系统接口盘点本机安装的杀软、MDM、VPN及Play Protect状态，精准查明是否已有其他应用占据Device Admin、无障碍或Always-on VPN后再决定弹出何种定制诱导话术。

## 1. 事件摘要与核心载体
MITRE ATT&CK Mobile v19.1检测分析规范（`AN1784`）系统刻画了现代高对抗Android银行木马与间谍软件在发起端侧界面诱骗前的标准**“安全与权限态势预侦察链（Security Software & Policy Discovery）”**：恶意应用落地后并非盲目弹窗，而是先通过`PackageManager`、子进程`pm list packages`、`DevicePolicyManager`（查询`isDeviceOwnerApp`、`isProfileOwnerApp`、`getActiveAdmins`）、`AppOps`及`Settings.Secure/Global`发起密集脉冲式查询，一次性摸清本机已装AV/EDR/MDM/VPN与Google Play Protect状态，重点核查`BIND_DEVICE_ADMIN`、`BIND_VPN_SERVICE`、`PACKAGE_USAGE_STATS`、`accessibility_enabled`、`default_vpn`与`always_on_vpn`开关——据此动态裁剪前置诱导UI（例如若发现企业MDM或常驻VPN在位则切换逃逸分支或诱导用户先行关闭防护），并将侦察清单快速POST回传C2。

## 2. 端侧交互行为链（4 阶段）
1. 侧载APK启动瞬间调用`QUERY_ALL_PACKAGES`或沙箱子进程执行`pm list packages`枚举全机安全防护、MDM与VPN包名 → 2. 密集查询`DevicePolicyManager.getActiveAdmins()`与`AppOps`核查当前设备管理员、使用情况统计与VPN绑定占用情况 → 3. 读取`Settings.Secure/Global`中的`accessibility_enabled`、`default_vpn`与`always_on_vpn`系统全局配置位 → 4. 将本机防线清单打包快速回传C2，结合`TYPE_WINDOW_STATE_CHANGED`窗口状态监听精准卡点弹出定制化拆盾与索权诱导页

## 3. 权威披露原话与界面诱骗信号
> MITRE ATT&CK Mobile AN1784检测规范指出，Android恶意软件普遍在发起攻击前通过PackageManager、DevicePolicyManager、AppOps与Settings密集探测AV/MDM/Play Protect及BIND_DEVICE_ADMIN、BIND_VPN_SERVICE、accessibility_enabled与always_on_vpn状态并回传C2。

## 4. 3B Agent 端侧防御与检测要点
直接将`AN1784`行为序列编译进端侧HSDR内核/框架层遥测探针：当非安全管理类应用在启动3秒内突发脉冲式并发调用`getActiveAdmins` + 读取`accessibility_enabled`/`always_on_vpn` + 执行`pm list packages`并伴随小包外发时，在首屏诱导页渲染前直接阻断。

## 5. 权威一手信源
- [MITRE ATT&CK Mobile v19.1 Analytic AN1784: Detecting App Probing of Play Protect, BIND_DEVICE_ADMIN, BIND_VPN_SERVICE & Always-On VPN State](https://github.com/AttackForge/TestSuites/blob/main/MITRE/ATT%26CK/MOBILE/mitre_attack_mobile_19_1.json)
