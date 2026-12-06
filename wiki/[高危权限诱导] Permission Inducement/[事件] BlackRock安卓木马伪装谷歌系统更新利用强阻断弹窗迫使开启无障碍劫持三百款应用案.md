---
title: "[事件] BlackRock安卓木马伪装谷歌系统更新利用强阻断弹窗迫使开启无障碍劫持三百款应用案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧美与全球"
date: "2020-07"
hop: "Hop-83B"
ui_self_check: "受害者在打开伪装谷歌系统更新组件的启动界面时，被反复循环弹出且无法绕过的必须启用系统更新无障碍服务才能完成安全升级强阻断提示框迫使，开启了无障碍服务权限并导致后续底层权限被自动静默授予。"
---

# [事件] BlackRock安卓木马伪装谷歌系统更新利用强阻断弹窗迫使开启无障碍劫持三百款应用案

## 0. §四.4 界面诱骗一句话自检
> 受害者在打开伪装谷歌系统更新组件的启动界面时，被反复循环弹出且无法绕过的必须启用系统更新无障碍服务才能完成安全升级强阻断提示框迫使，开启了无障碍服务权限并导致后续底层权限被自动静默授予。

## 1. 事件摘要与核心载体
安卓木马BlackRock伪装系统更新组件，借强阻断弹窗迫使用户开启无障碍服务以自授底层权限，自动退回系统设置与杀软界面并向三百余款应用注入钓鱼层。

## 2. 端侧交互行为链（4 阶段）
1. 仿冒谷歌系统更新组件诱骗用户安装恶意安卓应用 → 2. 启动后循环弹出强阻断提示迫使受害者手动开启无障碍服务 → 3. 利用无障碍特权自动静默授予短信、悬浮窗等全部所需运行时权限 → 4. 强制关闭杀毒软件与系统设置页面并对三百余款社交金融应用覆盖钓鱼

## 3. 权威披露原话与界面诱骗信号
> Once the user grants the requested Accessibility Service privilege, BlackRock starts by granting itself additional permissions.

## 4. 3B Agent 端侧防御与检测要点
端侧检测智能体应监控无障碍服务对系统设置与安全软件界面的强制返回拦截动作，提供受保护的紧急卸载通道。

## 5. 权威一手信源
- [BlackRock - the Trojan that wanted to get them all - Threat Fabric](https://www.threatfabric.com/blogs/blackrock_the_trojan_that_wanted_to_get_them_all)
