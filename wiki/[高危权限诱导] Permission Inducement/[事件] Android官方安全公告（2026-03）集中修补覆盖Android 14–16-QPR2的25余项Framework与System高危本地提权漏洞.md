---
title: "[事件] Android官方安全公告（2026-03）集中修补覆盖Android 14–16-QPR2的25余项Framework与System高危本地提权漏洞"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-03"
hop: "Hop-130A"
ui_self_check: "2026年3月Android安全公告在Framework与System层单月密集修补25余项High级本地权限提升漏洞（含CVE-2026-0011/0013/0017/0020/0021/0023/0026/0035），均无需额外执行权限与用户交互。"
---

# [事件] Android官方安全公告（2026-03）集中修补覆盖Android 14–16-QPR2的25余项Framework与System高危本地提权漏洞

## 0. §四.4 界面诱骗一句话自检
> 2026年3月Android安全公告在Framework与System层单月密集修补25余项High级本地权限提升漏洞（含CVE-2026-0011/0013/0017/0020/0021/0023/0026/0035），均无需额外执行权限与用户交互。

## 1. 事件摘要与核心载体
Google官方Android Security Bulletin（2026年3月）披露了覆盖Android 14、15、16及16-QPR2的大规模权限边界修复潮：仅Framework与System两个核心层面就集中修补了超过25项高危（High）本地提权（EoP）漏洞（包括CVE-2025-48544/48567/48568/48578/48579/48619/48634/48635/48645/48646与CVE-2026-0011/0013/0017/0020/0021/0023/0026/0034/0035等），其共同特征为“无需额外执行权限、无需用户交互即可导致本地权限提升”，意味着诱导用户安装低权APK后即可在未打补丁设备上直接绕过标准权限授权流程。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者诱导Android 14–16用户通过侧载或第三方渠道安装低权限伪装应用 → 2. 应用保持极简权限清单以躲避受限设置拦截与用户戒心 → 3. 探测设备安全补丁水位低于2026-03-01后触发Framework/System本地提权漏洞（如CVE-2026-0011系列） → 4. 免用户交互获取越权系统能力并静默激活后续数据窃取或持久控屏模块

## 3. 权威披露核心信号与界面诱骗机制
> Android 2026年3月安全公告单月在Framework与System层集中修补25余项免交互高危本地提权漏洞，直指未修补终端的权限边界失效风险。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应将2026-03-05补丁级别纳入Android 14–16基线合规检查，HSDR需对未修补终端上低权应用的异常Binder/System越权调用实施兜底拦截。

## 5. 权威一手信源
- [Android Security Bulletin—March 2026 - AOSP](https://source.android.com/docs/security/bulletin/2026/2026-03-01)
