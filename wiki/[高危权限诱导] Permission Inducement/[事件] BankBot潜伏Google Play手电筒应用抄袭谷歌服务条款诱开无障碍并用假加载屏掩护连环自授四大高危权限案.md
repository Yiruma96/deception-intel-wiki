---
title: "[事件] BankBot潜伏Google Play手电筒应用抄袭谷歌服务条款诱开无障碍并用假加载屏掩护连环自授四大高危权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "美欧与全球"
date: "2017-11"
hop: "Hop-93A"
ui_self_check: "用户从Google Play下载真实能照明的手电筒或纸牌游戏后，屏幕弹出照搬谷歌官方服务条款正文的“Google Service”无障碍请求框，点同意后假更新进度条挡住视线，底层瞬间自动开启未知来源、设备管理员、默认短信与悬浮窗。"
---

# [事件] BankBot潜伏Google Play手电筒应用抄袭谷歌服务条款诱开无障碍并用假加载屏掩护连环自授四大高危权限案

## 0. §四.4 界面诱骗一句话自检
> 用户从Google Play下载真实能照明的手电筒或纸牌游戏后，屏幕弹出照搬谷歌官方服务条款正文的“Google Service”无障碍请求框，点同意后假更新进度条挡住视线，底层瞬间自动开启未知来源、设备管理员、默认短信与悬浮窗。

## 1. 事件摘要与核心载体
ESET与Avast联合追踪潜入Google Play（伪装成Tornado FlashLight手电筒、天气与纸牌游戏）瞄准花旗、大通、富国等大行的BankBot新变种：应用保留真实手电筒照明功能潜伏，随后弹出激活名为“Google Service”的无障碍提示，并在无障碍说明栏直接照搬Google正版服务条款消除用户疑虑；一旦获批，木马立即投射全屏虚假“正在加载更新”遮罩挡住屏幕，在底层高速自动点击完成“允许未知来源安装 → 释放安装核心载荷 → 激活System update设备管理员 → 设为默认短信应用 → 开启悬浮窗覆盖”五连跳。

## 2. 端侧交互行为链（4 阶段）
1. 携带真实照明功能的手电筒与纸牌应用上架Google Play潜伏并在延时后触发权限诱导窗 → 2. 在系统无障碍面板伪装“Google Service”并粘贴Google官方服务条款诱导用户开启开关 → 3. 弹出全屏虚假系统更新加载遮罩挡住视线，掩护底层无障碍引擎高速自动点击系统设置 → 4. 一键连环自授未知来源装包、设备管理员、默认短信应用与悬浮窗权限，全面劫持网银与2FA短信

## 3. 权威披露原话与界面诱骗信号
> ESET与Avast披露，潜入Google Play手电筒应用的BankBot创建名为Google Service且套用谷歌原版服务条款说明的无障碍项诱骗用户开启，随后用虚假加载界面遮挡屏幕，后台自动点击包揽未知来源安装、设备管理员、默认短信与悬浮窗四大特权。

## 4. 3B Agent 端侧防御与检测要点
结合SG + page-tagger对无障碍服务Label/Description冒用Google官方品牌与条款文本实施相似度阻断，并由HSDR在检测到遮罩层下连续跨设置页模拟点击授权时立即冻结无障碍通道。

## 5. 权威一手信源
- [BankBot Trojan Returns to Google Play Hiding Behind Fake Loading Screen & Google Terms - ESET](https://www.eset.com/blog/en/home-topics/device-protection/banking-trojan-returns-google-play/)
- [Mobile Banking Trojan BankBot Sneaks into Google Play Flashlight Apps - Avast Blog](https://blog.avast.com/mobile-banking-trojan-sneaks-into-google-play-targeting-wells-fargo-chase-and-citibank-customers)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Hawkshaw_SecurItSystemSettings_3dc2f2a2|[sample] Android_Hawkshaw_SecurItSystemSettings_3dc2f2a2（Hawkshaw隐私外壳SecurIt：服务冒名System Settings+取消无效连环索六权+受限设置引导）]]（`sha256:3dc2f2a20063` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Hawkshaw_TrojanSignal80PermBuzz_62078c70|[sample] Android_Hawkshaw_TrojanSignal80PermBuzz_62078c70（商业间谍软件Hawkshaw重打包Signal官方包名80权限Buzz：全链取消无效重弹+全系统击键入库）]]（`sha256:62078c7099dd` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Hawkshaw_CancelStillAdvances_1f5850b3|[sample] Android_Hawkshaw_CancelStillAdvances_1f5850b3（商业间谍软件Hawkshaw伪装System Settings：点击取消按钮仍强行推进下一项高危授权并最终隐藏图标）]]（`sha256:1f5850b3a38d` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Hawkshaw_AppleProtect7PermChain_4e0bcfc8|[sample] Android_Hawkshaw_AppleProtect7PermChain_4e0bcfc8（商业间谍软件Hawkshaw伪装AppleProtect：onActivityResult死循环逼开无障碍后七连索取全量监控权）]]（`sha256:4e0bcfc83f8a` · 本地APK与审计目录已落盘）
