---
title: "[事件] Butewoorse移动勒索木马启动首屏并发强制索取BIND_DEVICE_ADMIN设备管理员与无障碍权限锁机敲诈案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球Android用户"
date: "2021-07"
hop: "Hop-103A"
ui_self_check: "受害者侧载打开伪装热门实用软件或游戏的APK瞬间，应用不展示任何正常业务功能，直接连续弹出“激活设备管理器”与“开启无障碍服务”双系统授权页，一旦点击激活屏幕立即被勒索界面接管锁死且无法常规卸载。"
---

# [事件] Butewoorse移动勒索木马启动首屏并发强制索取BIND_DEVICE_ADMIN设备管理员与无障碍权限锁机敲诈案

## 0. §四.4 界面诱骗一句话自检
> 受害者侧载打开伪装热门实用软件或游戏的APK瞬间，应用不展示任何正常业务功能，直接连续弹出“激活设备管理器”与“开启无障碍服务”双系统授权页，一旦点击激活屏幕立即被勒索界面接管锁死且无法常规卸载。

## 1. 事件摘要与核心载体
Cyble研究与情报实验室深度逆向分析针对移动终端的典型双高危权限锁机勒索软件`Butewoorse`：攻击者将木马伪装成热门工具或娱乐应用诱导侧载；应用在首次启动时毫无掩饰地并发拉起`BIND_DEVICE_ADMIN`（设备管理员激活页）与`ACCESSIBILITY`（无障碍服务设置页）两大核心授权请求；一旦受害者在“完成初始化安装”提示下点击激活管理员或开启无障碍服务（其中无障碍可进一步自动点击激活设备管理员并阻断用户进入设置页撤销授权），木马立即调用设备管理策略强制更改锁屏PIN/锁定屏幕并在置顶层展示赎金支付信息，形成“无障碍护航防进设置 + 设备管理员锁屏防卸载”的死锁闭环。

## 2. 端侧交互行为链（4 阶段）
1. 通过第三方下载页与社交链接投放伪装常用工具或游戏的`Butewoorse`勒索APK诱导用户安装启动 → 2. 首屏立即并发弹出系统`Activate device admin app`（`BIND_DEVICE_ADMIN`）与无障碍服务开启提示框 → 3. 利用无障碍自动化辅助点击锁定管理员激活状态，并实时监听阻断用户打开系统设置尝试停用或卸载的界面操作 → 4. 调用`DevicePolicyManager.lockNow()`与密码重置接口配合全屏置顶勒索层彻底锁死手机索要赎金

## 3. 权威披露原话与界面诱骗信号
> Cyble移动恶意软件逆向报告指出，Butewoorse勒索应用在启动伊始即同步要求用户授予BIND_DEVICE_ADMIN设备管理员与ACCESSIBILITY无障碍服务两项最高危权限，借此接管锁屏控制权并阻止受害者卸载自救。

## 4. 3B Agent 端侧防御与检测要点
在SG + HSDR层将第三方未认证APK在`MainActivity.onCreate`冷启动首帧零业务交互下连续拉起`ACTION_ADD_DEVICE_ADMIN`与`ACTION_ACCESSIBILITY_SETTINGS`的强捆绑索权模式直接判定为高危锁机勒索并予以拦截。

## 5. 权威一手信源
- [Analyzing Butewoorse Ransomware on Mobile Devices Requesting BIND_DEVICE_ADMIN and Accessibility at Startup - Cyble](https://cyble.com/blog/a-deep-dive-analysis-of-butewoorse-ransomware-targeting-mobile-devices/)
