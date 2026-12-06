---
title: "[事件] 安卓恶意软件滥用无障碍服务静默代装合法跨端短信同步工具Pushbullet借白应用通道代理劫持全量短信案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-11"
hop: "Hop-102A"
ui_self_check: "受害者仅向一款不含任何短信权限声明的伪装工具授予了无障碍服务，手机既未弹出短信权限申请也未更换默认短信应用，后台却被自动静默安装并登录了正版跨端工具Pushbullet，导致收发短信被合法白应用全量同步至攻击者电脑。"
---

# [事件] 安卓恶意软件滥用无障碍服务静默代装合法跨端短信同步工具Pushbullet借白应用通道代理劫持全量短信案

## 0. §四.4 界面诱骗一句话自检
> 受害者仅向一款不含任何短信权限声明的伪装工具授予了无障碍服务，手机既未弹出短信权限申请也未更换默认短信应用，后台却被自动静默安装并登录了正版跨端工具Pushbullet，导致收发短信被合法白应用全量同步至攻击者电脑。

## 1. 事件摘要与核心载体
Android运行时取证与隐蔽攻击研究揭示一种绕过Android短信权限收紧与Restricted Settings角色审查的“借白应用杀人（Living-off-the-Trusted-App）”高阶权限诱导模式：恶意APK自身在`AndroidManifest.xml`中完全不声明`READ_SMS`/`SEND_SMS`或默认短信角色（从而在静态扫描与商店/安全守护检查中显得无害），仅诱导用户为其开启无障碍服务；获权后，木马在后台静默拉起安装拥有合法数字签名与正常跨端同步业务的正版应用（如`Pushbullet`等`SMSonPC`工具），利用无障碍自动化模拟点击替该白应用授予短信权限并自动填入攻击者预先控制的账号完成绑定——此后受害者手机收发的所有短信与验证码均经正版白应用的合法加密云通道实时双向代理至攻击者远端PC，极大提高了溯源与流量检测难度。

## 2. 端侧交互行为链（4 阶段）
1. 投放Manifest零短信权限声明的轻量伪装工具，单一焦点诱导用户在设置中开启无障碍服务 → 2. 借助无障碍UI自动化能力在后台静默下载安装正版签名跨端消息同步白应用（如`Pushbullet`） → 3. 自动代点系统运行时授权弹窗赋予该合法白应用短信读写权限，并自动填入攻击者云账号完成设备配对登录 → 4. 恶意主程序退居静默，由合法白应用通过官方云API替攻击者远程代收全部银行OTP并利用受害者号码对外匿名发信（SMS Crime-Proxy）

## 3. 权威披露原话与界面诱骗信号
> Android实时内存取证研究证实，攻击者可利用用户授予的无障碍服务静默安装Pushbullet等合法SMSonPC跨端同步应用并自动登录受控账号，无需抢占默认短信应用即可通过合法白应用通道远程完全控制受害者手机的短信收发。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR + 3B Agent构建跨进程因果归因图：当监测到刚获取无障碍服务的应用在无真实物理触控下静默拉起安装第三方跨端同步/远控白应用（如Pushbullet、AirDroid）并代点授予高敏权限与账号登录时，立即判定为无障碍寄生代理攻击并阻断配对。

## 5. 权威一手信源
- [Real-Time Triggering of Android Memory Dumps for Stealthy Attack Investigation: Accessibility Silent SMSonPC Pushbullet Hijack - ResearchGate](https://www.researchgate.net/publication/349752822_Real-Time_Triggering_of_Android_Memory_Dumps_for_Stealthy_Attack_Investigation)
