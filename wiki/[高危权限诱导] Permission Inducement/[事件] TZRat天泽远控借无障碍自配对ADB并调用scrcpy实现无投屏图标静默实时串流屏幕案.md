---
title: "[事件] TZRat天泽远控借无障碍自配对ADB并调用scrcpy实现无投屏图标静默实时串流屏幕案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "罗马尼亚与阿联酋"
date: "2026-12"
hop: "Hop-97A"
ui_self_check: "受害者侧载伪装应用并在引导界面开启无障碍服务后，手机状态栏既未弹出MediaProjection“正在录制或投射屏幕”红点，也未弹出二次录屏确认框，但攻击者已通过无障碍自配对ADB在后台拉起scrcpy高清实时监控整块屏幕。"
---

# [事件] TZRat天泽远控借无障碍自配对ADB并调用scrcpy实现无投屏图标静默实时串流屏幕案

## 0. §四.4 界面诱骗一句话自检
> 受害者侧载伪装应用并在引导界面开启无障碍服务后，手机状态栏既未弹出MediaProjection“正在录制或投射屏幕”红点，也未弹出二次录屏确认框，但攻击者已通过无障碍自配对ADB在后台拉起scrcpy高清实时监控整块屏幕。

## 1. 事件摘要与核心载体
ESET研究团队于2026年12月披露在罗马尼亚与阿联酋活跃的金融动机安卓远控木马TZRat：传统控屏木马调用MediaProjection不仅每次会弹出全屏投屏警告，还会在Android状态栏常驻显眼的录屏/投屏隐私指示图标；TZRat通过社交工程诱导受害者开启AccessibilityService无障碍服务后，利用适配多版本Android UI的自动化导航脚本在后台操控开发者选项完成Android Debug Bridge（ADB）本机配对获取Shell级特权，直接调用合法开源投屏组件`scrcpy`向C2静默串流实时屏幕画面并支持逾百条远控指令，全程零录屏弹窗、零状态栏投屏图标。

## 2. 端侧交互行为链（4 阶段）
1. 在官方商店外诱导目标侧载伪装APK，并在首次启动界面引导开启AccessibilityService无障碍辅助服务 → 2. 无障碍引擎自动识别各主流Android版本设置树，后台导航进入系统开发者选项激活ADB调试获取Shell级权限 → 3. 绕过常规MediaProjection API授权路径，直接在ADB Shell特权上下文拉起合法组件`scrcpy`采集帧缓冲 → 4. 在不触发任何系统录屏确认框且不点亮状态栏投屏隐私指示图标的情况下，向远端控制端实时高清回传屏幕并执行盗刷

## 3. 权威披露原话与界面诱骗信号
> ESET于2026年12月发布的技术报告指出，TZRat利用无障碍服务跨Android主流版本自动导航界面并通过ADB提权至Shell层级，进而调用开源工具scrcpy秘密向C2服务器实时串流受害者屏幕，全程无需申请录屏权限也不会显示状态栏投屏图标。

## 4. 3B Agent 端侧防御与检测要点
结合HSDR严禁任何第三方无障碍服务自动化进入“关于手机/开发者选项”触控点击版本号或无线调试开关，并在端侧监测本机回环ADB会话异常拉起`scrcpy-server`长连接推流的行为。

## 5. 权威一手信源
- [Silent Takeover: New Android Malware TZRat Secretly Streams Screens via ADB & scrcpy - ESET Research](https://www.eset.com/blog/en/research/silent-takeover-new-android-malware-secretly-streams-screens/)
