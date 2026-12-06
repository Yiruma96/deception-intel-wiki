---
title: "[事件] PhantomCall木马伪装Chrome浏览器更新投放器诱导无障碍与来电筛选角色静默拉黑银行来电并下发USSD指令案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲、北美、中东与亚洲"
date: "2025-09"
hop: "Hop-103A"
ui_self_check: "受害者遭遇逼真的Chrome浏览器版本过期提示安装伪装更新Dropper，按向导绕过Android内置限制开启无障碍与来电筛选（Call Screening）服务后，银行风控打来的核实电话被静默拒接且后台自动拨打USSD指令篡改通信设置。"
---

# [事件] PhantomCall木马伪装Chrome浏览器更新投放器诱导无障碍与来电筛选角色静默拉黑银行来电并下发USSD指令案

## 0. §四.4 界面诱骗一句话自检
> 受害者遭遇逼真的Chrome浏览器版本过期提示安装伪装更新Dropper，按向导绕过Android内置限制开启无障碍与来电筛选（Call Screening）服务后，银行风控打来的核实电话被静默拒接且后台自动拨打USSD指令篡改通信设置。

## 1. 事件摘要与核心载体
Zimperium移动威胁观察披露源自`Antidot`家族演进、跨欧美中东与亚太传播的全球银行欺诈木马`PhantomCall`：攻击者使用高度仿真的虚假Google Chrome浏览器更新Dropper应用，结合绕过Android 13+受限设置的分步社工向导，欺骗受害者在虚假前提下授予**无障碍服务（Accessibility）**与**来电筛选角色（`ROLE_CALL_SCREENING` / `CallScreeningService`）**两大高危特权；一旦驻留成功，PhantomCall不仅在后台静默发起USSD网络控制指令转移或查询业务状态，更利用合法来电筛选API在系统响铃前无声拦截拉黑银行反欺诈客服拨入的紧急核实电话，彻底切断受害者与发卡行的外部预警通道。

## 2. 端侧交互行为链（4 阶段）
1. 弹出逼真的Chrome浏览器强制更新提示诱导用户侧载伪装Chrome图标的会话式Dropper投放器 → 2. 通过分步解限UI向导绕过Android内置受限设置防线，诱导开启无障碍服务并接管系统来电筛选服务（Call-screening service） → 3. 后台静默调用拨号接口向运营商网络发送USSD控制码，篡改本机呼叫路由或查询账户绑定状态 → 4. 在盗刷转账期间利用`CallScreeningService`在响铃前静默拒接并隐藏银行客服核实来电，实现全程无感资金窃取

## 3. 权威披露原话与界面诱骗信号
> Zimperium分析报告指出，Antidot演进变种PhantomCall利用伪装Chrome的Dropper应用绕过Android内置限制，诱导全球用户授予无障碍与来电筛选（call-screening）服务权限，进而静默发送USSD代码并拦截屏蔽合法银行来电以实施金融盗刷。

## 4. 3B Agent 端侧防御与检测要点
在SG + HSDR层严禁包名/签名非谷歌官方却冒用Chrome名称图标的侧载APK请求`android.app.role.CALL_SCREENING`来电筛选角色，并对同时持有无障碍与`CallScreeningService`且静默拨打USSD码的应用实施即时冻结。

## 5. 权威一手信源
- [PhantomCall Malware Disguised as Fake Chrome Apps Abuses Accessibility, Call-Screening & USSD - Zimperium](https://zimperium.com/blog/mobile-threat-watch/phantomcall-malware-disguised-as-fake-chrome-apps-orchestrates-global-banking-fraud)
