---
title: "[事件] PoPETS（Panoptispy）实证Android应用内嵌无感录屏与会话回放SDK绕过MediaProjection授权弹窗与状态栏提示窃密"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-07"
hop: "Hop-129A"
ui_self_check: "不同于会弹出系统确认框并显示状态栏提示图标的MediaProjection API，恶意或越界第三方会话回放SDK在应用进程内静默截屏录屏并回传，用户全程无任何权限弹窗与录制感知。"
---

# [事件] PoPETS（Panoptispy）实证Android应用内嵌无感录屏与会话回放SDK绕过MediaProjection授权弹窗与状态栏提示窃密

## 0. §四.4 界面诱骗一句话自检
> 不同于会弹出系统确认框并显示状态栏提示图标的MediaProjection API，恶意或越界第三方会话回放SDK在应用进程内静默截屏录屏并回传，用户全程无任何权限弹窗与录制感知。

## 1. 事件摘要与核心载体
Privacy Enhancing Technologies Symposium（PoPETS）实证研究《Panoptispy: Characterizing Audio and Video Exfiltration from Android Applications》对比了Android官方MediaProjection录屏机制与商业/灰色第三方会话回放（Session-Replay）SDK的隐私外泄差异：官方MediaProjection虽支持跨应用编程录屏，但系统强制要求用户点击同意弹窗并在状态栏显示录制图标；而大量内嵌于正常应用中的第三方SDK通过在应用内部静默截取视图帧与音视频流并回传远端服务器，完全绕开MediaProjection授权提示与状态栏警示，导致用户输入密码、银行卡号等敏感屏幕内容在毫不知情下外泄。

## 2. 端侧交互行为链（4 阶段）
1. 用户安装内嵌第三方会话回放或隐蔽录屏SDK的日常应用 → 2. SDK绕过需要显式系统弹窗与状态栏提示的MediaProjection API，改用进程内视图截帧机制 → 3. 在用户浏览敏感页面、输入账密或填写金融信息时后台静默录制屏幕画面与交互序列 → 4. 将压缩后的屏幕视频流或截图序列加密回传至第三方分析/攻击服务器

## 3. 权威披露核心信号与界面诱骗机制
> PoPETS Panoptispy指出进程内会话回放SDK可完全规避MediaProjection授权弹窗与状态栏指示灯，在用户零感知下外泄敏感屏幕内容。

## 4. 3B Agent 端侧防御与检测要点
端侧SG需在静态扫描阶段识别高危会话回放与无感截屏SDK，金融与密码输入页面应强制启用FLAG_SECURE防截屏标志并由HSDR监测异常高频图像外发。

## 5. 权威一手信源
- [Panoptispy: Characterizing Audio and Video Exfiltration from Android Applications - PoPETS](https://petsymposium.org/popets/2018/popets-2018-0030.pdf)
