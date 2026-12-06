---
title: "[事件] Catelites木马伪装系统应用骗取设备管理员后自隐并在桌面生成Gmail与Play及Chrome假快捷图标诱导盗卡案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "俄语区与欧美"
date: "2017-12"
hop: "Hop-93A"
ui_self_check: "受害者点击名为“System Application”的图标批准设备管理员权限后，该图标立即消失但手机主屏幕凭空多出Gmail、Google Play和Chrome三个高仿图标及一条删不掉的通知，点开即被不可关闭的绑卡窗口锁住。"
---

# [事件] Catelites木马伪装系统应用骗取设备管理员后自隐并在桌面生成Gmail与Play及Chrome假快捷图标诱导盗卡案

## 0. §四.4 界面诱骗一句话自检
> 受害者点击名为“System Application”的图标批准设备管理员权限后，该图标立即消失但手机主屏幕凭空多出Gmail、Google Play和Chrome三个高仿图标及一条删不掉的通知，点开即被不可关闭的绑卡窗口锁住。

## 1. 事件摘要与核心载体
Avast与SfyLabs联合披露关联Cron犯罪团伙、瞄准全球逾2,200家金融机构的安卓银行木马Catelites Bot：受害者从恶意广告或钓鱼站下载安装名为“System Application”的APK，点击启动即被要求授予Device Admin设备管理员权限（含锁机、改密与恢复出厂擦除特权）；一旦获批，原图标瞬间隐藏并将手机铃声调至静音以掩盖短信提醒，同时在主屏幕主动创建Gmail、Google Play与Chrome三个高仿镜像快捷图标并常驻不可清除的登录通知——用户点击任一假图标即弹出无法退出的信用卡与动态拉取银行Logo的钓鱼覆盖层。

## 2. 端侧交互行为链（4 阶段）
1. 恶意广告与第三方站点分发名为“System Application”的安装包诱导点击并批准设备管理员权限 → 2. 隐藏主图标并将系统铃声与通知音量强制静音，防止受害者听见后续银行验证短信提示音 → 3. 在桌面自动生成Gmail、Google Play与Chrome三个克隆诱饵图标并常驻不可划除的账号异常通知 → 4. 用户误点桌面假图标或通知即弹出不可退出的绑卡窗及自动匹配2200家银行Logo的钓鱼页面

## 3. 权威披露原话与界面诱骗信号
> Avast威胁实验室报告显示，Catelites以System Application名义骗取具备擦除与改密能力的设备管理员权限后隐藏自身、将手机静音，并在桌面投放Gmail、Google Play和Chrome三个镜像假图标与常驻通知诱骗用户输入信用卡及网银凭据。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR拦截非系统应用安装后隐藏自身入口却调用ShortcutManager批量创建冒充Google核心应用（Gmail/Play/Chrome）图标并强制静音Ringer音量的欺骗行为。

## 5. 权威一手信源
- [New Version of Mobile Malware Catelites Targets 2,200 Financial Institutions via Mirror Icons - Avast Blog](https://blog.avast.com/new-version-of-mobile-malware-catelites-possibly-linked-to-cron-cyber-gang)
- [Catelites Bot Disguised as System Application Creates Fake Google Icons on Homescreen](https://blog.avast.com/consumers-beware-new-malware-catelites-bot-could-be-targeting-your-banking-apps)
