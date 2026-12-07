# [事件] MITRE ATT&CK Android隐藏应用图标规范（T1628.001）：Android 10+系统防隐身限制与恶意Dropper无Launcher Activity隐蔽驻留对抗

- **追踪批次**：`Hop-164A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：MITRE ATT&CK移动子技术规范T1628.001（Hide Artifacts: Suppress Application Icon）明确Android 10+收紧隐藏桌面图标机制后，恶意应用仍可通过不声明Launcher Activity（配合双App Dropper唤醒）或零图标透明名称伪装实现安装即“隐身”，直接支撑银行木马骗权后的长期潜伏。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Hide Artifacts: Suppress Application Icon (T1628.001)》技术规范：早期Android木马在骗取无障碍或设备管理器权限后普遍调用`setComponentEnabledSetting`一键隐藏桌面图标。自Android 10起系统收紧了该机制，仅当应用属于系统应用、未申请任何权限或根本**不包含Launcher Activity**时图标才会完全隐藏。为此现代双阶段Dropper与PixPirate、Vultur等木马演化出新对抗策略：二阶段核心木马APK刻意不声明主桌面Launcher Activity（由一阶段外壳通过显式Intent拉起），或在诱导完成授权后弹出“安装失败/组件已合并至系统设置”的假提示语，使受害者在桌面找不到图标而误以为软件未装上，实则已在后台持无障碍权限长期运行。

## 2. 端侧四阶段交互链

1. 受害者受诱导安装一阶段Dropper外壳，外壳经由侧载或SessionInstaller安装刻意不声明Launcher Activity的二阶段核心木马APK → 2. 外壳拉起核心木马的权限引导页，骗取受害者开启无障碍服务或通知监听权限 → 3. 授权完成后，木马弹出“组件不兼容已自动移除”或“已集成至系统安全服务”的假提示并关闭自身界面 → 4. 受害者回到桌面发现找不到任何对应图标，误以为已清理干净，而无图标核心木马持续在后台潜伏盗刷

## 3. 核心要点提炼

> 无Launcher Activity的二阶段侧载APK配合“已自动移除/集成至系统”假文案，成为绕过Android 10+防隐身限制的核心潜伏手段。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在侧载安装与常规体检中重点高亮展示“无桌面Launcher图标（或空白名/透明图标）但持有无障碍、通知监听、设备管理或悬浮窗等高危权限”的隐身应用清单；3B Agent应对任何无桌面图标却刚获取高危权限的新装包立即弹出强清理建议。

## 5. 一手验证来源

- [Hide Artifacts: Suppress Application Icon, Sub-technique T1628.001 - MITRE ATT&CK](https://attack.mitre.org/techniques/T1628/001/)
