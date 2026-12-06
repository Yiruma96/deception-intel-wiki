---
title: "[事件] SecuriDropper加载器利用会话式安装报错弹窗绕过安卓受限设置并诱导开启无障碍案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-11"
hop: "Hop-81B"
ui_self_check: "受害者在伪装浏览器安全插件的组件报错界面中，被点击重新安装以修复运行异常的话术欺骗，触发会话式安装绕过受限设置锁并被诱导开启无障碍服务权限。"
---

# [事件] SecuriDropper加载器利用会话式安装报错弹窗绕过安卓受限设置并诱导开启无障碍案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装浏览器安全插件的组件报错界面中，被点击重新安装以修复运行异常的话术欺骗，触发会话式安装绕过受限设置锁并被诱导开启无障碍服务权限。

## 1. 事件摘要与核心载体
ThreatFabric披露SecuriDropper伪装浏览器组件更新，利用会话式安装接口弹出重新安装提示绕过安卓受限设置锁，诱导用户授予无障碍权限部署木马。

## 2. 端侧交互行为链（4 阶段）
1. 受害者侧载伪装浏览器更新或安全工具的SecuriDropper加载器并授予存储与安装未知应用权限 → 2. 加载器弹出组件异常提示页诱导受害者点击重新安装按钮触发会话式分步安装接口 → 3. 子载荷以模拟应用商店会话方式完成安装从而规避安卓系统受限设置灰色锁定 → 4. 恶意载荷随即弹出引导提示诱导受害者在系统设置中开启无障碍服务接管设备

## 3. 权威披露原话与界面诱骗信号
> prompting users to install the payload by clicking the "Reinstall" button. Once initiated, users are guided through the process of enabling the necessary permissions for payload installation.

## 4. 3B Agent 端侧防御与检测要点
端侧安全智能体应交叉核验非商店来源应用的会话式安装调用链，拦截伴随重新安装弹窗的无障碍权限诱导行为。

## 5. 权威一手信源
- [Bypassing Android 13 Restrictions with SecuriDropper - Threat Fabric](https://www.threatfabric.com/blogs/droppers-bypassing-android-13-restrictions)
- [SecuriDropper - Cyber Swachhta Kendra](https://www.csk.gov.in/alerts/SecuriDropper.html)
