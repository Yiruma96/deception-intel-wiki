---
title: "[事件] Geost地下银行僵尸网络伪装系统安装图标首屏连索设备管理器与短信权限感染八十万终端案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "俄罗斯与欧洲"
date: "2019-10"
hop: "Hop-85B"
ui_self_check: "受害者下载标有俄语安装或设置名称的仿商店图标应用，首次点击连续确认设备管理员与短信通讯录弹窗后窗口瞬间关闭且图标消失。"
---

# [事件] Geost地下银行僵尸网络伪装系统安装图标首屏连索设备管理器与短信权限感染八十万终端案

## 0. §四.4 界面诱骗一句话自检
> 受害者下载标有俄语安装或设置名称的仿商店图标应用，首次点击连续确认设备管理员与短信通讯录弹窗后窗口瞬间关闭且图标消失。

## 1. 事件摘要与核心载体
Geost安卓银行僵尸网络通过百余个随机域名下载站投放两百余款伪装应用包，感染超80万台设备；应用以俄语“设置/安装”命名配仿Play商店图标，启动首屏即请求激活BIND_DEVICE_ADMIN设备管理器及短信、通讯录、通话记录等6项高危权限，用户点完允许后界面立刻关闭并擦除桌面图标，制造应用已失效删除假象并长期窃取网银短信。

## 2. 端侧交互行为链（4 阶段）
1. 非官方随机域名站点诱骗用户下载伪装系统安装器或热门社交工具的安卓包 → 2. 启动首屏立即弹出设备管理器激活页并连续索取短信读取与通讯录等6项敏感权限 → 3. 全部授权确认后立刻关闭可见窗口并隐藏桌面图标伪造安装失败或已自动卸载假象 → 4. 守护服务每5秒轮询保活将设备变为HTTP代理节点并静默窃取五家大型银行验证短信

## 3. 权威披露原话与界面诱骗信号
> When the app was launched, it requested device administrator privileges. After confirming necessary permissions, the visible part of the app will close and the app icon disappears, making victims think that the app was deleted.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR对启动首屏一次性索取BIND_DEVICE_ADMIN与短信权限后立即关闭Activity并隐藏桌面图标的静默驻留模式实施强拦截。

## 5. 权威一手信源
- [Geost botnet: The discovery story of a new Android banking trojan from an OpSec error](https://virusbulletin.com/conference/vb2019/abstracts/geost-botnet-discovery-story-new-android-banking-trojan-opsec-error)
- [Geost: Anatomy of the Android Trojan Targeting Russia](https://www.trendmicro.com/en/research/20/c/dissecting-geost-exposing-the-anatomy-of-the-android-trojan-targeting-russian-banks.html)
