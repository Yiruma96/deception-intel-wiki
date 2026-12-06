---
title: "[APT] Skygofree仿冒移动运营商网络提速页面诱装监控端诱导无障碍与受控无线网连接案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "意大利与欧洲"
date: "2018-01"
hop: "Hop-85A"
ui_self_check: "受害者在仿冒Vodafone与TIM运营商4G提速网页下载侧载应用，启动后看到正在更新网络配置假通知并按钓鱼弹窗提示开启无障碍与后台保护权限。"
---

# [APT] Skygofree仿冒移动运营商网络提速页面诱装监控端诱导无障碍与受控无线网连接案

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒Vodafone与TIM运营商4G提速网页下载侧载应用，启动后看到正在更新网络配置假通知并按钓鱼弹窗提示开启无障碍与后台保护权限。

## 1. 事件摘要与核心载体
意大利商业级监控植入体Skygofree搭建仿冒三大电信运营商的网络配置升级页面诱骗目标侧载安卓安装包，启动后展示正在更新配置假通知并隐藏桌面图标，弹出定制钓鱼提示词诱导开启无障碍服务（AccessibilityService）与通知监听，抓取WhatsApp屏幕消息、在指定地理围栏录音并强制接管Wi-Fi连入受控热点嗅探流量。

## 2. 端侧交互行为链（4 阶段）
1. 仿冒移动运营商网页以升级配置避免断网为由诱导下载侧载安卓安装包 → 2. 启动后弹出伪造运营商配置更新通知隐藏图标并显示定制钓鱼授权提示 → 3. 诱导用户在系统设置开启无障碍服务与受保护后台免清理白名单 → 4. 强制将终端连入攻击者Wi-Fi热点嗅探流量并直接读取屏幕聊天节点与录音

## 3. 权威披露原话与界面诱骗信号
> The payload uses the Android Accessibility Service to get information directly from the displayed elements on the screen, via a command that performs a request with a phishing text displayed to the user to obtain such permission.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR + page-tagger联动拦截仿冒运营商配置升级页的侧载引导、虚假系统更新前台通知及静默Wi-Fi热点强制切换。

## 5. 权威一手信源
- [Skygofree: Following in the footsteps of HackingTeam](https://securelist.com/skygofree-following-in-the-footsteps-of-hackingteam/83603/)
- [Skygofree — a Hollywood-style mobile spy](https://www.kaspersky.com/blog/skygofree-smart-trojan/20717/)
