---
title: "[APT] 中亚Sandcat关联间谍软件BoneSpy与两阶段PlainGnome伪装本地应用诱导获取通知与通话录音及截屏监控案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "中亚俄语区（乌兹别克斯坦、哈萨克斯坦、塔吉克斯坦与吉尔吉斯斯坦）"
date: "2024-12"
hop: "Hop-105A"
ui_self_check: "中亚俄语用户在手机上安装伪装日常服务或运营商工具的单包BoneSpy或两阶段PlainGnome并按界面提示批准通知、麦克风、相机与存储权限后，手机状态栏全部应用通知、环境录音、双向通话录音与屏幕截图均被持续回传。"
---

# [APT] 中亚Sandcat关联间谍软件BoneSpy与两阶段PlainGnome伪装本地应用诱导获取通知与通话录音及截屏监控案

## 0. §四.4 界面诱骗一句话自检
> 中亚俄语用户在手机上安装伪装日常服务或运营商工具的单包BoneSpy或两阶段PlainGnome并按界面提示批准通知、麦克风、相机与存储权限后，手机状态栏全部应用通知、环境录音、双向通话录音与屏幕截图均被持续回传。

## 1. 事件摘要与核心载体
Lookout威胁实验室揭露与乌兹别克斯坦国家安全部门（关联APT组织`Sandcat`）相关的两款Android定向监控家族`BoneSpy`（源自开源`DroidWatcher`深度演进）与全新自研两阶段间谍框架`PlainGnome`：攻击者面向乌兹别克斯坦、哈萨克斯坦、塔吉克斯坦与吉尔吉斯斯坦的俄语政企及民间目标投放本地化主题伪装APK；其中`PlainGnome`采用首阶段加载器诱导安装二阶段核心包的拆分架构以躲避静态查杀，落地后通过仿冒正常功能界面诱导目标授予通知读取（Notifications）、麦克风、摄像头、位置与通话记录权限（并尝试探测获取root权限），实现全天候采集状态栏通知消息、环境语音、双向电话录音、相机静默拍照、屏幕截图与浏览器历史。

## 2. 端侧交互行为链（4 阶段）
1. 针对中亚四国俄语目标定向投递伪装本地实用服务的单包`BoneSpy`或两阶段拆分加载器`PlainGnome` → 2. 执行反动态沙箱环境自检，`PlainGnome`首阶段引导用户在端侧释放安装二阶段主监控组件 → 3. 结合俄语本地化界面引导用户批准通知读取、麦克风录音、摄像头、精确定位与短信通讯录权限 → 4. 持续截取跨应用状态栏通知、录制双向通话与周围环境音、抓拍屏幕截图与前后置照片加密回传C2

## 3. 权威披露原话与界面诱骗信号
> Lookout Threat Lab调查披露，关联中亚情报机构的Android间谍家族BoneSpy与两阶段部署的PlainGnome针对俄语用户实施监控，在通过反分析检查并获取权限后全量采集系统通知、环境与通话录音、相机照片、屏幕截图及短信记录。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层识别携带`DroidWatcher`衍生代码特征或两阶段本地解包安装链的未认证俄语工具包，并对后台无界面服务并发调用通知监听、通话音频源（`VOICE_CALL`/`MIC`）持续录制与周期性截屏的间谍行为执行实时告警。

## 5. 权威一手信源
- [Lookout Discovers PlainGnome Two-Stage Deployment & BoneSpy Central Asian Android Surveillanceware](https://www.lookout.com/threat-intelligence/article/gamaredon-russian-android-surveillanceware)
