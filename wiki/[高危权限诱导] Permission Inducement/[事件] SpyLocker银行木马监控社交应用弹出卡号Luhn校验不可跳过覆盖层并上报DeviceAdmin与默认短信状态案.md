---
title: "[事件] SpyLocker银行木马监控社交应用弹出卡号Luhn校验不可跳过覆盖层并上报DeviceAdmin与默认短信状态案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与全球"
date: "2016-05"
hop: "Hop-101A"
ui_self_check: "受害者打开Instagram、eBay或Google应用时屏幕突然被不可跳过的账号与信用卡安全验证层锁死（乱填卡号会被算法当场识破拒收），直到被迫输入真实卡号与二次验证码，后台同步监控默认短信应用与设备管理员激活状态。"
---

# [事件] SpyLocker银行木马监控社交应用弹出卡号Luhn校验不可跳过覆盖层并上报DeviceAdmin与默认短信状态案

## 0. §四.4 界面诱骗一句话自检
> 受害者打开Instagram、eBay或Google应用时屏幕突然被不可跳过的账号与信用卡安全验证层锁死（乱填卡号会被算法当场识破拒收），直到被迫输入真实卡号与二次验证码，后台同步监控默认短信应用与设备管理员激活状态。

## 1. 事件摘要与核心载体
McAfee移动安全实验室剖析针对欧美银行与主流移动应用深度强化的银行木马SpyLocker：木马在诱导受害者安装并索取设备管理员（Device Administrator）及短信拦截特权后，持续轮询监控Google、Instagram、eBay及目标手机银行进程；一旦用户打开上述应用即刻弹出高仿Google账户与信用卡绑定的全屏钓鱼覆盖层，且前端内置Luhn卡号合法性校验算法——若受害者试图点击返回跳过或随意编造假卡号均无法解除劫持界面，唯有填写真实有效信用卡号及紧随其后的电子交易2FA验证码才能恢复使用，后台同时以加密JSON向C2实时汇报本机默认短信应用（Default SMS app）、设备管理员激活状态并打包外传收发信箱与通话记录。

## 2. 端侧交互行为链（4 阶段）
1. 诱导用户侧载伪装应用并激活Device Administrator设备管理员与短信拦截权限后向C2加密上报默认短信及Root状态 → 2. 后台持续监听Instagram、eBay、Google及多国手机银行前台运行事件 → 3. 瞬间叠加无法跳过的高仿Google凭据与信用卡验证覆盖层，利用Luhn校验算法拦截虚假输入倒逼受害者交出真卡号 → 4. 根据识别出的卡组织类型动态追弹第二阶段电子交易2FA验证码输入框，并同步窃取短信收发箱与通话历史

## 3. 权威披露原话与界面诱骗信号
> McAfee Labs分析指出，SpyLocker向远端服务器持续加密上报当前默认短信应用与设备管理员激活状态，并在用户打开社交电商应用时弹出内置信用卡号校验算法的不可跳过钓鱼层及动态2FA捕获框。

## 4. 3B Agent 端侧防御与检测要点
在HSDR + page-tagger层精准识别覆盖于社交/电商宿主之上的不可取消`SYSTEM_ALERT_WINDOW`/Activity遮罩且前端内嵌Luhn银行卡号校验与二阶段OTP追问表单的锁屏逼迫式钓鱼链。

## 5. 权威一手信源
- [Android Banking Trojan SpyLocker Validated Credit-Card Overlay and Default SMS / Device Admin Telemetry - McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/android-banking-trojan-spylocker-targets-more-banks-in-europe/)
