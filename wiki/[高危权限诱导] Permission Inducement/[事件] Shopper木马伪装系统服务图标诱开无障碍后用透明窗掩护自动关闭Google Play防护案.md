---
title: "[事件] Shopper木马伪装系统服务图标诱开无障碍后用透明窗掩护自动关闭Google Play防护案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "俄罗斯与拉美及东南亚"
date: "2020-01"
hop: "Hop-85B"
ui_self_check: "受害者设备出现伪装成系统配置服务的齿轮图标弹窗诱导开启无障碍服务，授权后木马在不可见透明窗口掩护下自动打开商店设置关闭Play防护并静默装包刷评。"
---

# [事件] Shopper木马伪装系统服务图标诱开无障碍后用透明窗掩护自动关闭Google Play防护案

## 0. §四.4 界面诱骗一句话自检
> 受害者设备出现伪装成系统配置服务的齿轮图标弹窗诱导开启无障碍服务，授权后木马在不可见透明窗口掩护下自动打开商店设置关闭Play防护并静默装包刷评。

## 1. 事件摘要与核心载体
卡巴斯基披露Trojan-Dropper.AndroidOS.Shopper.a伪装成系统配置服务图标诱导用户开启AccessibilityService，获权后利用透明不可见窗口遮挡界面，在后台自动跳转并模拟点击关闭Google Play Protect安全扫描开关、自授未知来源安装权限，随后静默使用受害者Google与Facebook账号登录AliExpress、Lazada等应用下单刷虚假好评。

## 2. 端侧交互行为链（4 阶段）
1. 捆绑广告或第三方渠道植入伪装成系统服务名称与齿轮图标的Shopper木马 → 2. 弹出系统服务初始化提示诱导用户在设置中开启AccessibilityService无障碍权限 → 3. 叠加透明不可见窗口掩护无障碍自动化脚本点击关闭Google Play Protect与开启未知来源开关 → 4. 后台静默调用Google账户单点登录电商平台自动下载推广应用并代写虚假五星评价

## 3. 权威披露原话与界面诱骗信号
> To make user not notice anything untoward, the installation window is concealed by the app's invisible window. The lack of installation rights from third-party sources is no obstacle to the Trojan — it gives itself the requisite permissions through AccessibilityService and disables Google Play Protect.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR严禁第三方无障碍服务对Google Play Protect开关页面及未知来源安装授权页执行自动化点击与透明遮罩覆盖。

## 5. 权威一手信源
- [Smartphone shopaholic: Trojan-Dropper.AndroidOS.Shopper.a](https://securelist.com/smartphone-shopaholic/95544/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Mirai_2026Dec_SystemTripleFacadeSDK34_bdabc4ee|[sample] Android_Mirai_2026Dec_SystemTripleFacadeSDK34_bdabc4ee（2026-12-03 Android 14 Mirai移动僵尸木马bot.apk：伪装System+系统屏保+系统键盘+无障碍+设备管理四重系统外壳）]]（`sha256:bdabc4eef28e` · 本地实样已落盘）
