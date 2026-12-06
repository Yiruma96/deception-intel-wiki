---
title: "[APT] Bitter组织将Dracarys间谍模块混入Signal源码重打包诱导授予无障碍与通话录音权限案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "南亚与亚太"
date: "2022-08"
hop: "Hop-96B"
ui_self_check: "目标访问高仿Signal官方网站下载加密通讯APK，不仅聊天界面与正版毫无二致，安装后按提示开启用于“增强隐私防护”的无障碍服务及常规音视频通话权限后，后台自定义间谍包已接管屏幕与麦克风。"
---

# [APT] Bitter组织将Dracarys间谍模块混入Signal源码重打包诱导授予无障碍与通话录音权限案

## 0. §四.4 界面诱骗一句话自检
> 目标访问高仿Signal官方网站下载加密通讯APK，不仅聊天界面与正版毫无二致，安装后按提示开启用于“增强隐私防护”的无障碍服务及常规音视频通话权限后，后台自定义间谍包已接管屏幕与麦克风。

## 1. 事件摘要与核心载体
Cyble研究实验室披露南亚活跃APT组织Bitter（T-APT-17）定向投放的Android间谍软件Dracarys：不同于简单的DEX二次注入，攻击者直接获取开源加密通讯软件Signal的完整源代码，将自定义监控包`org.zcode.dracarys`编译融合进正版工程并搭建高仿Signal官方下载站分发（同步仿冒Telegram、WhatsApp与YouTube）；由于应用拥有100%真实的Signal加密收发功能，受害者毫无戒心地批准相机、麦克风、短信、通讯录与存储权限，并按弹窗引导进一步开启AccessibilityService无障碍服务，使木马得以自动点击批准后续权限、静默录音拍照及窃取机密文件。

## 2. 端侧交互行为链（4 阶段）
1. 架设像素级克隆的Signal官方下载门户，定向诱导目标下载混入`org.zcode.dracarys`源码编译的木马化APK → 2. 呈现完整可用的正版Signal注册与端到端聊天界面，借正常通讯需求获取相机、麦克风、通讯录与短信权限 → 3. 弹出附加引导提示诱导用户在系统设置中开启自定义AccessibilityService无障碍辅助服务 → 4. 利用无障碍自动放行额外敏感操作，后台按C2指令执行环境监听、通话记录搜刮、静默拍照与文件回传

## 3. 权威披露原话与界面诱骗信号
> Cyble威胁分析报告披露，Bitter APT通过高仿Signal官网分发直接在正版开源代码中植入org.zcode.dracarys模块编译而成的Dracarys间谍应用，利用完整的聊天体验骗取音视频通讯权限并诱导开启无障碍服务实施深度监控。

## 4. 3B Agent 端侧防御与检测要点
通过SG对宣称Signal、Telegram等知名开源IM的客户端实施官方发布签名强绑定校验，凡检测到非官方证书签名且内部包含陌生AccessibilityService组件的重编译包立即阻断安装。

## 5. 权威一手信源
- [Bitter APT Group Using Dracarys Android Spyware Compiled into Trojanized Signal App - Cyble](https://cyble.com/blog/bitter-apt-group-using-dracarys-android-spyware/)
