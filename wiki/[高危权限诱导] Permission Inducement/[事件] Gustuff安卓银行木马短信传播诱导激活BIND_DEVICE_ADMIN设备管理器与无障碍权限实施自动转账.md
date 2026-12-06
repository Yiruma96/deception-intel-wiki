---
title: "[事件] Gustuff安卓银行木马短信传播诱导激活BIND_DEVICE_ADMIN设备管理器与无障碍权限实施自动转账"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧美与亚太"
date: "2019-04"
hop: "Hop-81A"
ui_self_check: "受害者点击短信链接侧载伪装应用并首次启动时，在连续弹出的系统授权窗口中被诱导激活BIND_DEVICE_ADMIN设备管理器并开启无障碍服务。"
---

# [事件] Gustuff安卓银行木马短信传播诱导激活BIND_DEVICE_ADMIN设备管理器与无障碍权限实施自动转账

## 0. §四.4 界面诱骗一句话自检
> 受害者点击短信链接侧载伪装应用并首次启动时，在连续弹出的系统授权窗口中被诱导激活BIND_DEVICE_ADMIN设备管理器并开启无障碍服务。

## 1. 事件摘要与核心载体
银行木马Gustuff借短信分发安卓安装包，首屏诱导激活设备管理器与无障碍L2权限并删图标，关闭谷歌防护后操控百余款金融与钱包应用自动转账。

## 2. 端侧交互行为链（4 阶段）
1. 群发含恶意下载链接的钓鱼短信诱导侧载安装伪装安卓安装包 → 2. 首次启动连续拉起系统激活页诱导授予BIND_DEVICE_ADMIN与无障碍服务权限 → 3. 移除应用图标驻留后台并关闭Google Play Protect防护校验 → 4. 伪造网银推送通知诱使受害者登录并利用无障碍节点篡改字段完成自动转账

## 3. 权威披露原话与界面诱骗信号
> After being uploaded to the victim's phone, the Gustuff uses the Accessibility Service to interact with elements of other apps' windows including crypto wallets, online banking apps, messengers etc.

## 4. 3B Agent 端侧防御与检测要点
拦截具备设备管理器与无障碍双重特权的非系统应用调用节点文本篡改接口修改金融应用转账字段。

## 5. 权威一手信源
- [Gustuff: Weapon of Mass Infection | Group-IB Blog](https://www.group-ib.com/blog/gustuff/)
