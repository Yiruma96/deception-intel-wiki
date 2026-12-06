---
title: "[事件] BTMOB演进版本配置应用级排除VPN隧道并在支付宝数字键盘上方铺设透明触控层逐位窃PIN案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-97A"
ui_self_check: "受害者点开伪装在线客服、网络电视或短视频更新的链接侧载应用并授予无障碍与VPN权限后，在打开支付宝输入支付密码时，每一次点击数字键都被上层透明可穿透浮层精准记录下具体数字回传。"
---

# [事件] BTMOB演进版本配置应用级排除VPN隧道并在支付宝数字键盘上方铺设透明触控层逐位窃PIN案

## 0. §四.4 界面诱骗一句话自检
> 受害者点开伪装在线客服、网络电视或短视频更新的链接侧载应用并授予无障碍与VPN权限后，在打开支付宝输入支付密码时，每一次点击数字键都被上层透明可穿透浮层精准记录下具体数字回传。

## 1. 事件摘要与核心载体
Joe Security于2026年12月发布针对BTMOB（源自SpySolr家族，v3.4.1至v4.6.1多版本演进）的深度逆向报告：攻击者使用在线客服支持、电视直播、网络组件升级及短视频诱饵诱导安装并开启无障碍与`VpnService`权限；木马一方面通过`VpnService.Builder`配置带特定应用排除列表（Application Exclusions）的定制VPN虚拟接口操控流量，另一方面专门针对支付宝（`com.eg.android.AlipayGphone`）设计精细化密码窃取——无障碍服务一旦识别到前台弹出支付宝数字密码键盘，立即在每个数字键位上方精准对齐铺设可穿透转发触摸事件的透明覆盖层，将用户按下的每一位数实时封装为`Alipay|PIN|<digit>`上报C2。

## 2. 端侧交互行为链（4 阶段）
1. 借假客服工具、影视直播或短视频更新落地页诱导安装，并配合华硕等国产及海外OEM自启适配引导开启无障碍与VPN → 2. 调用`VpnService.Builder`设置精细化应用分流排除策略并拉起虚拟专网接口掩护C2通信 → 3. 无障碍服务持续监听窗口节点树，精准识别`com.eg.android.AlipayGphone`唤起支付PIN数字软键盘时刻 → 4. 在各数字键坐标上方覆盖透明可交互图层，把真实点击透传给底层支付宝以完成正常付款假象，同时逐位窃取明文支付PIN

## 3. 权威披露原话与界面诱骗信号
> Joe Security于2026年12月披露，演进版BTMOB以客服、电视与短视频为诱饵获取权限后，不仅构建含应用排除规则的VpnService接口，更在识别到支付宝数字密码盘时于按键上方铺设透传点击的覆盖层，将每次触控按Alipay|PIN|<digit>格式逐位窃密。

## 4. 3B Agent 端侧防御与检测要点
结合HSDR + WindowManager在金融支付控件（如支付宝/微信安全键盘）激活期间强制启用`setFilterTouchesWhenObscured`及`FLAG_WINDOW_IS_PARTIALLY_OBSCURED`遮挡熔断，拦截任何透传式悬浮触摸采集层。

## 5. 权威一手信源
- [The Evolution of BTMOB Android Malware (v3.4.1 to v4.6.1): VpnService & Alipay PIN Overlay - Joe Security](https://www.joesecurity.org/blog/5240302111297252319)
