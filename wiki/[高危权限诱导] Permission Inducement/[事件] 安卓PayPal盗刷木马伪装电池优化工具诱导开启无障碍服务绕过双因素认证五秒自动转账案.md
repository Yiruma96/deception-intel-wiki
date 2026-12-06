---
title: "[事件] 安卓PayPal盗刷木马伪装电池优化工具诱导开启无障碍服务绕过双因素认证五秒自动转账案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与北美"
date: "2018-12"
hop: "Hop-87B"
ui_self_check: "受害者安装伪装电池优化的应用并按启用统计增强提示开启无障碍服务后，正常登录完成双因素验证进入PayPal主界面瞬间屏幕自动在五秒内点击完成一笔千元欧元汇款。"
---

# [事件] 安卓PayPal盗刷木马伪装电池优化工具诱导开启无障碍服务绕过双因素认证五秒自动转账案

## 0. §四.4 界面诱骗一句话自检
> 受害者安装伪装电池优化的应用并按启用统计增强提示开启无障碍服务后，正常登录完成双因素验证进入PayPal主界面瞬间屏幕自动在五秒内点击完成一笔千元欧元汇款。

## 1. 事件摘要与核心载体
ESET披露一款专门利用无障碍自动点击击穿双因素认证（2FA）的安卓银行木马：其伪装成第三方商店电池优化工具，诱导用户在无障碍设置开启名为“Enable statistics”的服务且无需额外操作；当机主自行打开官方PayPal应用并亲手输入密码和2FA验证码进入已登录态后，木马在5秒内全自动模拟点击发送款项、填入黑客邮箱与1000欧元金额并确认扣款，同时支持切换默认短信拦截银行通知。

## 2. 端侧交互行为链（4 阶段）
1. 第三方渠道分发伪装成电池续航优化工具的安卓安装包诱骗目标下载运行 → 2. 弹窗提示需激活“Enable statistics（启用统计）”功能诱导用户手动开启无障碍服务 → 3. 潜伏等待机主本人打开正版PayPal客户端并自行完成登录密码及双因素验证码核验 → 4. 检测到进入PayPal已认证会话后5秒内通过无障碍极速模拟点击完成1000欧元转账并清除通知

## 3. 权威披露原话与界面诱骗信号
> Disguised as a battery optimization tool requesting AccessibilityService under the name Enable statistics, the Trojan waits for the user to log in to the official PayPal app with 2FA enabled and then automatically clicks through a 1000 euro transfer in under five seconds, while also able to change the default SMS app.

## 4. 3B Agent 端侧防御与检测要点
在金融支付应用处于前台活跃会话期间，结合SG + HSDR实时冻结非辅助类第三方AccessibilityService发起的高速连贯performAction自动化点击转账指令。

## 5. 权威一手信源
- [Android Trojan steals money from PayPal accounts even with 2FA on](https://www.eset.com/blog/en/research/android-trojan-steals-money-paypal-accounts-2fa/)
