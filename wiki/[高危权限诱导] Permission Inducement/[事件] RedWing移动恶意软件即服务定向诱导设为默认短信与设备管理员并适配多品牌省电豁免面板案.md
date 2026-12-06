---
title: "[事件] RedWing移动恶意软件即服务定向诱导设为默认短信与设备管理员并适配多品牌省电豁免面板案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-05"
hop: "Hop-100A"
ui_self_check: "受害者被定制化社工诱饵欺骗安装应用后，木马实时向云端上报当前已获批权限列表，由操作员按需下发指令精准弹窗诱导将应用设为系统默认短信处理器、激活设备管理员并跳转特定手机品牌省电管理页豁免后台限制。"
---

# [事件] RedWing移动恶意软件即服务定向诱导设为默认短信与设备管理员并适配多品牌省电豁免面板案

## 0. §四.4 界面诱骗一句话自检
> 受害者被定制化社工诱饵欺骗安装应用后，木马实时向云端上报当前已获批权限列表，由操作员按需下发指令精准弹窗诱导将应用设为系统默认短信处理器、激活设备管理员并跳转特定手机品牌省电管理页豁免后台限制。

## 1. 事件摘要与核心载体
Zimperium zLabs于2026年5月剖析高度模块化的移动恶意软件即服务（MaaS）平台RedWing：该木马通过定制化社交工程话术诱导安装后，第一件事便是将本机各项权限授予状态实时序列化上报C2面板，以便攻击者按状态精准下发交互式索权指令——核心锁定三大控制支点：设为系统默认短信应用（`Default SMS handler`以独占劫持2FA验证码）、通过`open_device_admin`调起设备管理员激活页阻止卸载、以及通过`open_battery`精准唤起不同安卓厂商定制电源管理页诱导关闭电池优化；随后结合`MANAGE_OVERLAY_PERMISSION`覆盖层、使用情况统计（Usage Access）与WebSocket实时VNC控屏及正则键盘记录全面洗劫终端。

## 2. 端侧交互行为链（4 阶段）
1. 定制社工落地页诱导目标侧载APK，启动即向C2实时回传本机已获授与未获授权限的JSON遥测清单 → 2. C2按缺口定向下发`open_battery`、默认短信切换与`open_device_admin`指令，逐屏弹出适配当前机型ROM的系统授权页诱导点击同意 → 3. 同步诱导开启`MANAGE_OVERLAY_PERMISSION`悬浮窗、使用情况访问与Accessibility无障碍正则监听 → 4. 建立WebSocket双向长连接启动实时VNC屏幕交互、静默调用前后相机录音拍照并独占拦截全部网银2FA短信

## 3. 权威披露原话与界面诱骗信号
> Zimperium于2026年5月逆向报告揭示，RedWing MaaS通过社工话术重点胁迫用户授予三大核心权限：关闭特定厂商电池优化、设为系统默认短信应用以截获2FA验证码，以及通过open_device_admin与无障碍及悬浮窗指令实现VNC实时控屏和正则窃密。

## 4. 3B Agent 端侧防御与检测要点
结合HSDR监测侧载应用在短时间内连续通过显式Intent拉起`ACTION_ADD_DEVICE_ADMIN`、`ROLE_SMS`默认短信切换、电池优化豁免与`MANAGE_OVERLAY_PERMISSION`四连跳索权序列，立即阻断并提示MaaS接管高危风险。

## 5. 权威一手信源
- [RedWing: A Mobile Malware-as-a-Service Coercing Default SMS, Device Admin & VNC Control - Zimperium](https://zimperium.com/blog/redwing-a-mobile-malware-as-a-service-operation)
