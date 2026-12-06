---
title: "[事件] Rokarolla银行木马借冒充Play Protect投放器抢占默认电话与默认短信角色并开启无障碍孤立接管217款金融应用案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球（定向覆盖217款银行与加密货币应用）"
date: "2026-06"
hop: "Hop-106A"
ui_self_check: "受害者从高仿TikTok或Chrome下载站安装冒充Google Play Protect的投放器，释放Rokarolla主包后被诱导开启无障碍与通知权限并将其设为默认电话与默认短信应用——手机随即被静音、关闭Play Protect并拉黑银行来电，彻底沦为与发卡行失联的孤岛任由137条指令盗刷。"
---

# [事件] Rokarolla银行木马借冒充Play Protect投放器抢占默认电话与默认短信角色并开启无障碍孤立接管217款金融应用案

## 0. §四.4 界面诱骗一句话自检
> 受害者从高仿TikTok或Chrome下载站安装冒充Google Play Protect的投放器，释放Rokarolla主包后被诱导开启无障碍与通知权限并将其设为默认电话与默认短信应用——手机随即被静音、关闭Play Protect并拉黑银行来电，彻底沦为与发卡行失联的孤岛任由137条指令盗刷。

## 1. 事件摘要与核心载体
Zimperium zLabs与Malwarebytes披露标志着移动木马从单纯窃数转向**“受害者通信孤立（Victim Isolation）”**的全功能银行木马`Rokarolla`（内置137条远控指令，覆盖217款银行与加密应用）：攻击始于仿冒TikTok或Google Chrome的钓鱼站下发伪装成系统安全服务**`Google Play Protect`**的首阶段Dropper；二阶段Rokarolla启动后不仅诱导开启无障碍服务（识别WhatsApp聊天页、捕获锁屏PIN/图案及替换加密钱包剪贴板地址）与通知权限，更强制诱导用户将其设为系统的**默认电话与默认短信处理应用（Default Handler for Calls and Texts）**——借此直接屏蔽银行风控呼入电话、吞噬所有欺诈预警短信，同时静音手机铃声震动、停用真正的Google Play Protect并阻止屏幕休眠，在机主毫无察觉下从服务器拉取高仿银行覆盖层洗空账户。

## 2. 端侧交互行为链（4 阶段）
1. 通过仿冒TikTok与Google Chrome的恶意网站诱导下载伪装成`Google Play Protect`安全组件的首阶段投放器 → 2. 释放二阶段`Rokarolla`载荷，集中诱导授予无障碍服务、通知读取，并抢占系统默认拨号器（`ROLE_DIALER`）与默认短信（`ROLE_SMS`）双角色 → 3. 激活受害者孤立机制：关闭真Google Play Protect、将手机静音消震、保持屏幕常亮，并利用默认电话短信权直接拉黑银行核实来电与吞没风控短信 → 4. 监控217款银行与加密钱包启动事件动态覆盖远端钓鱼页，抓取锁屏凭据、WhatsApp联系人并篡改剪贴板收款地址

## 3. 权威披露原话与界面诱骗信号
> Zimperium与Infosecurity披露，针对217款金融应用的Rokarolla木马利用伪装Google Play Protect的投放器落地，诱导开启无障碍与通知权限并将自身设为系统默认电话与默认短信处理程序，通过拦截来电、吞没预警短信、设备静音与关闭Play Protect彻底孤立受害者完成盗刷。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层严厉阻断图标或名称冒充`Google Play Protect`的非谷歌签名侧载包，并对同一第三方应用并发请求`BIND_ACCESSIBILITY_SERVICE` + `ROLE_DIALER` + `ROLE_SMS`且调用音量静音与常亮锁（`WakeLock`）的“孤岛化接管”特征执行毫秒级冻结。

## 5. 权威一手信源
- [Rokarolla: Android Banker Targeting 217 Apps with Play Protect Dropper & Complete Device Takeover - Zimperium](https://zimperium.com/blog/rokarolla-android-banker-with-complete-device-takeover-capabilities)
- [Rokarolla Trojan Combines Banking Fraud With Victim Isolation via Default Call and Text Handler - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/rokarolla-android-banking-trojan/)
