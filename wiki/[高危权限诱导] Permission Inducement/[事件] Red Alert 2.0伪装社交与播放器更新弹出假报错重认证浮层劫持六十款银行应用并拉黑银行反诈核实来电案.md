---
title: "[事件] Red Alert 2.0伪装社交与播放器更新弹出假报错重认证浮层劫持六十款银行应用并拉黑银行反诈核实来电案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧美与俄语区"
date: "2017-09"
hop: "Hop-93A"
ui_self_check: "受害者从第三方渠道安装伪装WhatsApp、Viber或Flash更新的应用后，打开手机银行时弹出“会话异常请重新验证身份”覆盖窗，且盗刷发生期间银行风控中心打来的核实电话全部被静默挂断拉黑。"
---

# [事件] Red Alert 2.0伪装社交与播放器更新弹出假报错重认证浮层劫持六十款银行应用并拉黑银行反诈核实来电案

## 0. §四.4 界面诱骗一句话自检
> 受害者从第三方渠道安装伪装WhatsApp、Viber或Flash更新的应用后，打开手机银行时弹出“会话异常请重新验证身份”覆盖窗，且盗刷发生期间银行风控中心打来的核实电话全部被静默挂断拉黑。

## 1. 事件摘要与核心载体
SfyLabs（ThreatFabric前身）披露在暗网租赁并快速迭代的安卓银行木马Red Alert 2.0：伪装成WhatsApp、Viber即时通讯工具或Flash更新包诱导用户安装并授予悬浮窗、短信与通话管理权限；当受害者打开60余款目标银行或社交应用时，木马在顶层渲染逼真的HTML“系统报错需重新登录认证”叠加窗口窃取凭据与短信验证码，更专门内置银行官方客服与风控热线黑名单拦截模块——自动挂断并清除银行反欺诈部门打给储户的异常交易核实来电。

## 2. 端侧交互行为链（4 阶段）
1. 伪装WhatsApp、Viber或Flash更新包在第三方市场诱导用户下载并授予短信通话与悬浮权限 → 2. 后台持续监测前台运行任务，一旦命中60余款目标银行或社交App即触发HTML覆盖层 → 3. 弹出伪造账户报错需重新输入账密验证的钓鱼界面并将凭据与拦截的2FA短信实时传回C2 → 4. 盗刷转账期间自动比对并静默挂断来自银行客服与风控热线的核实来电阻止机主察觉止损

## 3. 权威披露原话与界面诱骗信号
> SfyLabs分析报告指出，Red Alert 2.0伪装成热门通讯软件诱装后，不仅在用户打开60余款金融社交应用时弹出虚假报错重认证HTML覆盖层窃密及拦截2FA短信，还专门新增静默拦截挂断银行风控核实来电的能力。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR监控非通话防护类应用异常调用TelecomManager/ITelephony接口主动挂断银行官方短号与客服号段来电并并发投射HTML登录浮层的协同欺诈链。

## 5. 权威一手信源
- [Red Alert 2.0: Android Banking TrojanOverlays 60+ Apps and Blocks Incoming Bank Fraud Calls](https://www.tripwire.com/state-of-security/red-alert-android-banking-trojan)
