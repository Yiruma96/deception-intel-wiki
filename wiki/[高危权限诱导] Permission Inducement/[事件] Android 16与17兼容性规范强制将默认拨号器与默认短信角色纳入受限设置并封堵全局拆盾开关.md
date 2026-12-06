---
title: "[事件] Android 16与17兼容性规范强制将默认拨号器与默认短信角色纳入受限设置并封堵全局拆盾开关"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-97A"
ui_self_check: "针对黑产电话客服手把手教受害者一键关停受限设置并将侧载诈骗APK设为默认电话或默认短信应用的套路，Android 16与17底层兼容性规范强制默认锁死RoleManager角色切换且严禁OEM提供一刀切关闭受限设置的全局入口。"
---

# [事件] Android 16与17兼容性规范强制将默认拨号器与默认短信角色纳入受限设置并封堵全局拆盾开关

## 0. §四.4 界面诱骗一句话自检
> 针对黑产电话客服手把手教受害者一键关停受限设置并将侧载诈骗APK设为默认电话或默认短信应用的套路，Android 16与17底层兼容性规范强制默认锁死RoleManager角色切换且严禁OEM提供一刀切关闭受限设置的全局入口。

## 1. 事件摘要与核心载体
Google在2025年底至2026年12月相继发布的《Android 16 / Android 17 兼容性定义文档（CDD §9.8）》中，针对近年语音钓鱼木马（FakeCalls等）与短信窃密木马绕过无障碍转而诱导切换系统角色的高发态势作出强制架构收口：规范明确将`RoleManager.ROLE_DIALER`（默认拨号器）、`RoleManager.ROLE_SMS`（默认短信应用）以及SMS运行时权限组与无障碍、通知监听一并纳入受限设置（Restricted Settings）强制保护范围；要求所有兼容设备必须默认开启受限设置（`[9.8/H-0-2]`），逐应用独立完成高摩擦用户确认（`[9.8/H-0-3]`），且强烈要求OEM厂商不得提供任何允许用户一次性为所有侧载应用全局关闭受限设置的界面开关。

## 2. 端侧交互行为链（4 阶段）
1. 早期黑产在无障碍与通知监听受阻后，转向诱导受害者在首屏一键点选将侧载木马设为`ROLE_DIALER`默认电话或`ROLE_SMS`默认短信 → 2. 部分诈骗剧本更利用个别系统全局兼容开关，通过语音电话教受害者一次性解除全部未知应用的受限设置保护 → 3. Android 16与Android 17 CDD §9.8从系统兼容性强制标准层将默认拨号器、默认短信与短信运行时权限统一关进受限设置笼子 → 4. 封堵“全局一键解封受限设置”UI入口并强制逐包二次身份核验，迫使黑产转向会话式安装器或本机ADB提权对抗

## 3. 权威披露原话与界面诱骗信号
> Android 16与Android 17官方兼容性定义文档（CDD §9.8）明确规定，设备必须默认启用受限设置覆盖RoleManager.ROLE_DIALER与ROLE_SMS及短信权限组，对每个受限应用单独执行用户确认，且不得提供为全部应用批量关闭受限设置的界面入口。

## 4. 3B Agent 端侧防御与检测要点
端侧3B Agent应紧跟Android 16/17 CDD基线，重点监控黑产为规避`ROLE_DIALER`/`ROLE_SMS`受限设置锁死而衍生的双阶段Session-based自安装Dropper及诱导进入应用信息页单独点击“允许受限设置”的分步图文话术。

## 5. 权威一手信源
- [Android 17 Compatibility Definition Document (§9.8 Restricted Settings for ROLE_DIALER & ROLE_SMS) - AOSP](https://source.android.com/docs/compatibility/17/android-17-cdd)
- [Android 16 Compatibility Definition Document (§9.8 Privacy & Restricted Settings Mandates) - AOSP](https://source.android.com/docs/compatibility/16/android-16-cdd)
