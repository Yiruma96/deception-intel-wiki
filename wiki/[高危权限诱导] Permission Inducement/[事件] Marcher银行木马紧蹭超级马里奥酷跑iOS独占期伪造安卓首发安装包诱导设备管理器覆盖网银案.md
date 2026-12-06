---
title: "[事件] Marcher银行木马紧蹭超级马里奥酷跑iOS独占期伪造安卓首发安装包诱导设备管理器覆盖网银案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-01"
hop: "Hop-90B"
ui_self_check: "手游玩家在Super Mario Run仅上架iOS而安卓版尚未发布期间，从网页广告下载所谓Android抢先版安装包，启动即被要求激活设备管理器权限并在打开网银或Play商店时弹出假信用卡登记页。"
---

# [事件] Marcher银行木马紧蹭超级马里奥酷跑iOS独占期伪造安卓首发安装包诱导设备管理器覆盖网银案

## 0. §四.4 界面诱骗一句话自检
> 手游玩家在Super Mario Run仅上架iOS而安卓版尚未发布期间，从网页广告下载所谓Android抢先版安装包，启动即被要求激活设备管理器权限并在打开网银或Play商店时弹出假信用卡登记页。

## 1. 事件摘要与核心载体
Zscaler披露老牌安卓银行木马Marcher紧跟任天堂现象级手游《Super Mario Run》平台独占时间差的精准社工波次：由于该游戏初期仅登录苹果iOS，攻击者在网页投放“Super Mario Run安卓版免费下载”推广页面诱导心急玩家开启未知来源侧载；玩家启动顶着马里奥图标的应用时首屏直接索取BIND_DEVICE_ADMIN设备管理员及短信覆盖权限，获批后并无真实游戏内容，而是在监测到主流手机银行与Google Play启动时瞬间覆盖信用卡与账密钓鱼页。

## 2. 端侧交互行为链（4 阶段）
1. 利用任天堂Super Mario Run仅限iOS首发的平台空窗期搭建安卓抢先版钓鱼下载页 → 2. 诱导玩家关闭未知来源安装拦截侧载顶着高清马里奥图标与名称的Marcher安装包 → 3. 首次打开立即拉起系统激活设备管理器确认框与敏感权限请求防止用户轻易卸载 → 4. 后台轮询前台应用并在机主打开手机银行或Google Play商店时叠加像素级克隆绑卡登录框

## 3. 权威披露原话与界面诱骗信号
> Taking advantage of Nintendo's Super Mario Run exclusivity on iOS, attackers distributed the Android Marcher banking malware posing as the Super Mario Run Android app, requesting administrative rights to display fake finance login and credit card pages.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别利用独占游戏或未发布软件空窗期引流的侧载页面，并通过SG + HSDR拦截游戏类安装包首次启动即强制索取BIND_DEVICE_ADMIN与顶层窗口覆盖权。

## 5. 权威一手信源
- [Android Marcher Banking Malware Posing as Super Mario Run Game App](https://www.zscaler.com/jp/blogs/security-research/android-marcher-now-posing-super-mario-run)
