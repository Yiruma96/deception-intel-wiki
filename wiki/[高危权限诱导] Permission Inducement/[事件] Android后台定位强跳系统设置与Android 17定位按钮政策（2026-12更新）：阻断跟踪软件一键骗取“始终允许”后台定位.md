---
title: "[事件] Android后台定位强跳系统设置与Android 17定位按钮政策（2026-12更新）：阻断跟踪软件一键骗取“始终允许”后台定位"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-149A"
ui_self_check: "2026年12月4日更新的Android定位与后台定位权限指南明确Android 11+弹窗彻底移除“始终允许”选项（强制跳转系统设置页手动修改）并推出周期性后台定位提醒，且Android 17（API 37）对会话型定位推行系统定位按钮政策，重塑追踪型间谍软件的诱权链。"
---

# [事件] Android后台定位强跳系统设置与Android 17定位按钮政策（2026-12更新）：阻断跟踪软件一键骗取“始终允许”后台定位

## 0. §四.4 界面诱骗一句话自检
> 2026年12月4日更新的Android定位与后台定位权限指南明确Android 11+弹窗彻底移除“始终允许”选项（强制跳转系统设置页手动修改）并推出周期性后台定位提醒，且Android 17（API 37）对会话型定位推行系统定位按钮政策，重塑追踪型间谍软件的诱权链。

## 1. 事件摘要与核心载体
综合Android Developers官方《Request background location》（2026年12月4日更新）与《Request location permissions》：针对追踪型间谍软件（Stalkerware）与灰产数据经纪SDK滥用后台精准定位，Android 11+彻底从运行时弹窗中移除了“始终允许（Allow all the time）”选项，迫使应用先解释原因再引导用户跳转系统设置页手动切换，并由系统定期推送后台定位持续访问提醒通知；更进一步，官方文档披露针对Android 17（API 37）及更高版本的会话型定位应用，Google Play政策将强制要求使用系统Location Button临时授权。追踪类木马因此普遍编写分步图文引导页，诱导受害者手点进入系统定位页改选“始终允许”并勾掉系统提醒通知。

## 2. 端侧交互行为链（4 阶段）
1. 追踪型间谍软件或灰产SDK试图在后台24小时静默采集受害者精确GPS轨迹 → 2. 在Android 11+上运行时弹窗仅提供“使用应用时允许/仅限这一次”，无法一键获取ACCESS_BACKGROUND_LOCATION → 3. 恶意应用随即弹出定制引导页（甚至调用getBackgroundPermissionOptionLabel()动态拼接本地化文案），以“确保防丢/精准天气/防诈骗定位”为借口诱导用户进入系统设置勾选“始终允许” → 4. 端侧page-tagger与HSDR应对非导航/非家庭防丢类侧载应用引导开启“始终允许”后台定位并诱导关闭定位提醒通知的行为触发告警

## 3. 权威披露核心信号与界面诱骗机制
> Android 11+将后台定位“始终允许”移出弹窗强制跳转设置并引入定期提醒，Android 17更推行Location Button政策，持续压缩追踪型间谍软件诱权空间。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应审查非地图/非出行类侧载应用申请ACCESS_BACKGROUND_LOCATION与ACCESS_FINE_LOCATION组合，并在用户收到系统后台定位提醒时协助一键回收。

## 5. 权威一手信源
- [Request background location | Sensors and location - Android Developers](https://developer.android.com/develop/sensors-and-location/location/permissions/background)
- [Request location permissions | Sensors and location - Android Developers](https://developer.android.com/develop/sensors-and-location/location/permissions)
