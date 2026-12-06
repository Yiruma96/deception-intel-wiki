---
title: "[事件] Dendroid商业远控工具捆绑正版安卓应用绕过商店初审弹窗索取密码并接管相机录音与短信案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧美与全球"
date: "2014-03"
hop: "Hop-95A"
ui_self_check: "用户从应用市场下载重打包进正版工具或游戏内的应用批准相机、录音与短信权限后，运行期不仅被弹出原生样式密码输入框套取口令，后台还能静默录像录音、拦截删除通话记录与代拨电话。"
---

# [事件] Dendroid商业远控工具捆绑正版安卓应用绕过商店初审弹窗索取密码并接管相机录音与短信案

## 0. §四.4 界面诱骗一句话自检
> 用户从应用市场下载重打包进正版工具或游戏内的应用批准相机、录音与短信权限后，运行期不仅被弹出原生样式密码输入框套取口令，后台还能静默录像录音、拦截删除通话记录与代拨电话。

## 1. 事件摘要与核心载体
赛门铁克与安全研究人员披露地下市场售价300美元、自带APK捆绑注入器并率先突破Google Bouncer动态沙箱的安卓远控套件Dendroid：攻击者将远控模块无缝绑定至合法应用诱导用户安装并一次性批准相机、麦克风、通话与短信权限；除具备反模拟器检测、静默拍照录像、通话录音与短信拦截外，还支持按指令在受害手机直接弹出GUI密码询问框诱骗机主输入账户口令。

## 2. 端侧交互行为链（4 阶段）
1. 使用配套APK捆绑器将Dendroid远控代码注入正版应用并凭借反沙箱检测混入应用商店 → 2. 借宿主应用功能掩护诱导用户在安装时批准相机拍摄、麦克风录音、外呼与短信拦截权限 → 3. 按远控面板指令在端侧直接拉起交互式密码对话框诱骗用户输入敏感账号凭据 → 4. 后台静默接管前后摄像头录像、录制拨出通话、拦截转发短信并抹除通话记录痕迹

## 3. 权威披露原话与界面诱骗信号
> MITRE ATT&CK与赛门铁克分析记录显示，商业安卓远控Dendroid支持捆绑合法应用绕过商店检测，不仅可接管摄像头录像、录制通话与控制短信，还能主动弹出GUI对话框向用户索要密码。

## 4. 3B Agent 端侧防御与检测要点
通过端侧SG识别重打包捆绑特征与HTTP面板轮询指令集，并由HSDR阻断后台服务无前台交互上下文静默唤醒摄像头/麦克风及篡改删除CallLog通话记录。

## 5. 权威一手信源
- [MITRE ATT&CK Software S0301: Dendroid Android RAT GUI Password Prompt & Audio/Video Capture](https://attack.mitre.org/software/S0301/)
- [Dendroid Android Remote Administration Tool Binder & Bouncer Evasion Overview](https://en.wikipedia.org/wiki/Dendroid_(malware))
