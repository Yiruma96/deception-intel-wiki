---
title: "[事件] Android XR眼动与面部与手部追踪高危权限规范（2026-10更新）：空间计算时代凝视窃密与虚拟键盘密码侧信道诱导面"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-146A"
ui_self_check: "2026年10月28日更新的Android XR权限规范将EYE_TRACKING_FINE、EYE_TRACKING_COARSE、FACE_TRACKING与HAND_TRACKING全部定性为运行时危险权限，前瞻揭示空间计算设备上诱骗眼动与手部关节追踪权限推断虚拟键盘密码的新型诱导面。"
---

# [事件] Android XR眼动与面部与手部追踪高危权限规范（2026-10更新）：空间计算时代凝视窃密与虚拟键盘密码侧信道诱导面

## 0. §四.4 界面诱骗一句话自检
> 2026年10月28日更新的Android XR权限规范将EYE_TRACKING_FINE、EYE_TRACKING_COARSE、FACE_TRACKING与HAND_TRACKING全部定性为运行时危险权限，前瞻揭示空间计算设备上诱骗眼动与手部关节追踪权限推断虚拟键盘密码的新型诱导面。

## 1. 事件摘要与核心载体
Android Developers官方《Understand permissions for XR》（2026年10月28日更新）首次系统界定了Android XR头显与空间计算设备的生物交互危险权限矩阵：包括精细眼动凝视追踪（EYE_TRACKING_FINE，用于注视点选择与输入交互）、粗粒度眼动（EYE_TRACKING_COARSE）、面部微表情追踪（FACE_TRACKING）与手部关节姿态/速度网格追踪（HAND_TRACKING），全部归类为必须运行时授权的危险权限。在空间计算端安全视角下，恶意XR小游戏或假效率工具一旦以“沉浸式优化/虚拟形象驱动”话术诱获EYE_TRACKING_FINE与HAND_TRACKING权限，即可通过注视轨迹与手指捏合坐标重建用户在虚拟键盘上输入的PIN码与密码。

## 2. 端侧交互行为链（4 阶段）
1. 伪装为免费XR影院、空间桌面或沉浸式游戏的恶意Android XR应用启动即弹出“开启眼动与手势高清渲染”引导弹窗 → 2. 诱骗用户在运行时权限对话框中一次性授予EYE_TRACKING_FINE、FACE_TRACKING与HAND_TRACKING三项危险权限 → 3. 获权后恶意应用持续采集用户眼动凝视落点与手部关节网格坐标，结合空间输入时机实施侧信道推理还原虚拟键盘密码、生物情绪特征与敏感浏览内容 → 4. 端侧防线需对非核心交互场景申请精细眼动/手部网格权限及在输入密码阶段后台活跃采集XR传感器数据的应用触发强隔离

## 3. 权威披露核心信号与界面诱骗机制
> Android XR 2026年10月权限规范将精细眼动、面部与手部关节追踪全部列为危险权限，防范空间计算时代凝视与手势侧信道窃密。

## 4. 3B Agent 端侧防御与检测要点
空间计算终端HSDR应在系统虚拟密码键盘或支付弹窗拉起期间强制暂停第三方应用的EYE_TRACKING_FINE与HAND_TRACKING数据流，并对无关类XR应用过度索权预警。

## 5. 权威一手信源
- [Understand permissions for XR - Android Developers](https://developer.android.com/develop/xr/permissions)
