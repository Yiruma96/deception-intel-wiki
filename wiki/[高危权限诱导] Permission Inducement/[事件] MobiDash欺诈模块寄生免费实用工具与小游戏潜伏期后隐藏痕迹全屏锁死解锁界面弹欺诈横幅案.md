---
title: "[事件] MobiDash欺诈模块寄生免费实用工具与小游戏潜伏期后隐藏痕迹全屏锁死解锁界面弹欺诈横幅案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "美洲与俄语区及中东东南亚"
date: "2015-01"
hop: "Hop-90B"
ui_self_check: "受害者安装免费小游戏或系统小工具正常使用一段时间后，每次点亮解锁手机屏幕或切换正常应用时均被来历不明的全屏欺诈广告与虚假中奖更新页强行打断。"
---

# [事件] MobiDash欺诈模块寄生免费实用工具与小游戏潜伏期后隐藏痕迹全屏锁死解锁界面弹欺诈横幅案

## 0. §四.4 界面诱骗一句话自检
> 受害者安装免费小游戏或系统小工具正常使用一段时间后，每次点亮解锁手机屏幕或切换正常应用时均被来历不明的全屏欺诈广告与虚假中奖更新页强行打断。

## 1. 事件摘要与核心载体
卡巴斯基与安全机构追踪长期活跃于拉美、中东、东欧与东南亚的安卓隐蔽覆盖模块Adware.AndroidOS.MobiDash：攻击者将该模块打包进免费小游戏、壁纸与手电筒工具诱导用户安装授予网络与显示在其他应用上层权限；为防止用户将弹窗与刚装的应用关联，模块常设置延迟潜伏期再激活，监听屏幕点亮解锁广播在顶层弹出全屏虚假系统警告或欺诈推广页。

## 2. 端侧交互行为链（4 阶段）
1. 捆绑在免费手电筒、壁纸与休闲小游戏中诱骗用户安装并授予悬浮显示等权限 → 2. 安装初期保持静默仅展示正常工具与游戏界面切断用户的异常归因联想 → 3. 潜伏期满激活后台服务监听屏幕解锁与应用切换广播拉取远端欺诈页面配置 → 4. 在主屏与第三方应用上方频繁叠加全屏欺诈广告与伪造清理更新诱导点击

## 3. 权威披露原话与界面诱骗信号
> Applications embedding the Adware.AndroidOS.Mobidash module disguise themselves as benign utilities or games, wait silently after installation, and then aggressively display full-screen intrusive overlays across the Android interface.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR追踪延迟激活型SYSTEM_ALERT_WINDOW全屏悬浮窗的真实宿主包名并在弹窗角落显式标注来源应用提供一键撤权卸载入口。

## 5. 权威一手信源
- [Adware.AndroidOS.Mobidash Overlay Module Technical Profile](https://threats.kaspersky.com/en/threat/Adware.AndroidOS.Mobidash/)
