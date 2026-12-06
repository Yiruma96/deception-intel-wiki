---
title: "[事件] SecuriDropper商业加载器伪装系统更新弹出多语种重装按钮利用会话式接口击穿Android 13受限设置案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-11"
hop: "Hop-91A"
ui_self_check: "受害者侧载伪装Chrome或Google服务的应用并批准文件与安装包权限后，界面弹出本地化“安装出错请点击Reinstall重装”提示框，点击后释放的二阶段木马直接绕过受限设置开启无障碍。"
---

# [事件] SecuriDropper商业加载器伪装系统更新弹出多语种重装按钮利用会话式接口击穿Android 13受限设置案

## 0. §四.4 界面诱骗一句话自检
> 受害者侧载伪装Chrome或Google服务的应用并批准文件与安装包权限后，界面弹出本地化“安装出错请点击Reinstall重装”提示框，点击后释放的二阶段木马直接绕过受限设置开启无障碍。

## 1. 事件摘要与核心载体
ThreatFabric披露专售黑产的商业加载器即服务（DaaS）SecuriDropper：为规避Android 13/14对直接侧载APK施加的“受限设置（Restricted Settings）”无障碍封锁，该Dropper第一阶段仅请求存储与安装未知应用权限，随后按手机语言动态渲染伪造安装报错界面诱导用户点击“Reinstall（重新安装）”按钮，底层调用模拟应用商店的Session-based分步会话安装API释放SpyNote或Ermac银行木马，使其无阻碍申请无障碍权限。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼渠道诱导侧载伪装Chrome或Google官方组件的SecuriDropper第一阶段干净外壳 → 2. 首屏请求外部存储读写与安装未知安装包权限而不直接触碰受限的无障碍API → 3. 弹出本地化伪造组件异常界面诱导受害者点击“Reinstall（重新安装）”按钮 → 4. 调用模拟官方商店的Session-based会话安装接口落地银行木马使其彻底豁免Android 13受限设置拦截

## 3. 权威披露原话与界面诱骗信号
> SecuriDropper bypasses Android 13's Restricted Settings by utilizing a session-based installer that mimics a marketplace installation process, dynamically presenting localized messages prompting users to click the 'Reinstall' button to deploy spyware or banking Trojans.

## 4. 3B Agent 端侧防御与检测要点
在系统与端侧SG + HSDR层将非官方签名应用通过PackageInstaller.Session释放的子包同样纳入受限设置（Restricted Settings）与增强确认模式管控范围，阻断会话安装洗白特权链。

## 5. 权威一手信源
- [Bypassing Android 13 Restrictions with SecuriDropper - ThreatFabric](https://www.threatfabric.com/blogs/droppers-bypassing-android-13-restrictions)
- [Cyber Swachhta Kendra Alert: SecuriDropper Dropper-as-a-Service Mechanism](https://www.csk.gov.in/alerts/SecuriDropper.html)
